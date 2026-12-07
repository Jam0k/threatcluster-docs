# IOCs endpoints

> Validated indicators of compromise as a rolling feed, an export or a reverse lookup, in JSON, text or CSV. 4 endpoints with parameters and credit costs.

Validated indicators as a feed, export or lookup, in JSON, text and CSV. Feed and export are Starter and up.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /iocs/categories | Free | iocs:read |
| GET | /iocs/export | 3 | iocs:read |
| GET | /iocs/feed | 3 | iocs:read |
| GET | /iocs/lookup | 1 | iocs:read |

## GET · /iocs/categories

IOC categories with live counts and feed links

Free to call · scope `iocs:read`

Every IOC category, with its description, 30-day counts by indicator type and feed links. Use a slug as the `category` filter on /iocs/feed and /iocs/export. Free: costs no credits.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/categories"
```

### Response fields

Costs no credits. Counts cover the public indicator set over the last 30 days.

| Field | Type | Meaning |
| --- | --- | --- |
| window_days | integer | Days the counts cover (30) |
| uncategorised | integer | Indicators in the window with no category |
| categories | array | One row per category |
| categories[].slug | string | Category id, for the category filter on /iocs/feed and /iocs/export |
| categories[].label | string | Display name |
| categories[].description | string | What the category means |
| categories[].count | integer | Indicators in this category |
| categories[].counts | object | Counts by kind: domains, ips, hashes, crypto |
| categories[].page | string or null | Path of the category's web page, or null when it has none |
| categories[].feeds | object | Public file URLs: json, rss, txt, csv, domains, ips, hashes, crypto |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "window_days": 30,
  "uncategorised": 0,
  "categories": [
    {
      "slug": "c2",
      "label": "Command and control",
      "description": "Servers that malware and operators use to send instructions and receive results.",
      "count": 236,
      "counts": {
        "domains": 146,
        "ips": 68,
        "hashes": 22,
        "crypto": 0
      },
      "page": "/iocs/c2",
      "feeds": {
        "json": "https://threatcluster.io/api/iocs/public/category/c2/feed.json",
        "rss": "https://threatcluster.io/api/iocs/public/category/c2/feed.xml",
        "txt": "https://threatcluster.io/api/iocs/public/category/c2/feed.txt",
        "csv": "https://threatcluster.io/api/iocs/public/category/c2/feed.csv",
        "domains": "https://threatcluster.io/api/iocs/public/category/c2/domains.txt",
        "ips": "https://threatcluster.io/api/iocs/public/category/c2/ips.txt",
        "hashes": "https://threatcluster.io/api/iocs/public/category/c2/hashes.txt",
        "crypto": "https://threatcluster.io/api/iocs/public/category/c2/crypto.txt"
      }
    },
    {
      "slug": "malware",
      "label": "Malware",
      "description": "Malware samples, and the hosts that serve malicious payloads, loaders and staged configuration.",
      "count": 951,
      "counts": {
        "domains": 156,
        "ips": 32,
        "hashes": 763,
        "crypto": 0
      },
      "page": "/iocs/malware",
      "feeds": {
        "json": "https://threatcluster.io/api/iocs/public/category/malware/feed.json",
        "rss": "https://threatcluster.io/api/iocs/public/category/malware/feed.xml",
        "txt": "https://threatcluster.io/api/iocs/public/category/malware/feed.txt",
        "csv": "https://threatcluster.io/api/iocs/public/category/malware/feed.csv",
        "domains": "https://threatcluster.io/api/iocs/public/category/malware/domains.txt",
        "ips": "https://threatcluster.io/api/iocs/public/category/malware/ips.txt",
        "hashes": "https://threatcluster.io/api/iocs/public/category/malware/hashes.txt",
        "crypto": "https://threatcluster.io/api/iocs/public/category/malware/crypto.txt"
      }
    }
  ]
}
```

## GET · /iocs/export

Bulk IOC export (txt/csv/json)

3 credits per call · scope `iocs:read`

Export all IOCs across clusters, with confidence filtering.

Returns IOCs in requested format.

