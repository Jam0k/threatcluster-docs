# The tc command line

> Query threats, IOCs, CVEs and ransomware leak-site victims from the tc command line or as an agent tool. JSON on stdout, scoped keys, free on every plan.

Threats, IOCs, CVEs and leak-site victims as JSON on stdout. tc v0.1.2, free on every plan.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last verified against PyPI 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [CLI reference](https://threatcluster.io/docs/cli) · [PyPI](https://pypi.org/project/threatcluster-cli/)

## Install

macOS, Linux and Windows, Python 3.10+.

```
pipx install threatcluster-cli
tc auth login
tc threats list --limit 5

# pipe into jq
tc threats list --limit 3 | jq '.threats[].ai_title'
```

 tc auth login takes a key from Settings and keeps it in the OS keyring. On Linux, put ~/.local/bin first on your PATH so it wins over the kernel's own tc.

## Three ways in

All three share the same keys, scopes and audit trail.

| Surface | What you get | Docs |
| --- | --- | --- |
| REST API | 90+ endpoints under /api/public/v1/* | API reference |
| CLI | JSON to stdout, NDJSON with --watch, stdin chaining with -. Use it in cron, CI and shell pipelines. | CLI reference |
| Agent tool | Claude Code, Cursor, Aider and any agent with a shell call tc. For typed tool calls (Claude API, OpenAI, LangChain), wrap a command in a Python adapter. | Agent keys and scopes |
| MCP server | The same ten tools in Claude Desktop, Claude Code, Cursor and VS Code, with the credit cost of each call. | MCP server |

## Credentials

Built for the case where an LLM holds the key.

| Tokens | A 15-minute bearer token is minted from your API key at /api/auth/agent/token. The key itself is never sent on a data request. |
| --- | --- |
| Scopes | A key carries only the scopes its plan allows. A sub-process gets a strictly narrower scope than its parent. |
| Session cap | TC_MAX_REQUESTS caps what one session can read, so a runaway loop stops there. |
| Storage | Kept in the OS keyring, never in a plain file, and only sent over HTTPS. |

More in the security model section of the [CLI reference](https://threatcluster.io/docs/cli).

## Commands

Every command takes --help. Most calls cost 1 credit, a search 5.

| Command | Returns | Scope |
| --- | --- | --- |
| tc search <query> | Entities and threats for a name | entities:read + threats:read |
| tc threats {list,get,iocs,stix} | Threat clusters, their IOCs and STIX bundles | threats:read / iocs:read |
| tc iocs {feed,export} | Indicator feed and bulk export | iocs:read |
| tc entities {search,get,related,trending} | Actors, malware, tools and their relations | entities:read |
| tc vulns {list,get} | CVE list and detail | vulns:read |
| tc darkweb ransomware victims | Ransomware leak-site victims | darkweb:read |
| tc darkweb keyword-hits | Dark-web keyword matches (Business) | darkweb:read |
| tc feeds {list,get} | Your custom intel feeds | feeds:read |
| tc cluster open <id> | Print and open a cluster's web URL | none |
| tc auth {login,status,logout} | Manage the local credential | none |

Every flag is in the [CLI reference](https://threatcluster.io/docs/cli). Credits per plan are under [limits](https://threatcluster.io/api#limits).

## FAQ

How do I install the ThreatCluster CLI?
Run pipx install threatcluster-cli (or pip install in a virtual environment) on Python 3.10 or later. Then run tc auth login and paste a key from Settings, CLI.

Which plan do I need?
None. Every plan has CLI and API keys; the free key is read-only over the last 7 days with 100 credits a day.

How long do the tokens last?
Bearer tokens live 15 minutes and the CLI refreshes them. The API key stays in your OS keyring and is never sent on a data request.

Running tc opens the Linux traffic-control tool. What now?
Linux ships its own tc at /usr/sbin/tc. Put ~/.local/bin first on your PATH, then check with which tc.

What does HTTP 403 insufficient_scope mean?
The key lacks the scope that command needs. Mint a new key with that scope, or run tc auth login to replace the local credential.

Can an AI agent run tc?
Yes, any agent that runs a shell: JSON goes to stdout, errors to stderr with a non-zero exit code. Give each agent its own key, narrowed with TC_SCOPES and capped with TC_MAX_REQUESTS.

---
Canonical: https://threatcluster.io/cli  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
