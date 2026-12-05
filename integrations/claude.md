# Give Claude live threat intelligence

> Add ThreatCluster to Claude in one click from the Claude directory. Claude gets 27 tools for incidents, IOCs, CVEs and leak-site victims.

Connect ThreatCluster from the Claude directory in one click and Claude gets 27 tools.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Connect to Claude](https://claude.ai/directory/threatcluster) · Use Claude Code · [MCP server guide](https://threatcluster.io/integrations/mcp)

## What do I need?

| Key needed | None for the directory connector (OAuth); a free key for Claude Code |
| --- | --- |
| Tools | 27 tools |
| Budget | Your own credits: 100 a day and 7 days on Free |
| Connector URL | https://threatcluster.io/mcp |

## Connect from the Claude directory

The connector signs you in with OAuth, so Claude calls the API as you, against your own credits.

### 1. Open the listing

Open [ThreatCluster in the Claude directory](https://claude.ai/directory/threatcluster) and select **Connect to Claude**. In the app it is under Customize, Connectors, Discover.

The listing shows the ten tools and the connector URL.

### 2. Sign in and accept

The only permission requested is offline access, so Claude can refresh its token without asking again.

You can revoke it later from Customize, Connectors.

### 3. Check it is connected

You return to the directory with the connector marked Connected. Every new chat can now use the tools.

Connected.

### 4. Allow the tool

Ask a question that needs live data. The first time Claude uses a tool it asks; **Always allow** stops the prompt for that tool.

Prompt: "Using ThreatCluster, which ransomware groups listed the most new victims in the last 7 days? Cite the ThreatCluster URLs."

### 5. Read the answer

Claude answers from the record, with a URL for every claim.

215 listings in the window, Cl0p first with 23. Listings are the groups' own claims.

### The 27 tools

- Search incident clusters, search everything, newest threats, a daily brief, early warnings and breaking stories
- Get a threat with its sources and validated indicators
- Look up up to 25 IPs, domains, URLs or hashes; recent validated indicators
- Look up an entity, pivot to related entities, trending entities
- Get one or up to 20 vulnerabilities with KEV, EPSS and exploit status; exploited vulnerabilities in a window
- Leak-site victims with a tally, a ransomware group profile, ransomware trends, names checked against leak sites
- Your watch feed, your alerts, your managed customers, your API budget
- With your approval each time: watch or unwatch topics, create alert rules for incidents or CVEs, create a saved feed, delete a rule

## What Claude Code needs

For Claude Code only. The directory connector needs none of this.

- A ThreatCluster account (Free works) and an API key from **Settings → API**, sent in the `X-API-Key` header
- Base URL: `https://threatcluster.io/api/public/v1`
- For the CLI: Python 3.10+ and `pipx`

## Setup: Claude Code

Claude Code runs shell commands, so it can use the ThreatCluster CLI like any other tool.

### 1. Install the CLI

```
pipx install threatcluster-cli
```

### 2. Sign in once

```
tc auth login
```

### 3. Ask a question

For example: "an alert just came in mentioning CVE-2024-3400, check ThreatCluster and pull the IOCs from the top cluster". Claude runs `tc vulns get`, `tc search` and `tc threats iocs` and reads the JSON.

### 4. Cap the session (optional)

`TC_SCOPES` narrows scopes, for example `TC_SCOPES=threats:read,iocs:read`. `TC_MAX_REQUESTS` caps requests before the session hits 429.

### Or use MCP

Nothing to install. See the [MCP server guide](https://threatcluster.io/integrations/mcp) for Claude Desktop and the tool table.

```
claude mcp add --transport http threatcluster https://threatcluster.io/mcp --header "X-API-Key: tc_live_…"
```

## Worked example

One search covers clusters, entities and the dark web. Without the CLI, Claude Code can call it with curl.

```
curl -H "X-API-Key: $TC_API_KEY" \
  "https://threatcluster.io/api/public/v1/search?q=CVE-2026-46037"
```

 `/search` also takes `limit`, `days` and `include_articles`. The response, trimmed:

```
{
  "query": "CVE-2026-46037",
  "clusters": [
    {
      "short_id": "cebb7ea4",
      "cluster_id": "da662236-d210-4fa9-8968-7b30cebb7ea4",
      "ai_title": "Multiple SUSE Kernel RT Security Updates Address Critical Vulnerabilities",
      "threat_score": 67.25,
      "article_count": 40
    }
  ],
  "entities": [
    {
      "entity_type": "cve",
      "entity_value": "CVE-2026-46037",
      "cluster_count": 4,
      "article_count": 15
    }
  ],
  "darkweb": [],
  "limit": 10,
  "total": 2
}
```

 Chain the `short_id` into `/threats/cebb7ea4`, `/threats/cebb7ea4/iocs` or `/threats/cebb7ea4/stix`.

## Budgets for agents

| Request | Credits |
| --- | --- |
| Most requests | 1 |
| IOC feed, STIX bundle | 3 |
| /search | 5 |
| Dark-web enrichment | 10 |

Every response carries `X-Request-Cost` and the rate headers. A spent budget returns `429` with `Retry-After`, and empty results are refunded.

For unattended setups, mint a scoped `tc_agent_` key. It exchanges at `POST /api/auth/agent/token` for a 15-minute bearer token with request caps; see [/cli](https://threatcluster.io/cli).

Endpoints: [API reference](https://threatcluster.io/about/api-reference) and [OpenAPI document](https://threatcluster.io/api/public/v1/docs). Credits by plan: [/pricing](https://threatcluster.io/pricing).

## Directory connector or Claude Code

|  | Claude directory connector | Claude Code |
| --- | --- | --- |
| Key | None: you sign in with OAuth | A free API key |
| Where | claude.ai and Claude Desktop | Your terminal |
| Tools | 27 tools | The same 27 tools |

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Claude Help Center: custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp)
- [Claude Code docs: MCP](https://code.claude.com/docs/en/mcp)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification/2025-06-18)

## FAQ

Do I need an API key for the Claude connector?
No. The directory connector signs you in with OAuth, so Claude calls the API as you against your own credits.

Can Claude change anything in my account?
Only what you let it. 21 of the 27 tools only read. Six can add watched topics, alert rules and saved feeds, or remove a rule or topic you name, and your client asks you before each of those runs.

What does a free account give Claude?
100 credits a day and a 7-day lookback.

How do I limit what Claude Code can do?
Use a scoped tc_agent_ key, or the CLI's TC_SCOPES and TC_MAX_REQUESTS environment variables.

## Related

[Lookup tool for LLM agents (script) · →](https://threatcluster.io/build/agent-tool) · [Give your AI agent threat intelligence · →](https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence)

---
Canonical: https://threatcluster.io/integrations/claude  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