Starter and up, like /iocs/feed (22 Nov 2026): a free key's first refused call can start its 7-day Starter trial (and is then served). `hours` is capped by the plan's archive depth (Starter 90 days; it was only ever capped for free).

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| types | query | string | no | all | Comma-separated: ip, domain, hash or all. all also includes crypto wallet addresses (btc, eth, xmr). |
| format | query | string | no | txt | txt, csv or json. |
| confidence | query | string | no | confirmed | confirmed (high and medium), high, medium, all (same as confirmed) or false_positive. Low-confidence and unvalidated IOCs are never exported. |
| hours | query | integer | no | 720 | Window in hours. 720 is 30 days; free keys are held to 168. |
| category | query | string | no |  | Comma-separated IOC categories, such as phishing,c2. GET /iocs/categories lists them. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/export"
```

### Response fields

format=txt (the default) returns text/plain, one value per line; format=csv returns text/csv with the header type,value,confidence,reason. Both carry the `X-IOC-Pending-Count` header. The fields below are for format=json.

| Field | Type | Meaning |
| --- | --- | --- |
| iocs | array | The exported indicators |
| iocs[].type | string | Indicator type: ipv4, ipv6, domain, md5, sha1, sha256, btc, eth or xmr |
| iocs[].value | string | The indicator |
| iocs[].categories | array | IOC category slugs (see GET /iocs/categories); empty when uncategorised |
| iocs[].basis | string or null | How the reporting ties the indicator to its categories: observed, linked or listed |
| iocs[].confidence | string | high or medium (false_positive in the audit view); left out when not set |
| iocs[].reason | string | Why the indicator got its confidence; left out when empty |
| count | integer | Number of rows in iocs |
| confidence_filter | string | The confidence value the request used |
| hours | integer | Window in hours after the plan's archive depth was applied |
| pending_count | integer | Indicators in the window still waiting for validation, not exported |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "iocs": [
    {
      "type": "domain",
      "value": "adsanalypro.com",
      "categories": [
        "c2",
        "malware"
      ],
      "basis": null,
      "confidence": "high",
      "reason": "Registered backdoor server name in the operator's six-domain malware infrastructure"
    },
    {
      "type": "domain",
      "value": "bendesin.com",
      "categories": [],
      "basis": null,
      "confidence": "medium",
      "reason": "Described as a shared C2 domain of the Turkish-speaking operator in the Slatewell write-up"
    }
  ],
  "count": 8,
  "confidence_filter": "confirmed",
  "hours": 24,
  "pending_count": 1
}
```

## GET · /iocs/feed

Live IOC feed for SIEM polling

3 credits per call · scope `iocs:read`

Live IOC feed for automated polling by SIEMs, firewalls, and TIPs.

