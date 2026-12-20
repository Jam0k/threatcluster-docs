# API reference

> Reference for all 96 ThreatCluster API endpoints: threats, entities, IOCs, dark web, CVEs, Ask AI, feeds and alerts, with parameters and credit costs.

96 endpoints under /api/public/v1, grouped by what they return.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 12 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Quick start](https://threatcluster.io/api#quick-start) · [Interactive view](https://threatcluster.io/api/public/v1/docs) · [openapi.json](https://threatcluster.io/api/public/v1/openapi.json)

## Endpoint groups

Base URL https://threatcluster.io/api/public/v1. Every group page is generated from the OpenAPI document.

| Group | Endpoints | Plan | Scope | What it returns |
| --- | --- | --- | --- | --- |
| Dark web | 10 | Every plan | darkweb:read | Ransomware leak-site listings, groups and victim records from our own collection. A listing is a claim by the group, not a confirmed breach. |
| Threats | 11 | Every plan | threats:read | Incident clusters: the deduplicated, scored record per story, with its articles, entities, IOCs and STIX export. |
| Entities | 6 | Every plan | entities:read | Threat actors, malware, tools, companies, products, CVEs, countries and industries, with profiles and the incidents they appear in. |
| IOCs | 4 | Every plan | iocs:read | Validated indicators as a rolling feed, export or reverse lookup, in JSON, text, CSV and STIX. |
| Vulnerabilities | 6 | Every plan | vulns:read | CVEs joined with CISA KEV, FIRST EPSS and exploitation reporting. |
| Ask AI | 2 | Starter and up | ai:read | Cited answers about one incident or across the corpus. |
| Feeds | 11 | Starter and up; watched keywords on every plan | feeds:read, feeds:write, watches:write | Saved feeds built from typed entities or keywords, and the personal keywords behind feed_type=my_feed. |
| Alerts | 28 | Starter and up | alerts:read, alerts:write | Alert rules for stories, CVEs and leak-site listings, and the webhooks they deliver to. |
| Compliance log | 1 | Starter and up | alerts:read | What your alert rules fired and how each alert was handled. |
| Assets | 3 | Starter and up | feeds:read, feeds:write | Send an asset list; each import keeps two alert rules for the products on it. |
| Monitoring | 3 | Starter and up | darkweb:read, feeds:write | Your company name and domains, and the leak-site postings that name them. |
| Managed customers | 7 | Business | mssp:read, mssp:write | Per-customer scoping for teams that manage several client estates. |
| Stats | 2 | Every plan | threats:read | Corpus counts and status. |
| Account | 2 | Every plan | none | Credits left, tier and scopes for the calling key. Free to call. |

## First call

### 1. Make a key

Sign up (no card) and make a key in [Settings, API](https://threatcluster.io/settings#api). [Get started](https://threatcluster.io/get-started) walks through it.

### 2. Call an endpoint

```
curl -i -H "X-API-Key: $TC_KEY" "https://threatcluster.io/api/public/v1/threats?limit=1"
```

 A real free-key record from 1 December 2026, trimmed. The full row is in the [GET /threats example](https://threatcluster.io/about/api-reference/threats#get-threats).

```
{
  "threats": [
    {
      "cluster_id": "136f4be9-5d32-4ffd-831b-82472151987b",
      "ai_title": "React Server Components RCE Vulnerability CVE-2025-55182 Disclosed and Patched",
      "slug": "react-server-components-rce-vulnerability-cve-2025-55182-dis-2151987b",
      "threat_score": 86.95771500000001,
      "article_count": 1,
      "ioc_count": 0,
      "sources": [
        "Sploitus"
      ],
      "created_at": "2026-12-01T10:17:56.641260+00:00"
    }
  ],
  "count": 1,
  "limit": 1,
  "offset": 0,
  "tier": "free",
  "lookback_days": 7
}
```

### 3. Read the headers

Every budgeted response has X-Request-Cost. Free keys also get X-RateLimit-Limit, X-RateLimit-Remaining and X-RateLimit-Reset.

GET /me shows the balance and costs nothing.

## Conventions

| Authentication | Send your tc_live_ key as X-API-Key; it holds the scopes your plan allows. A call outside them returns 403 insufficient_scope naming the scope. Agents and CI can use short-lived bearer tokens (agent keys and scopes). |
| --- | --- |
| Credits | Each call costs the credits on its page. A 404 or an empty search refunds them. |
| Free tier | Free keys get 100 credits a day, the last 7 days, 10 rows per list and trimmed records. Older data returns 403 lookback_exceeded. |
| Errors | JSON with an error code and a message. 429 has Retry-After. Each group page lists its codes. |
| Versioning | /v1 keeps its shape; breaking changes go to /v2. |

## Standards and sources

| Standard | Used for |
| --- | --- |
| RFC 9110, HTTP Semantics | Status codes and headers |
| RFC 6585 | 429 Too Many Requests and Retry-After |
| RFC 3339 | The ISO 8601 timestamps |
| OpenAPI 3.1.0 | The API description |
| OASIS STIX 2.1 and TAXII 2.1 | IOC and incident exports |
| CISA KEV, FIRST EPSS and NIST NVD | Vulnerability fields |
| MITRE D3FEND and MITRE ATT&CK | The D3FEND and attack-flow endpoints |

## FAQ

Is any data available without a key?
Yes. Everything on /explore is a CSV or JSON file with no key: the entities on the move, countries named and ransomware victims by country, and daily activity. See Explore data as CSV and JSON, or clone the daily snapshots on GitHub.

How do I authenticate?
Send your key in the X-API-Key header; any account, Free included, can make one in Settings. AI agents and CI can use short-lived bearer tokens instead (see agent keys).

What is a credit?
The unit of the daily allowance: most calls cost 1, the IOC feed and STIX bundles 3, /search 5, a full dark-web victim record 10, Ask AI 25 or 50, and GET /me nothing. Free keys get 100 a day, Starter 1,000, Growth 5,000 and Business 10,000 plus 10,000 per managed customer.

What happens when a call fails?
You get JSON with an error code and a message. 401 is a bad key, 403 a missing scope or (free keys) a record outside 7 days, 404 nothing found (refunded), 429 a rate or daily limit with Retry-After.

How do I page through results?
List endpoints take limit with offset, or page with limit; each group page says which. Free keys get at most 10 rows a list.

How do I poll for new data without paying twice?
Pass since, or ingested_since where an endpoint has it, set to the newest timestamp you stored last run. One call then covers only what changed.

---
Canonical: https://threatcluster.io/about/api-reference  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
