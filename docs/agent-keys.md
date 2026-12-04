# Agent keys & scopes

> Scoped credentials, bearer JWTs, and the security model behind ThreatCluster's CLI and API. Learn when to use each key type and how scopes work.

Scoped credentials, bearer JWTs, and the security model behind ThreatCluster's CLI and API.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 29 April 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [API reference](https://threatcluster.io/about/api-reference)

ThreatCluster has two kinds of API key for scripts, CI jobs and AI agents. We call the model refresh key + bearer.

| Key | What it is | How it is used |
| --- | --- | --- |
| tc_live_* | Your personal API key. Long-lived, holds the scopes your current plan allows. | Sent on every request. Existing integrations keep working. |
| tc_agent_* | A scoped agent key (the refresh key). Long-lived. | Sent only to mint short-lived bearer tokens, never on data calls. |

Both work in `X-API-Key`. Use agent keys for new integrations, above all anything an AI agent will use.

## Why two key shapes?

One API key on every request is safe only if the key is short-lived. A browser session lasts about 15 minutes; an API key in a `.env` file that an AI agent reads does not expire.

|  | tc_live_* | tc_agent_* (refresh) | bearer JWT |
| --- | --- | --- | --- |
| Where it lives | Wherever you put it | OS keyring / 0600 file | In-process memory |
| Sent on each request | Yes | No (only at token mint) | Yes |
| Lifetime | Until manually revoked | 90 days (configurable) | 15 minutes |
| Has scopes | The scopes your plan allows | Whatever you ticked at mint, within your plan | Subset of refresh's |
| Revocation latency | Immediate | Immediate (new bearers fail) | Up to 15 min (existing bearers) |

A leaked bearer (from a log, stack trace or cached request body) dies in 15 minutes. Revoke a leaked agent key and every bearer it minted dies within 15 minutes, wherever it was cached.

## Scopes

Every public API endpoint needs exactly one scope. You tick the scopes when you mint an agent key.

