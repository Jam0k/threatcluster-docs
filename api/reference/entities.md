# Entities endpoints

> Profiles of threat actors, malware, tools, products, CVEs and countries, with the incidents they appear in. 6 endpoints with parameters and credit costs.

Threat actors, malware, tools, companies, products, CVEs, countries and industries, with the incidents they appear in.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 4 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /entities/search | 1 | entities:read |
| GET | /entities/trending | 1 | entities:read |
| GET | /entities/{category}/{entity_value} | 1 | entities:read |
| GET | /entities/{category}/{entity_value}/summary | 1 | entities:read |
| GET | /entities/{entity_type}/{entity_value}/cooccurring-cves | 1 | entities:read |
| GET | /entities/{entity_type}/{entity_value}/related | 1 | entities:read |

## GET · /entities/search

Search entities

1 credit per call · scope `entities:read`

Search entities.

Returns matching entities with frequency data + pagination metadata (total, limit, offset) so consumers can page beyond the first 100.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| q | query | string | no |  | Search text. |
| entity_type | query | string | no |  | Only this type, such as malware, apt_group, ransomware_group, tool, cve or company. |
| limit | query | integer | no | 20 | Results per page, up to 100. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| with_cve_count | query | boolean | no | false | Add cve_count per entity: the distinct CVEs seen with it. Off by default because it is slower; leave it off for type-ahead. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/search"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| entities | array | Matching entities. Falls back to other types, then to ransomware leak-site groups, when the literal search finds nothing (see note). |
| entities[].entity_type | string | Entity type, such as malware, apt_group or ransomware_group. |
| entities[].entity_value | string | Entity name as stored. |
| entities[].article_count | integer or null | Articles that mention it. |
| entities[].cluster_count | integer or null | Clusters that mention it. |
| entities[].cve_count | integer or null | Distinct CVEs seen with it. Only with with_cve_count=true. |
| entities[].source | string or null | leak_site when the hit is a ransomware group known only from its leak site. |
| entities[].victim_count | integer or null | Leak-site listings for that group (leak_site hits). |
| entities[].first_seen | string or null | First time we saw it. |
| entities[].last_seen | string or null | Most recent time we saw it. |
| count | integer | Rows in this response. |
| total | integer or null | Matches before paging. |
| limit | integer or null | Page size applied, after plan limits. |
| offset | integer or null | Rows skipped. |
| query | string or null | The search text as used, after normalisation. |
| entity_type | string or null | Echo of the entity_type filter; null when none was given. |
| entity_type_relaxed | boolean or null | True when nothing matched the requested type and the hits are of other types. |
| note | string or null | Says when a fallback produced the results, e.g. matches of every type or leak-site groups. |

## GET · /entities/trending

Trending entities by type

1 credit per call · scope `entities:read`

Get trending entities across all types.

Returns trending entities grouped by type with change indicators.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| time_filter | query | string | no | 7d | 7d or 30d. |
| limit | query | integer | no | 10 | Entities per type, up to 50. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/trending"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| trending | object | Keyed by entity type (apt_group, malware, ...) |
| time_filter | string or null | Window applied, after plan limits. |
| limit_per_type | integer or null | Entities returned per type, after plan limits. |

## GET · /entities/{category}/{entity_value}

Entity detail

1 credit per call · scope `entities:read`

Get entity details with related clusters.

Returns entity info, related clusters, and articles.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| category | path | string | yes |  | Entity type in the URL form, such as cve, malware or apt-group. |
| entity_value | path | string | yes |  | Entity name, URL-encoded. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/{category}/{entity_value}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| entity | object | Identity and mention counts for the entity. |
| entity.entity_type | string | Entity type. |
| entity.entity_value | string | Entity name as stored. |
| entity.frequency | integer or null | How many times it has been mentioned. |
| entity.first_seen | string or null | First mention. |
| entity.last_seen | string or null | Latest mention. |
| entity.confidence | string or null | Extraction confidence (high, medium or low) on the latest mention that recorded one. |
| entity.reason | string or null | Extraction note on the latest mention that recorded one. |
| overview | string or null | What the entity is: a standing description, not recent news. |
| recent_events | string or null | Summary of recent activity, refreshed about daily. |
| clusters | array or null | Recent clusters that mention it. |
| articles | array or null | Recent articles that mention it. |
| co_entities | object or null | Other entities seen in the same reporting, keyed by type. |
| co_entities_with_counts | object or null | The same, with how often each appears alongside. |
| aliases | array or null | Other names it is known by. |
| leak_site | object or null | Ransomware groups only: what our leak-site collection holds (victim count, first and last listing, active, newest listings). |

## GET · /entities/{category}/{entity_value}/summary

AI overview of an entity (stored)

1 credit per call · scope `entities:read`

