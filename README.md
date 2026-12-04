# ThreatCluster docs

Commercial use needs a licence. The documentation is free to read and link to. Data from the API is free for research and non-commercial use with attribution; commercial redistribution needs a licence ([terms](https://threatcluster.io/terms#data-licensing)).

The ThreatCluster API documentation as Markdown, synced from [threatcluster.io](https://threatcluster.io). ThreatCluster clusters reporting from 30,000+ sources and ransomware leak sites into scored incident records, and serves them through a REST API, IOC feeds, TAXII 2.1 and an MCP server.

## What's here

| Folder | What it holds |
| --- | --- |
| [`api/openapi.json`](api/openapi.json) | The OpenAPI document for `/api/public/v1` |
| [`api/reference`](api/reference) | Every endpoint by group: parameters, response fields, credit cost and example responses |
| [`guides`](guides) | Task guides: check an IOC, is a CVE exploited, track leak sites, Sentinel, TAXII, DNS blocklists |
| [`integrations`](integrations) | MISP, SIEM, SOAR and other integrations |
| [`scripts-and-examples`](scripts-and-examples) | Runnable scripts with their real output and credit cost |
| [`overview`](overview) | API, pricing, CLI, formats and feeds overviews |

## Quick start

```
curl -H "X-API-Key: $TC_KEY" "https://threatcluster.io/api/public/v1/iocs/lookup?value=64.95.13.164"
```

A free key is in [Settings, API](https://threatcluster.io/settings#api) after sign-up. No card needed.

## How this repo is kept current

`scripts/sync.py` fetches each page's Markdown version from the site (every docs page answers at its own URL plus `.md`) and the OpenAPI document, then records what changed in [CHANGELOG.md](CHANGELOG.md). The site is the source of truth: report errors at [threatcluster.io/corrections](https://threatcluster.io/corrections), not as pull requests to these files.