| Scope | What it grants | Plans |
| --- | --- | --- |
| threats:read | /threats/*, /stats/*, /search: list, detail, IOCs, STIX, statistics | every plan |
| iocs:read | /iocs/feed, /iocs/export, indicator lookups | every plan (free keys get a sample of the feed) |
| entities:read | /entities/*: search, profiles, trending, related entities | every plan |
| vulns:read | /vulnerabilities/*: CVEs, KEV, EPSS, vulnerability stats | every plan |
| darkweb:read | /darkweb/*: ransomware leak-site victims, groups, keyword hits | every plan |
| feeds:read | your custom feeds and their entities, GET /assets | Starter and up |
| feeds:write | create, update and delete your feeds and personal keywords, PUT and DELETE /assets | Starter and up |
| alerts:read | your alert rules, webhooks and /alerts (what fired) | Starter and up |
| alerts:write | create, change and delete alert rules (/rules, /alert-rules, /cve-alerts) and webhooks | Starter and up |
| ai:read | Ask AI: POST /ask and POST /threats/{id}/ask | Starter and up |
| mssp:read | list your managed customers | Business |
| mssp:write | create and update managed customers, their feeds and profile | Business |

Scopes add up. A key with `threats:read` and `iocs:read` reaches both endpoint families and nothing else.

### Plan caps

You can tick any scope your plan includes and none it doesn't, so `mssp:write` on Starter is refused. Endpoints also apply their own plan limits; the full IOC feed, for example, is Starter and up.

### Your personal key

The `tc_live_` key always holds the scopes your current plan allows. An upgrade widens it straight away and a downgrade narrows it; agent keys keep the scopes you chose, within the cap.

### Stats

There is no `stats:read`. Stats come from resources you can already see, so they sit under `threats:read`.

### Scope downgrade

A bearer can ask for a strict subset of the refresh key's scopes. The server rejects any scope the refresh key lacks:

```
# CLI, programmatic equivalent of giving a child a narrower bearer
TC_SCOPES=threats:read tc threats list
```

This is the main defence against prompt-injection scraping. A sub-agent run with `TC_SCOPES=threats:read` cannot reach `/darkweb/*`, whatever an injected prompt tells it.

## Bearer JWTs

Mint a bearer:

```
POST /api/auth/agent/token
X-API-Key · : tc_agent_…

{
  "session_id": "optional-string",
  "max_requests": 50,
  "scopes": ["threats:read"]
}
```

Response:

```
{ · "access_token" · : · "eyJhbGciOiJIUzI1NiI…" · , · "token_type" · : · "Bearer" · , · "expires_in" · : · 900 · , · "scopes" · : · [ · "threats:read" · ] · }
```

Then call data endpoints with `Authorization: Bearer …`. Bearers are HS256 [JSON Web Tokens (RFC 7519)](https://www.rfc-editor.org/rfc/rfc7519).

Only the server decides if a bearer is valid. Read the payload for diagnostics only, never for client-side scope checks.

### Per-session budget

A bearer can carry a `session_id` and `max_requests`. Once the session passes that count, every further request gets `429`.

```
# Mint a bearer with a 10-request budget
curl -X POST $TC/api/auth/agent/token \
  -H "X-API-Key: $REFRESH" \
  -H "Content-Type: application/json" \
  -d '{"session_id": "task-42", "max_requests": 10}'
```

The server counts requests per bearer (by its `jti`) for the bearer's 15-minute life. After expiry the bearer is dead anyway.

## CI OIDC exchange

The server swaps a CI-issued OIDC JWT ([GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect) or [GitLab](https://docs.gitlab.com/ci/secrets/id_token_authentication/)) for a 1-hour bearer. CI then needs no long-lived secret.

```
POST /api/auth/ci/exchange

{
  "oidc_token": "<the JWT from $ACTIONS_ID_TOKEN_REQUEST_TOKEN flow>",
  "session_id": "optional",
  "max_requests": null
}
```

The server checks the JWT against GitHub's or GitLab's JWKS and the `repository` and `ref` claims against an allowlist. It then issues a bearer mapped to a service user.

CI bearers are read-only. They get every `:read` scope the mapped user's plan allows and no write scopes.

To switch it on, email [hello@threatcluster.io](mailto:hello@threatcluster.io) with the repository, branch and account it should act as. We add them to the allowlist; the audience is `threatcluster`.

GitHub Actions example:

```
permissions: · id-token: · write · # required for OIDC · steps: · - · name: · Get · OIDC · token · id: · oidc · uses: · actions/github-script@v7 · with: · script: · |
        const t = await core.getIDToken('threatcluster');
        core.setOutput('token', t);
 · - · name: · Exchange · for · TC · bearer · id: · tc_auth · run: · |
      bearer=$(curl -s -X POST https://threatcluster.io/api/auth/ci/exchange \
        -H "Content-Type: application/json" \
        -d "{\"oidc_token\": \"${{ steps.oidc.outputs.token }}\"}" \
        | jq -r .access_token)
      echo "::add-mask::$bearer"
      echo "TC_BEARER=$bearer" >> $GITHUB_ENV
 · - · name: · Query · TC · run: · |
      curl -H "Authorization: Bearer $TC_BEARER" \
        https://threatcluster.io/api/public/v1/threats?limit=5
```

No secret is stored in GitHub repo secrets.

## Managing keys

### Mint a new key

In the UI, go to Settings → CLI → Mint key. Tick the scopes, set an expiry and copy the `tc_agent_…` value; it is shown once.

API:

```
POST /api/public/v1/agent-keys
Authorization · : Bearer <auth0-user-token>

{
  "name": "my-laptop",
  "scopes": ["threats:read", "iocs:read", "darkweb:read"],
  "expires_in_days": 90
}
```

### List your keys

```
GET /api/public/v1/agent-keys
Authorization · : Bearer <auth0-user-token>
```

Returns name, key_id (`tk_xxxxxxxx`), scopes, request_count, last_used_at and expires_at. It never returns the secret value.

### Per-key usage

```
GET /api/public/v1/agent-keys/{key_id}/usage
Authorization · : Bearer <auth0-user-token>
```

Returns the list entry plus per-key counters. Unexpected request counts or requests at odd hours point to a leaked key.

### Revoke

In the UI, click Revoke on the key in Settings → CLI.

The dashboard uses this call, which needs an Auth0 user:

```
DELETE /api/public/v1/agent-keys/{key_id}
Authorization · : Bearer <auth0-user-token>
```

`tc auth logout` uses this one, where the key revokes itself:

```
POST /api/auth/agent/self-revoke
X-API-Key · : tc_agent_…
```

Self-revoke needs no Auth0 session, because holding the credential proves you control it. That lets `tc auth logout` kill a credential without a trip to the web UI.

After revocation, new bearer mints fail at once. Existing bearers work until their `exp` (max 15 min); if that is too long for your threat model, rotate keys before you need to revoke.

## Org keys

Organisation keys work like personal keys but belong to the organisation. Org admins manage them in Settings → Organisation → API Keys.

Use them for shared integrations such as a SOC's SIEM or a team's CI. They take the org's subscription tier, not the minter's.

## Threat model

### What it protects against

| Threat | Defence |
| --- | --- |
| Lost laptop or forgotten machine | The refresh credential is in the keyring (encrypted) or a 0600 file (uid-checked). |
| Process-table snooping | Credentials never go on argv. The --api-key CLI flag is rejected. |
| Subprocess credential inheritance | Env vars are scrubbed unless explicitly propagated. |
| Log or stack-trace leak | The HTTP client strips auth headers from all log output. |
| Plaintext interception | http:// to non-loopback hosts is refused. |
| Confused deputy or token replay across surfaces | Bearers carry an audience-equivalent (sub, kid, scopes) and cannot stand in for Auth0 tokens. |
| Prompt-injection scraping by a compromised agent | Scope downgrade plus a per-session request budget cap the damage, even with valid credentials. |
| Credential leak via a compromised dependency on disk | The OS keeps keyring entries opaque to processes other than the one that wrote them. |

### What it does not protect against

| Threat | Notes |
| --- | --- |
| A compromised process running as the same user as tc | An attacker with your uid can read your keyring entries. Use OS-level user separation, such as a dedicated CI user. |
| Server-side compromise | The bearer signing key lives on the API server, so an attacker there can mint any bearer. We rotate the signing key in any incident response, and active bearers die at their exp. |

## Which key to use

| Caller | Key |
| --- | --- |
| AI agents and sub-agents | A tc_agent_ key with only the scopes the task needs, used through tc or the bearer endpoint, with a per-session budget. |
| CI | The OIDC exchange, so no secret is stored in the repository. |
| SIEMs and shared team integrations | An organisation key, so it does not depend on one person's account. |

## See also

- [CLI (`tc`)](https://threatcluster.io/docs/cli): the command-line client
- [API reference](https://threatcluster.io/about/api-reference): endpoint reference and base URL
- [API reference: authentication](https://threatcluster.io/about/api-reference#authentication)

## FAQ

Which key should an AI agent use?
A tc_agent_ key with only the scopes the agent needs. The agent exchanges it for a bearer token that lives 15 minutes, so a leaked bearer expires on its own.

What scopes does my personal tc_live_ key have?
The scopes your current plan allows. An upgrade widens it straight away and a downgrade narrows it. Agent keys keep the scopes you chose, within your plan.

How long does a bearer token last?
15 minutes for one minted from an agent key, 1 hour for one exchanged from a CI OIDC token. Revoking the agent key stops new bearers at once; existing ones run out at their expiry.

Can CI call the API without a stored secret?
Yes. GitHub Actions or GitLab exchange their own OIDC token for a read-only bearer. Ask us to add your repository and branch to the allowlist first.

What happens when a bearer's request budget runs out?
Every further request with that bearer returns 429. Mint a new bearer, or set a larger max_requests.

## Related

[CLI (tc) · →](https://threatcluster.io/docs/cli) · [Explore data as CSV and JSON · →](https://threatcluster.io/docs/explore-data) · [API reference · Every endpoint, parameter and response · →](https://threatcluster.io/about/api-reference)

---
Canonical: https://threatcluster.io/docs/agent-keys  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