The stored AI overview of one entity: who or what it is and what it has been doing recently. Returns 404 when no overview has been written yet.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| category | path | string | yes |  | Entity type in the URL form, such as malware or apt-group. IOC types have no summary. |
| entity_value | path | string | yes |  | Entity name, URL-encoded. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/{category}/{entity_value}/summary"
```

### Response fields

Read-only: returns a stored summary. 404 with error `not_generated` when none exists yet; 400 for IOC entity types.

| Field | Type | Meaning |
| --- | --- | --- |
| entity_type | string | Entity type as stored, resolved from the URL category |
| entity_value | string | Entity name, URL-decoded |
| summary | object | The stored summary |
| summary.overview | string or null | What the entity is |
| summary.recent_events | string or null | Recent activity, one point per line. Paid keys only |
| tier | string | "free" on a free key; left out otherwise |

## GET · /entities/{entity_type}/{entity_value}/cooccurring-cves

Co-occurring CVEs for an entity

1 credit per call · scope `entities:read`

CVEs that co-occur with this entity in articles (mentioned alongside it), newest-first and paginated. This is the full set the search endpoint's `cve_count` reports: use it to page through every co-occurring CVE, not the capped co_entities bucket in the entity-detail response.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| entity_type | path | string | yes |  | Entity type in the URL form, such as malware or apt-group. |
| entity_value | path | string | yes |  | Entity name, URL-encoded. |
| page | query | integer | no | 1 | Page number, from 1. |
| limit | query | integer | no | 20 | Results per page, up to 100. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/{entity_type}/{entity_value}/cooccurring-cves"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| entity_type | string | Entity type, in stored form (e.g. apt_group). |
| entity_value | string | Entity name as requested. |
| cves | array | CVEs named alongside the entity in articles whose CPE vendors or products also name the entity, newest published first. |
| cves[].cve_id | string | CVE identifier, e.g. CVE-2026-136716 |
| cves[].description | string or null | NVD description |
| cves[].cvss_v3_score | number or null | CVSS v3 base score, 0.0 to 10.0 |
| cves[].cvss_v3_severity | string or null | CRITICAL, HIGH, MEDIUM, LOW or NONE |
| cves[].affected_vendors | array or null | Vendors named in the CPE data, lower case |
| cves[].affected_products | array or null | Products named in the CPE data, lower case |
| cves[].cpe_configurations | array or null | Structured CPE data with version ranges: [{vendor, product, vulnerable, version, version_start, version_end, ...}]. Null on rows not yet backfilled; not returned by the co-occurring CVEs list. |
| cves[].in_kev | boolean or null | True when the CVE is in CISA's Known Exploited Vulnerabilities catalog |
| cves[].has_exploit | boolean or null | True when exploitation or a public exploit has been reported |
| cves[].epss_score | number or null | EPSS probability of exploitation in the next 30 days, 0 to 1 (0.0546 = 5.46%) |
| cves[].epss_percentile | number or null | EPSS percentile, 0 to 1 (0.9353 = higher than 93.5% of CVEs) |
| cves[].published_date | string or null | NVD publication time, ISO 8601 |
| cves[].last_modified | string or null | NVD last-modified time, ISO 8601 |
| cves[].kev_added_date | string or null | Date CISA added it to KEV, YYYY-MM-DD |
| cves[].kev_due_date | string or null | CISA remediation due date for US federal agencies, YYYY-MM-DD |
| cves[].ransomware_use | string or null | CISA's 'Known' or 'Unknown' use in ransomware campaigns |
| cves[].exploit_count | integer or null | Number of public exploits or exploitation reports found |
| cves[].co_count | integer or null | Articles that mention both this CVE and the entity. |
| total | integer | Matching CVEs before paging. |
| page | integer | Page number returned, from 1. |
| limit | integer | Page size applied, after plan limits. |
| pages | integer | Total pages at this limit (at least 1). |

## GET · /entities/{entity_type}/{entity_value}/related

Related entities

1 credit per call · scope `entities:read`

Get entities that co-occur in the same clusters as the target entity.

Returns related entities with shared cluster counts, plus pairwise sub-relationships.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| entity_type | path | string | yes |  | Entity type in the URL form, such as malware, apt-group, tool or campaign. |
| entity_value | path | string | yes |  | Entity name, URL-encoded. |
| limit | query | integer | no | 25 | Related entities to return, up to 50. |
| sub | query | boolean | no | true | Also return the relationships between the related entities. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/{entity_type}/{entity_value}/related"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| entity_type | string | The requested entity's type, in stored form (e.g. apt_group). |
| entity_value | string | The requested entity's name, as given. |
| related | array | Entities that appear in the same clusters, with shared counts. |
| related[].entity_type | string | Entity type, such as malware or apt_group. |
| related[].entity_value | string | Entity name as stored. |
| related[].shared_clusters | integer or null | Clusters both entities appear in. |
| related[].co_occurrences | integer or null | Times both were named together. |
| sub_relationships | any or null | Pairs among the related entities that share 2 or more clusters: [{source, target, shared_clusters}]. Empty for free keys and when sub=false. |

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

### What the data can miss

Entities are extracted from reporting, so a name nobody wrote about is not here, and two spellings of one actor can exist until they are merged.

## Standards and sources

- [MITRE ATT&CK](https://attack.mitre.org/)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What counts as an entity?
A named thing extracted from reporting: threat actors (apt_group), ransomware groups, malware, tools, campaigns, CVEs, companies, products, countries and industries. IOCs have their own endpoints.

How do I write the type in a URL?
Path segments use the URL form with hyphens (apt-group, ransomware-group); the search filter takes the stored form (apt_group). URL-encode the entity name.

Why does an entity summary return 404?
Summaries are generated when the entity page is first viewed. Until then the endpoint returns 404 not_generated and refunds the credit.

What does a free key get?
Free keys cover the last 7 days, with at most 10 rows a list and trimmed records; an older record returns 403 lookback_exceeded. Starter has 90 days of history, Growth and Business the full archive.

## Related

[Agent tool script · entity lookups as a tool an AI agent can call · →](https://threatcluster.io/build/agent-tool) · [Give your AI agent threat intelligence · →](https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence) · [How the analysis works · what is generated, from what, and the checks a page passes · →](https://threatcluster.io/about/how-analysis-works)

---
Canonical: https://threatcluster.io/about/api-reference/entities  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