Returns data inline (no download) with caching headers for efficient polling.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| types | query | string | no | all | Comma-separated: ip, domain, hash or all. all also includes crypto wallet addresses (btc, eth, xmr). |
| format | query | string | no | txt | txt, csv, json or stix. |
| confidence | query | string | no | confirmed | confirmed (high and medium), high, medium, all (same as confirmed) or false_positive. Low-confidence and unvalidated IOCs are never exported. |
| hours | query | integer | no | 720 | Window in hours. 720 is 30 days; free keys are held to 168. |
| since | query | string | no |  | ISO-8601 timestamp. The window starts here instead, for SIEM pollers. JSON rows carry first_seen and last_seen. |
| enrich | query | boolean | no | false | JSON only: attach the clusters and sources each IOC was seen in, up to 5 of each. |
| threat_score | query | boolean | no | false | Needs enrich: include each cluster's threat-score breakdown. |
| related_entities | query | boolean | no | false | Needs enrich: attach the actors, malware and other entities seen with each IOC. |
| category | query | string | no |  | Comma-separated IOC categories, such as phishing,c2. GET /iocs/categories lists them. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/feed"
```

### Response fields

format=txt (the default) returns text/plain, one value per line; format=csv returns text/csv (type,value,confidence,reason); format=stix returns a STIX 2.1 bundle. Headers: `X-IOC-Count`, `X-IOC-Pending-Count`, `X-Feed-Cache`. A free key gets a sample: the 10 newest high-confidence indicators from the last 7 days, with no enrichment, and `X-TC-Notice` says so (txt adds a leading # comment line). The fields below are for format=json; the `iocs[].clusters`, `iocs[].sources` and `iocs[].related_entities` fields appear only with enrich=true on a paid key.

| Field | Type | Meaning |
| --- | --- | --- |
| iocs | array | The indicators in the window |
| iocs[].type | string | Indicator type: ipv4, ipv6, domain, md5, sha1, sha256, btc, eth or xmr |
| iocs[].value | string | The indicator |
| iocs[].confidence | string | Best confidence seen for the indicator: high or medium (unknown if not set) |
| iocs[].reason | string | Why the indicator got its confidence; empty string if none |
| iocs[].categories | array | IOC category slugs; empty when uncategorised |
| iocs[].basis | string or null | How the reporting ties the indicator to its categories: observed, linked or listed |
| iocs[].first_seen | string | ISO-8601, earliest article in the window that carried it |
| iocs[].last_seen | string | ISO-8601, latest article in the window that carried it |
| iocs[].clusters | array | enrich=true: up to 5 clusters the indicator appeared in (cluster_id, title, url, threat_score; threat_assessment with threat_score=true) |
| iocs[].sources | array | enrich=true: up to 5 source articles (source, title, url, pub_date) |
| iocs[].related_entities | array | enrich=true and related_entities=true: up to 10 co-occurring entities (type, value, ...) |
| count | integer | Number of rows in iocs |
| confidence_filter | string | The confidence value the request used |
| hours | integer | Window in hours actually applied (90 days at most) |
| enriched | boolean | Present and true when enrich=true was applied |
| notice | object | Present when the request asked for more than 90 days: says the window was cut |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "iocs": [
    {
      "type": "domain",
      "value": "adsanalypro.com",
      "confidence": "high",
      "reason": "Registered backdoor server name in the operator's six-domain malware infrastructure",
      "categories": [
        "c2",
        "malware"
      ],
      "basis": null,
      "first_seen": "2026-12-05T19:36:59.375188+00:00",
      "last_seen": "2026-12-05T19:36:59.375188+00:00"
    },
    {
      "type": "domain",
      "value": "bendesin.com",
      "confidence": "medium",
      "reason": "Described as a shared C2 domain of the Turkish-speaking operator in the Slatewell write-up",
      "categories": [],
      "basis": null,
      "first_seen": "2026-12-06T01:08:50.326474+00:00",
      "last_seen": "2026-12-06T01:08:50.326474+00:00"
    }
  ],
  "count": 6,
  "confidence_filter": "confirmed",
  "hours": 24
}
```

## GET · /iocs/lookup

Reverse-lookup one indicator: the clusters that mention it

1 credit per call · scope `iocs:read`

Given an IOC value (IP, domain, hash or crypto wallet), return the clusters that mention it, newest first. The reputation command behind the SOAR packs (3 Nov 2026). Costs the default credit.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| value | query | string | yes |  | The IOC to look up, at least 3 characters. Case-insensitive. |
| entity_type | query | string | no |  | Narrow to one type: ipv4, ipv6, domain, md5, sha1, sha256, btc, eth or xmr. |
| limit | query | integer | no | 25 | Clusters to return, up to 100. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/lookup?value=value"
```

### Response fields

Rows and window follow the plan (Free 10 clusters over 7 days, Starter 50 over 90 days, Growth and up up to 100 over the full history). False-positive matches are never returned.

| Field | Type | Meaning |
| --- | --- | --- |
| value | string | The value that was looked up |
| entity_type | string or null | The entity_type filter, or null if none was sent |
| count | integer | Number of rows in clusters |
| categories | array | IOC category slugs for the matched indicator(s) |
| clusters | array | Clusters that mention the value, newest first |
| clusters[].cluster_id | string | Cluster UUID |
| clusters[].short_id | string | Last 8 hex characters of the UUID |
| clusters[].title | string | Cluster title |
| clusters[].threat_score | number | Cluster threat score |
| clusters[].article_count | integer | Articles in the cluster |
| clusters[].created_at | string or null | ISO-8601, when the cluster was created |
| clusters[].matched_entity_type | string | Type of the indicator that matched |
| clusters[].matched_entity_value | string | The indicator as stored |
| clusters[].confidence | string or null | Confidence of that extraction |
| lookback_days | integer | Archive depth applied; left out on plans with the full history |
| older_matches | boolean | Whether clusters older than the window also mention the value; left out with lookback_days |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "value": "aibigdatausa.com",
  "entity_type": null,
  "count": 1,
  "categories": [
    "botnet",
    "c2"
  ],
  "clusters": [
    {
      "cluster_id": "4a0ddf13-152b-4c5e-82f7-0b604cb63a79",
      "short_id": "4cb63a79",
      "title": "GreedyRat botnet hijacks Android TV boxes to resell their bandwidth",
      "threat_score": 62.784965,
      "article_count": 7,
      "created_at": "2026-11-30T18:24:00.752833+00:00",
      "matched_entity_type": "domain",
      "matched_entity_value": "aibigdatausa.com",
      "confidence": "high"
    }
  ]
}
```

