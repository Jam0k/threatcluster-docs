# Give your AI agent live threat intelligence

> Three ways to give Claude, ChatGPT, Cursor or any agent live threat intelligence: one-click connectors, the threatcluster-mcp server or the free REST API.

Connect Claude in one click, run npx -y threatcluster-mcp in any MCP client, or call the REST API with a free key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 18 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Claude connector](https://threatcluster.io/integrations/claude) · [MCP server](https://threatcluster.io/integrations/mcp)

## Why does it need live data?

A bare model answers security questions from training data that is months old. Asked about 20 new ransomware groups, 8 leading models were wrong 150 times out of 150, mostly with confident answers.

Given one ThreatCluster record, they were right 158 times out of 158 ([benchmark and method](https://threatcluster.io/about/llm-recency-benchmark)).

## Three routes

All free to start, and all read-only: the tools cannot change anything in your account.

| Route | Set-up | Sign-in | Best for |
| --- | --- | --- | --- |
| One-click connector | Install from the Claude directory, or add the connector in ChatGPT | OAuth with your ThreatCluster account | People asking questions in Claude or ChatGPT |
| MCP server | npx -y threatcluster-mcp or uvx threatcluster-mcp, or the hosted server at /mcp | API key in THREATCLUSTER_API_KEY, or OAuth on the hosted server | Editors, agent frameworks and any MCP client |
| REST API | Any HTTP client | X-API-Key header | Your own code, scripts and automations without MCP |

## Connectors

Install from the [Claude directory](https://threatcluster.io/integrations/claude) and sign in. Claude gets ten read-only tools over incidents, entity profiles, CVEs with [KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and [EPSS](https://www.first.org/epss/), and leak-site victims.

ChatGPT, Cursor, VS Code, Windsurf and Zed set-ups are on the [integrations pages](https://threatcluster.io/integrations).

## MCP server

MCP, published by Anthropic in November 2024, lets an AI client call tools on a server.

### 1. Get a free key

100 credits a day, from the [API page](https://threatcluster.io/api).

### 2. Run the server

```
npx -y threatcluster-mcp     # or: uvx threatcluster-mcp
```

### 3. Give it the key

Set `THREATCLUSTER_API_KEY` in your client's MCP settings.

### 4. Ask about something recent

Try "which ransomware groups listed a UK victim this week?" and check the answer cites ThreatCluster links.

### Hosted, with OAuth

No local process: `https://threatcluster.io/mcp`. It is in the [official MCP registry](https://registry.modelcontextprotocol.io) as `io.github.Jam0k/threatcluster`.

The package is on npm and [PyPI](https://pypi.org/project/threatcluster-mcp/); npm counted 1,109 downloads in November 2026. Spec: [modelcontextprotocol.io](https://modelcontextprotocol.io/).

### A working example

A SOC triage agent in about 80 lines that takes an alert and returns a cited verdict.

[soc-triage-agent](https://github.com/Jam0k/soc-triage-agent)

## REST API

Every response carries source URLs for citation and the credits it cost. Empty results are refunded.

```
curl -s "https://threatcluster.io/api/public/v1/search?q=lockbit&days=7" \
  -H "X-API-Key: tc_live_..."
```

 All endpoints are in the [API reference](https://threatcluster.io/about/api-reference).

## What should the agent do?

Let the model pick its tools, with one house rule: threat facts come from tools, never from memory.

| Pattern | Question |
| --- | --- |
| Triage | Is this alert real? Resolve the indicators, check the CVE, cite the reporting. |
| Stack watch | Did anything in our vendors become exploitable this week? |
| Context | What is this actor, and who have they hit? |

### Limits to set

Every tool call spends credits, so cap calls per question and check what is left with the `api_budget` tool.

A free key sees the last 7 days, so an agent on Free says nothing about older events. That is the key's window, not missing data.

## FAQ

How do I connect Claude to live threat intelligence?
Install ThreatCluster from the Claude directory and sign in; Claude gets ten read-only tools. Or run the MCP server locally with npx -y threatcluster-mcp.

Why does an AI agent need a threat intelligence API?
LLM training data is months old. Without data, 8 leading models were wrong 150 times out of 150 on new ransomware groups; with one ThreatCluster record they were right 158 times out of 158.

Which AI clients work with it?
Claude, ChatGPT and any MCP client, including Cursor, VS Code, Windsurf, Zed and Claude Code. Anything that can make an HTTP request can use the REST API.

What does a question cost?
Each tool call spends credits: 1 for most lookups, 5 for a search across everything, and empty results are refunded. A free key has 100 credits a day.

Should I use the hosted MCP server or run it locally?
The hosted server at threatcluster.io/mcp signs in with OAuth and suits Claude and ChatGPT. The local package reads an API key from an environment variable and suits editors, agent frameworks and CI.

---
Canonical: https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
