# CLI (tc)

> Hardened command-line client for ThreatCluster. Built for AI agents and humans. Install, authenticate, and query threat data from your terminal.

Hardened command-line client for ThreatCluster.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 29 April 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [API reference](https://threatcluster.io/about/api-reference)

`tc` is the official ThreatCluster command-line client. It is built for AI agents that shell out, and for people who pipe JSON through `jq`.

It wraps the [public REST API](https://threatcluster.io/about/api-reference) and adds no new data. It adds credential storage, bearer caching, scope downgrade for sub-processes and structured errors.

For Go, JS or Rust, call the [API](https://threatcluster.io/about/api-reference) directly. For shell scripts, agent tools and interactive work, use `tc`.

## Quick start

```
# 1. Install from PyPI
pipx install threatcluster-cli

# 2. Mint an agent key in the web UI · #    Settings → CLI → "Mint key" → copy the tc_agent_… value once · # 3. Log in (paste the key when prompted)
tc auth login

# 4. Use it
tc threats list --limit 5 | jq -r '.threats[].ai_title'
tc search "Volt Typhoon" --limit 10
tc darkweb ransomware victims --group lockbit
```

Package on PyPI: [https://pypi.org/project/threatcluster-cli/](https://pypi.org/project/threatcluster-cli/)

## Install

### Recommended: pipx

```
pipx install threatcluster-cli
```

[`pipx`](https://pipx.pypa.io/) installs `tc` into its own Python environment and puts it on your `PATH`. To get pipx: `python3 -m pip install --user pipx && pipx ensurepath`.

To pin a version, run `pipx install threatcluster-cli==<x.y.z>`.

If the Linux traffic-control `tc` is at `/usr/sbin/tc`, put `~/.local/bin` first on your `PATH`:

```
echo · 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
exec · $SHELL · which tc                                     # → ~/.local/bin/tc
```

### One-off: uvx

```
uvx tc threats list --limit 5
```

Use it in CI or to try `tc` without installing.

### From source

```
git clone https://github.com/Jam0k/threatcluster-cli
pipx install ./threatcluster-cli
# or, for an editable install while iterating:
pipx install --editable ./threatcluster-cli
```

### Shell completion

```
tc --install-completion bash    # or zsh, fish, powershell · exec · $SHELL
tc thr<TAB>                     # → tc threats
```

## Authentication

`tc` uses two credentials. [Agent keys & scopes](https://threatcluster.io/docs/agent-keys) explains the design.

| Credential | Lifetime | Where it lives | Sent on data requests |
| --- | --- | --- | --- |
| Refresh credential (tc_agent_… or legacy tc_live_…) | Long-lived, scoped | OS keyring | Never |
| Bearer JWT | 15 minutes, minted from the refresh credential | Process memory only | Every API call |

You only paste the refresh credential. `tc` handles the bearer.

### `tc auth login`

```
tc auth login
```

It asks for the refresh credential (input hidden), mints one bearer to check it, then saves it.

`tc` uses the first store that is available:

| Order | Store | Notes |
| --- | --- | --- |
| 1 | TC_REFRESH_TOKEN env var | For CI. Skips storage. |
| 2 | OS keyring, via the keyring library | Keychain (macOS), SecretService (Linux desktop), Credential Manager (Windows). Encrypted at rest by the OS. |
| 3 | ~/.config/tc-cli/credentials | 0600 file, current uid only. Used when no keyring exists (headless Linux). |

`tc` refuses to load the credential file if its mode is not 0600 or another user owns it.

### `tc auth status`

```
tc auth status            # short
tc auth status --verbose  # full diagnostics
```

```
{ · "api_url" · : · "https://threatcluster.io" · , · "authenticated" · : · true · , · "bearer_expires_in" · : · 900 · , · "key_id" · : · "tk_e5fdefc9" · , · "org_id" · : · null · , · "org_name" · : · null · , · "scopes" · : · [ · "darkweb:read" · , · "entities:read" · , · "feeds:read" · , · "iocs:read" · , · "threats:read" · , · "vulns:read" · ] · , · "storage" · : · "keyring_or_file" · , · "token_prefix" · : · "tc_agent_fDr…" · }
```

`--verbose` adds `bearer_jti`, `bearer_session_id`, `bearer_max_requests` and `storage_detail` (the storage backend class). Use it to debug a bad setup.

### `tc auth logout`

```
tc auth logout · # hard kill: revokes server-side AND clears local
tc auth logout --keep-remote  # local-only clear (you're moving the key)
```

By default it calls `POST /api/auth/agent/self-revoke`, so the credential stops working on every machine.

## Configuration

All environment variables are optional.

| Variable | Default | Purpose |
| --- | --- | --- |
| TC_API_URL | https://threatcluster.io | Override API base. Plaintext http:// is rejected unless target is 127.0.0.1/localhost. |
| TC_REFRESH_TOKEN | none | Refresh credential. Overrides keyring + file. Intended for CI. |
| TC_SCOPES | (full set) | Comma-separated subset to request when minting a bearer. Cannot exceed the refresh credential's scopes. |
| TC_SESSION_ID | none | String identifier for per-session request budgeting. |
| TC_MAX_REQUESTS | none | Cap requests per TC_SESSION_ID; later requests get 429. |
| TC_PROPAGATE_AUTH | 0 | If 1, pass TC_REFRESH_TOKEN to subprocesses. Off by default. |
| TC_DEBUG | 0 | If 1, print redacted requests to stderr. |

## Output

Commands print JSON to stdout and errors to stderr.

`tc iocs feed`, `tc iocs export` and `tc threats stix` may return plain text (one IOC per line, STIX bundles). `tc` prints it as-is, so you can pipe it into `grep`, `sort` or a SIEM.

## Commands

### Top-level

| Command | Scope | Purpose |
| --- | --- | --- |
| tc auth login \| status \| logout | none (local) | Manage local credential |
| tc search <query> | entities:read + threats:read | Smart router across entities + threats |
| tc threats {list,get,iocs,stix} | threats:read / iocs:read | Threat clusters and their IOCs |
| tc iocs {feed,export} | iocs:read | Indicator feed and bulk export |
| tc entities {search,get,related,trending} | entities:read | Actors, malware, tools |
| tc vulns {list,get} | vulns:read | CVE list and detail |
| tc darkweb ransomware victims | darkweb:read | Ransomware leak-site victims |
| tc darkweb breaches | darkweb:read | Dark-web breach data |
| tc darkweb keyword-hits | darkweb:read | Dark-web keyword matches (Business tier) |
| tc feeds {list,get} | feeds:read | Your custom intel feeds |
| tc cluster open <id> | none (local) | Print + open a cluster's web URL |

### Stdin chaining (`-`)

Any command that takes a positional `id`/`identifier` accepts `-`. It then reads whitespace-separated ids from stdin.

```
# IOCs for the top 5 trending threats
tc threats list --limit 5 \
  | jq -r '.threats[].cluster_id' \
  | tc threats iocs -

# STIX export of every "ransomware" cluster
tc threats list --query ransomware --limit 50 \
  | jq -r '.threats[].cluster_id' \
  | tc threats stix -

# CVE detail for everything in the past 24h
tc vulns list --since 24h \
  | jq -r '.cves[].cve_id' \
  | tc vulns get -
```

### `--watch` (live feeds)

`tc threats list`, `tc darkweb ransomware victims`, `tc darkweb breaches` and `tc vulns list` support `--watch`. Each polls on an interval and prints only new items as NDJSON (one JSON document per line); Ctrl+C stops it.

```
# Live ransomware feed into Slack
tc darkweb ransomware victims --watch --interval 60 \
  | while · read line; do
      msg=$(echo · "$line" | jq -r '"new victim: \(.group): \(.name)"')
      curl -s -X POST -d "{\"text\":\"$msg\"}" · "$SLACK_WEBHOOK_URL" · done · # Live CVE feed (slow-moving, 2-min default interval)
tc vulns list --watch --severity CRITICAL

# Watch threats matching a keyword
tc threats list --query lockbit --watch --interval 30
```

`--interval` is in seconds. The default is 60s, or 120s for vulns.

The first poll only records what exists. If nothing new arrives after that, you see no output.

### `tc search` (smart router)

```
tc search <query> [--limit N] [--only entities|threats]
```

It calls `/entities/search` and `/threats?keyword=…`, then merges the results into one shape:

```
{ · "query" · : · "Volt Typhoon" · , · "count" · : · 5 · , · "results" · : · [ · { · "kind" · : · "entity" · , · "type" · : · "apt_group" · , · "value" · : · "Volt Typhoon" · , · "score" · : · 4 · , · "raw" · : · {...} · } · , · { · "kind" · : · "threat" · , · "id" · : · "1796fc13-…" · , · "title" · : · "…" · , · "score" · : · 87.2 · , · "summary" · : · "…" · } · ] · }
```

Use `--only entities` to pin down a name. Use `--only threats` for news coverage only.

### Other commands

Every subcommand has `--help`:

```
tc threats list --help
tc darkweb ransomware --help
tc cluster open --help
```

## Cookbook

### Per-session containment for sub-agents

To narrow a bearer for a subprocess, set `TC_SCOPES`, `TC_SESSION_ID` and `TC_MAX_REQUESTS`. See Containment for agent loops.

### Use in CI

GitHub Actions and GitLab CI can authenticate with OIDC, with no stored secret. The CLI detects CI by itself:

```
- · name: · Query · ThreatCluster · run: · |
    pipx install threatcluster-cli
    tc threats list --query "$KEYWORD" --limit 50 > threats.json
 · env: · TC_API_URL: · https://threatcluster.io · # OIDC handled automatically by the CLI; no secret in env
```

We have to add your repo to the server allowlist first. See [Agent keys & scopes](https://threatcluster.io/docs/agent-keys#ci-oidc-exchange).

### Pivoting between terminal and web

```
# Open a cluster in your browser
tc threats list --query "lockbit" --limit 1 \
  | jq -r '.threats[].cluster_id' \
  | tc cluster open -

# Or just print the URL
tc cluster open <cluster-id> --no-browser
```

`tc cluster open` takes a full cluster UUID or its 8-char short_id. A UUID becomes its last 8 hex chars, dashes stripped, and the URL is `https://threatcluster.io/cluster/<short_id>`.

### Bulk IOC export for SIEM

```
# Bulk JSON with confidence + reason metadata, last 7 days
tc iocs export --format json --hours 168 > tc-iocs.json

# Plain-text feeds, one IOC per line: drop into a blocklist
tc iocs feed --type ip   > ip-blocklist.txt
tc iocs feed --type · hash > hash-feed.txt

# For a STIX 2.1 bundle, export per-cluster instead:
tc threats stix <cluster-id> > cluster.stix
```

| Option | Values |
| --- | --- |
| tc iocs feed --type | all, ip, domain or hash. all also includes crypto wallet addresses. |
| tc iocs feed --hours | Default 720 (30 days) |
| tc iocs export | No STIX. Use tc threats stix per cluster. |

Email addresses are not collected.

## Use with AI agents

`tc` is the supported way to give an AI agent access to ThreatCluster. Every command emits JSON, errors go to stderr with non-zero exit codes, and scopes and request budgets can be set per task.

MCP clients can use the [ThreatCluster MCP server](https://threatcluster.io/integrations/mcp) (the [Model Context Protocol](https://modelcontextprotocol.io/)) instead. Both use the same API.

### Claude Code (and any shell-running agent)

Claude Code, Cursor, Aider and any agent that runs shell commands can use `tc` directly. Log in once on the machine, then let the agent run commands.

```
# One-time setup on the agent's host
pipx install threatcluster-cli
tc auth login          # paste a refresh credential · # The agent now runs commands like any other tool
tc threats list --query "lockbit" --limit 10
tc darkweb ransomware victims --days 1
tc iocs feed --type · hash
```

To show the agent what exists, point it at this page or let it run `tc --help` and `tc threats --help`. The help text is short and machine-readable.

### Mint a per-agent key

Give each agent its own key, never your personal credential.

1. Go to Settings → CLI → Mint key.
2. Tick only the scopes the agent needs, such as `threats:read` and `iocs:read`. Leave `darkweb:read` off if it is not needed.
3. Name the key after the agent (`claude-code-soc-bot`).
4. On the agent's host, run `TC_REFRESH_TOKEN=tc_agent_… tc auth login`, or paste the key into `tc auth login`.
5. If the key leaks, revoke it on the same Settings page. The agent stops working within about 15 minutes (bearer TTL).

[Agent keys & scopes](https://threatcluster.io/docs/agent-keys) lists every scope.

### Containment for agent loops

These env vars cap what a runaway or compromised agent can do with a valid credential. Use them in CI and in any long-lived agent.

```
# Per-task scope downgrade: child cannot escalate
TC_SCOPES=threats:read,iocs:read \
TC_SESSION_ID="agent-task-$(uuidgen)" \
TC_MAX_REQUESTS=100 \
  tc threats list --limit 5
```

| Control | Effect |
| --- | --- |
| Scope downgrade | The bearer gets only the scopes you list. The server rejects scopes the parent credential lacks, so the agent cannot give itself admin:write. |
| Session budget | The first 100 requests under this session id succeed and the 101st gets HTTP 429. This caps a tight loop or a prompt-injection scrape. |
| 15-minute bearer TTL | A stolen bearer expires fast, even without a budget. |

### Wrapping `tc` as a custom tool

Some frameworks expect typed tools (Claude API tool use, OpenAI function calling, LangChain). Wrap each intent in its own tool and never pass raw `tc` argv to the model.

```
import json, subprocess

def · search_threats(query: str, limit: int = 10) -> dict:
    """Search ThreatCluster for clusters matching `query`."""
    out = subprocess.run(
        ["tc", "search", query, "--limit", str(limit)],
        capture_output=True, text=True, check=True,
        env={"TC_SCOPES": "threats:read,entities:read",
             "TC_MAX_REQUESTS": "20",
             "TC_SESSION_ID": f"search-{query[:20]}",
             **dict(__import__("os").environ)},
    )
    return json.loads(out.stdout)
```

Each tool sets its own minimum `TC_SCOPES` and a small `TC_MAX_REQUESTS`. Your code picks the scopes, never the model.

### MCP / Claude Desktop

Claude Desktop and other MCP clients should use the ThreatCluster MCP server: the hosted endpoint at `https://threatcluster.io/mcp` or the `threatcluster-mcp` npm package. Setup is on [the MCP integration page](https://threatcluster.io/integrations/mcp).

## Security model

These are the threats `tc` defends against when an AI agent shells out to it.

| Threat | Defence |
| --- | --- |
| Credential theft from disk | The OS encrypts the keyring. The file fallback is 0600 and uid-checked. |
| Credential theft from the process table | The --api-key flag is rejected, because argv leaks via /proc/<pid>/cmdline. Pass the key via env or storage only. |
| Credential leak via subprocess inheritance | TC_REFRESH_TOKEN is removed from the child env unless TC_PROPAGATE_AUTH=1 is set. |
| Credential leak via logs | The HTTP client strips Authorization and X-API-Key from debug output (checked by a unit test). |
| Plaintext interception | http:// URLs are refused unless the host is 127.0.0.1 or localhost. |
| Prompt-injection scraping | A compromised agent with a valid bearer can still read data within its scopes. Limit it with per-task scopes (TC_SCOPES=threats:read tc …), a session cap (TC_MAX_REQUESTS=50 TC_SESSION_ID=foo tc …) and the 15-minute bearer TTL. |

## Troubleshooting

### `could not reach <url>: ConnectError: Name or service not known`

`TC_API_URL` is unset or wrong. The default is `https://threatcluster.io`.

```
export TC_API_URL=http://localhost:8000   # local dev · export TC_API_URL=https://threatcluster.io   # prod (default)
```

### `refusing plaintext HTTP to non-loopback host`

`TC_API_URL` starts with `http://` and points at a remote host. Use `https://`, or `http://127.0.0.1:…` for local work.

### `<file> has insecure mode 0o644; run chmod 0600 on it or delete and re-login`

Something widened the credential file's permissions. Fix it with either command:

```
chmod 0600 ~/.config/tc-cli/credentials
# or
tc auth logout && tc auth login
```

### `HTTP 403: insufficient_scope`

The key lacks the scope this command needs. Mint a new key in Settings → CLI with that scope ticked, then run `tc auth login` to replace the local credential.

### `HTTP 403: scope_elevation_rejected`

`TC_SCOPES` asks for a scope (say `foo:read`) that your refresh credential lacks. Remove the env var, or mint a new key that includes `foo:read`.

### `HTTP 429: session_budget_exceeded`

You hit the `TC_MAX_REQUESTS` cap for this `TC_SESSION_ID`. Start a new `tc` invocation with a fresh `TC_SESSION_ID`, or none.

### `HTTP 401: bearer expired`

Bearers live 15 minutes and the CLI refreshes them. If you still see this, your clock is more than 30 seconds off the server's; sync NTP.

### `tc` runs the kernel `tc` (Linux traffic control)

```
which -a tc
# /usr/sbin/tc      ← kernel tool (wrong) · # /home/you/.local/bin/tc    ← ours
```

Put `~/.local/bin` first on your PATH:

```
echo · 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
exec · $SHELL
```

## Versioning

`threatcluster-cli` follows [SemVer](https://semver.org). Minor and patch versions are backward-compatible, and major versions are listed in `cli/CHANGELOG.md` and the release notes.

The CLI calls a fixed URL prefix (`/api/public/v1/*`). A breaking server change gets a new prefix.

## See also

- [`threatcluster-cli` on PyPI](https://pypi.org/project/threatcluster-cli/): install source and version history
- [API Reference](https://threatcluster.io/about/api-reference): the REST endpoints
- [Agent keys & scopes](https://threatcluster.io/docs/agent-keys): credential design and scope reference
- [IOC exports](https://threatcluster.io/formats): STIX, CSV and JSON export formats
- [Custom feeds](https://threatcluster.io/about/api-reference/feeds): what the `feeds` commands act on

## FAQ

Which IOC types can tc iocs return?
ip, domain and hash, or all, which also includes crypto wallet addresses. Email addresses are not collected.

Why do I get HTTP 403 insufficient_scope?
The key was minted without the scope the command needs. Mint a new key in Settings, CLI with that scope ticked, then run tc auth login.

Why do I get HTTP 429 session_budget_exceeded?
You reached the TC_MAX_REQUESTS cap for this TC_SESSION_ID. Start a new tc invocation with a fresh session id, or none.

Why do I get HTTP 401 bearer expired?
Bearers live 15 minutes and tc refreshes them itself. If you still see this, your clock is more than 30 seconds off the server's; sync it with NTP.

Does tc replace the MCP server?
No. Both use the same API. tc suits agents that run shell commands; the MCP server suits MCP clients such as Claude Desktop.

## Related

[Agent keys & scopes · →](https://threatcluster.io/docs/agent-keys) · [Explore data as CSV and JSON · →](https://threatcluster.io/docs/explore-data) · [API reference · Every endpoint, parameter and response · →](https://threatcluster.io/about/api-reference)

---
Canonical: https://threatcluster.io/docs/cli  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