## Errors

Errors are JSON with an error code and a message. A call refused for its key, scope or rate is not charged.

| Status | When |
| --- | --- |
| 400 | A parameter has the wrong form, for example invalid_since for a timestamp that is not ISO-8601. |
| 401 | The key is missing, wrong or revoked. |
| 403 insufficient_scope | The key lacks the scope this endpoint needs. The body names required_scope and the scopes the key has. |
| 403 lookback_exceeded | A free key asked for a record older than its 7-day window. |
| 404 | Nothing with that id. The credits are refunded and X-Request-Cost is 0. |
| 422 | The request body or a typed parameter failed validation; the body lists each field. |
| 429 | Too many calls a minute, or daily_budget_exceeded. Wait for the Retry-After seconds; the daily allowance refills at 00:00 UTC. |

## Limits by plan

| Plan | Credits a day | Calls a minute | History | Rows a list |
| --- | --- | --- | --- | --- |
| Free | 100 | 30 | Last 7 days | 10 |
| Starter | 1,000 | 120 | 90 days | 50 |
| Growth | 5,000 | 240 | Full archive | 100 |
| Business | 10,000, plus 10,000 per managed customer, pooled | 600 | Full archive | No cap |

Headers and credits are covered in [conventions](https://threatcluster.io/about/api-reference#conventions).

## Things to know

A free key gets a sample of the 10 newest high-confidence indicators from the last 7 days, not the full feed.

### What the data can miss

Only indicators named in reporting and validated are exported, so the feed is short by design. An indicator missing here is not proof that it is safe.

## Standards and sources

- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html)
- [TAXII 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html)
- [RFC 4180, CSV](https://www.rfc-editor.org/rfc/rfc4180)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

Which IOC types are there?
IP addresses (IPv4 and IPv6), domains, file hashes (MD5, SHA-1, SHA-256) and crypto wallet addresses (BTC, ETH, XMR); per-cluster exports also include URLs. Email addresses are not collected.

Which confidence levels are exported?
confirmed (high and medium) by default, or high or medium alone. Low-confidence and unvalidated indicators stay on the website and are never exported.

How much does a feed or export cost?
GET /iocs/feed and GET /iocs/export cost 3 credits a call, GET /iocs/lookup 1 and GET /iocs/categories nothing.

How do I keep a blocklist current?
Call GET /iocs/feed with since set to your last run, or a fixed hours window, and replace or merge your list. The txt format is one indicator per line for firewalls and DNS filters.

## Related

[IOC blocklist export script · the feed as a firewall or DNS blocklist · →](https://threatcluster.io/build/ioc-blocklist-export) · [Free malicious domain blocklist for DNS · →](https://threatcluster.io/guides/free-malicious-domain-blocklist-dns) · [Check an IP, domain or hash · →](https://threatcluster.io/guides/check-ip-domain-hash-malicious) · [TAXII integration · the same indicators over TAXII 2.1 · →](https://threatcluster.io/integrations/taxii)

---
Canonical: https://threatcluster.io/about/api-reference/iocs  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
