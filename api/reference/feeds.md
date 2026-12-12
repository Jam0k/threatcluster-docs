# Feeds endpoints

> Create, list, update and delete saved feeds built from entities or keywords. Starter and up. 11 endpoints with parameters and credit costs.

Saved feeds built from typed entities or keywords (Starter and up), and the watched keywords behind feed_type=my_feed (every plan).

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 12 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /feed | 1 | threats:read |
| POST | /feeds | 1 | feeds:write |
| GET | /feeds | 1 | feeds:read |
| POST | /keywords | 1 | feeds:write or watches:write |
| GET | /keywords | 1 | feeds:read or watches:write |
| PATCH | /feeds/{feed_id} | 1 | feeds:write |
| DELETE | /feeds/{feed_id} | 1 | feeds:write |
| DELETE | /keywords/{keyword} | 1 | feeds:write or watches:write |
| POST | /feeds/{feed_id}/entities | 1 | feeds:write |
| GET | /feeds/{feed_id}/entities | 1 | feeds:read |
| DELETE | /feeds/{feed_id}/entities/{keyword} | 1 | feeds:write |

## GET · /feed

Threats matching your feed filters

1 credit per call · scope `threats:read`

Query the threat feed with full filtering.

Use feed_type=my_feed to query your personal keyword feed. Use feed_type=custom with feed_id to query a specific custom feed.

Since 3 Dec 2026 "hot" means one thing everywhere: 2 or more articles added in the last 6 hours (the site search's Hot filter used to mean created in the last 24 hours with a score over 50).

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, up to 100. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. |
| sort_by | query | string | no | trending | trending, latest, popular or threat_score. |
| content_type | query | string | no | all | all, threats or articles. |
| feed_type | query | string | no | trending | trending, popular, latest, my_feed (your personal keywords) or custom (one saved feed, with feed_id). |
| feed_id | query | string | no |  | Saved feed UUID. Required when feed_type=custom. |
| keyword | query | string | no |  | Only items that mention this keyword. |
| urgency | query | string | no |  | hot: only threats with 2 or more articles added in the last 6 hours, the rule behind the Hot badge on the site. |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |
| since | query | string | no |  | ISO-8601 timestamp. Only items dated after it, for pollers. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/feed"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| items | array | Feed items in the same shape as GET /threats. Rows not yet grouped into a cluster are left out; free keys get the trimmed record. |
| items[].cluster_id | string | Cluster UUID. The last 8 characters are the short id the detail endpoints also accept. |
| items[].title | string or null | Headline of the cluster's primary article. |
| items[].ai_title | string or null | Headline written for the cluster as a whole from all its articles. |
| items[].ai_summary | string or null | Summary of the story across its sources, with key points. |
| items[].image_url | string or null | Lead image from the primary article, when it has one. |
| items[].timeline | string or array or null | Dated events in the story, each {date, event, detail, source, source_url}, written from the cluster's articles. |
| items[].article_count | integer or null | Articles in the cluster. |
| items[].threat_score | number or null | 0 to 100. Weighted blend of four 0-100 assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical 10%, actionability 15%. Until the cluster is summarized it holds a provisional keyword-based score. |
| items[].recency_score | number or null | Legacy field, no longer computed (0 on clusters scored since it was retired). Use date_range_latest for recency. |
| items[].coverage_score | number or null | 0 to 100. How widely the story is covered: article count on a log scale (60%) and source diversity (40%). |
| items[].severity_score | number or null | 0 to 100. How severe the threat is, assessed from the reporting. Carries 60% of threat_score. |
| items[].sentiment_score | number or null | 0 to 100. How alarmed the reporting is. Carries 15% of threat_score. |
| items[].geopolitical_score | number or null | 0 to 100. Geopolitical relevance (state actors, conflicts, sanctions). Carries 10% of threat_score. |
| items[].actionability_score | number or null | 0 to 100. How much a defender can act on it now (patches, IOCs, detections). Carries 15% of threat_score. |
| items[].severity_reason | string or null | One-line reason for the severity assessment. |
| items[].early_signal | boolean or null | True when the story is an early warning: our model expects the security press to cover it soon. Set about an hour after the story reaches ThreatCluster. |
| items[].breaking_at | string or null | When the cluster met the breaking bar (5 independent sources within 3 hours of the first report, or 10 within 6). Null if it never did. |
| items[].breaking_reason | string or null | Why the cluster was marked breaking, in words. |
| items[].keywords | array or null | Keywords extracted from the cluster's articles. |
| items[].sources | array or null | Names of the publishers in the cluster. |
| items[].severity_indicators | array or null | Severity keywords found in the headline and keywords. |
| items[].date_range_earliest | string or null | Publish time of the earliest article. |
| items[].date_range_latest | string or null | Publish time of the newest article. |
| items[].created_at | string or null | When the cluster was first formed. |
| items[].updated_at | string or null | When the cluster last changed (new article, new summary or new score). |
| items[].recent_article_count_12h | integer or null | Articles added in the last 12 hours. |
| items[].recent_article_count_6h | integer or null | Articles added in the last 6 hours. |
| items[].insights_count | integer or null | Analyst insights posted on the cluster. Paid keys only. |
| items[].articles | array or null | Articles in the cluster, each {title, source, pub_date, url, is_primary, kind}. Sort by pub_date for the article timeline (who reported what, when). |
| items[].entities | object or null | Entities named in the cluster, keyed by type (cve, malware, apt_group, company, country, industry and so on), each a list of values. |
| count | integer or null | Items in this response. |
| total | integer or null | Matching items before paging, as counted by the feed query (before since filtering). |
| limit | integer or null | Page size applied, after plan limits. |
| offset | integer or null | Rows skipped. |
| time_filter | string or null | Window applied (1h, 24h, 7d or 30d), after plan limits. |
| sort_by | string or null | Echo of the sort_by parameter. |
| content_type | string or null | Echo of the content_type parameter. |
| feed_type | string or null | Echo of the feed_type parameter. |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "items": [
    {
      "cluster_id": "00000000-0000-4000-8000-000000000001",
      "title": "Example Vendor patches actively exploited VPN flaw",
      "ai_title": "Example Vendor patches actively exploited VPN flaw",
      "ai_summary": "Example Vendor released fixes for CVE-2024-3400 after reports of exploitation against internet-facing VPN gateways.",
      "image_url": "https://example.com/images/vpn-advisory.jpg",
      "article_count": 3,
      "threat_score": 81.5,
      "coverage_score": 52.4,
      "severity_score": 86,
      "sources": [
        "Example Source",
        "Example Wire"
      ],
      "date_range_earliest": "2026-12-03T08:40:00+00:00",
      "date_range_latest": "2026-12-04T10:00:00+00:00",
      "created_at": "2026-12-03T09:00:00+00:00",
      "updated_at": "2026-12-04T10:05:00+00:00",
      "entities": {
        "company": [
          "Example Vendor"
        ],
        "cve": [
          "CVE-2024-3400"
        ]
      },
      "slug": "example-vendor-patches-actively-exploited-vpn-flaw-00000001",
      "content_type": "cluster"
    }
  ],
  "count": 1,
  "total": 1,
  "limit": 50,
  "offset": 0,
  "time_filter": "7d",
  "sort_by": "latest",
  "content_type": "all",
  "feed_type": "my_feed"
}
```

## POST · /feeds

Create a custom feed on your account

1 credit per call · scope `feeds:write`

Create a personal custom feed seeded with keywords. Returns the feed_id you read back via GET /feeds. (For a managed customer: use /mssp/customers/{id}/feed.)

### Request body · FeedCreate

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| name | string | yes | Feed name (required). |
| keywords | array or null | no | Untyped keywords to seed the feed: matched against the entity values extracted from articles. |
| entities | array or null | no | Typed entities to seed the feed, e.g. {"keyword": "FortiOS", "entity_type": "platform"}. Use this for a stack or supply-chain feed. |
| description | string or null | no | Optional feed description. |
| mssp_customer_id | integer or null | no | Create the feed on one of your managed customers (Business plan). Omit for a personal feed. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X POST \
  -H "Content-Type: application/json" -d '{"description":"Kit I run + ransomware chatter","keywords":["Fortinet","FortiGate","ransomware"],"name":"Fortinet + ransomware"}' \
  "https://threatcluster.io/api/public/v1/feeds"
```

### Response fields

Returns 200 (not 201). 409 if a feed with that name already exists.

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | UUID of the new feed |
| name | string | Feed name as stored |
| mssp_customer_id | integer or null | Managed customer the feed belongs to; null for your own workspace |
| keywords_added | integer | Keywords and entities added (from keywords and entities) |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "name": "Example Supplier Watch",
  "mssp_customer_id": null,
  "keywords_added": 3
}
```

## GET · /feeds

List your custom feeds

1 credit per call · scope `feeds:read`

List your custom feeds in the requested slice (defaults to personal).

Pass `?mssp_customer_id=N` to scope the read to a specific managed customer.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/feeds"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| feeds | array | Your saved feeds plus those shared on your email domain, or one managed customer's feeds when mssp_customer_id is given. |
| feeds[].id | string | Feed UUID; pass it as feed_id. |
| feeds[].name | string | Feed name. |
| feeds[].description | string or null | Description the owner gave the feed; may be empty. |
| feeds[].entity_count | integer or null | Entities and keywords the feed tracks. |
| feeds[].is_shared | boolean or null | True when the owner shares the feed with colleagues on the same email domain. |
| feeds[].is_owner | boolean or null | True for your own feed; false for one a colleague shared. |
| feeds[].created_at | string or null | When the feed was created, ISO 8601. |
| count | integer | Feeds in this response. |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feeds": [
    {
      "id": "00000000-0000-4000-8000-000000000011",
      "name": "Example Supplier Watch",
      "description": "Suppliers and their products",
      "entity_count": 12,
      "is_shared": false,
      "is_owner": true,
      "created_at": "2026-11-20T09:00:00+00:00"
    },
    {
      "id": "00000000-0000-4000-8000-000000000012",
      "name": "Example Vendor Stack",
      "description": "",
      "entity_count": 8,
      "is_shared": true,
      "is_owner": true,
      "created_at": "2026-11-21T09:00:00+00:00"
    }
  ],
  "count": 2
}
```

## POST · /keywords

Track a keyword or entity on your personal feed

1 credit per call · scope `feeds:write or watches:write`

Track a keyword or entity on your personal feed. New incidents that mention it appear there.

### Request body · KeywordCreate

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| keyword | string | yes | The value to watch: a vendor, product, company, actor, malware, CVE… |
| entity_type | string or null | no | Type hint, as for feed entities (company, platform, apt_group…). Omit for a plain keyword. |
| is_custom | boolean | no | True for a free-text keyword that is not a known entity. |
| mssp_customer_id | integer or null | no | Business: the managed customer this applies to (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X POST \
  -H "Content-Type: application/json" -d '{"keyword":"value"}' \
  "https://threatcluster.io/api/public/v1/keywords"
```

### Response fields

Returns 201. If the plan's keyword limit is reached the keyword is still saved, but paused.

| Field | Type | Meaning |
| --- | --- | --- |
| keyword | string | The keyword as saved |
| entity_type | string or null | Entity type sent with it |
| is_custom | boolean | Whether it is a free-text keyword |
| paused | boolean | True when saved but paused by the plan limit |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |
| message | string | Why it was paused; only when paused is true |
| upgrade_url | string | Pricing page; only when paused is true |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "keyword": "Example Vendor",
  "entity_type": "company",
  "is_custom": false,
  "paused": false,
  "mssp_customer_id": null
}
```

## GET · /keywords

List the keywords behind your personal feed

1 credit per call · scope `feeds:read or watches:write`

The keywords and entities your personal feed tracks.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/keywords"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| keywords | array | Keywords behind your personal feed (paused ones included), active first then newest |
| keywords[].id | integer | Keyword id |
| keywords[].keyword | string | The keyword |
| keywords[].entity_type | string or null | Entity type, if it is a typed entity |
| keywords[].is_custom | boolean | Whether it is a free-text keyword |
| keywords[].is_active | boolean | False when paused because the plan limit was reached |
| keywords[].mssp_customer_id | integer or null | Managed customer it belongs to |
| keywords[].created_at | string | ISO-8601, when it was added |
| keywords[].source | string or null | Where it came from (for example asset_import) |
| keywords[].confidence | string or null | Match confidence for imported names |
| keywords[].raw_string | string or null | Original text an imported name was resolved from |
| count | integer | Number of keywords |
| active | integer | Number not paused |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "keywords": [
    {
      "id": 501,
      "keyword": "Example Vendor",
      "entity_type": "company",
      "is_custom": false,
      "is_active": true,
      "mssp_customer_id": null,
      "created_at": "2026-12-05T10:00:00+00:00",
      "source": "manual",
      "confidence": null,
      "raw_string": null
    },
    {
      "id": 502,
      "keyword": "Qilin",
      "entity_type": "ransomware_group",
      "is_custom": false,
      "is_active": true,
      "mssp_customer_id": null,
      "created_at": "2026-12-01T09:00:00+00:00",
      "source": "manual",
      "confidence": null,
      "raw_string": null
    }
  ],
  "count": 2,
  "active": 2,
  "mssp_customer_id": null
}
```

## PATCH · /feeds/{feed_id}

Rename or describe a feed

1 credit per call · scope `feeds:write`

Change a feed's name or description. Its entities and keywords are unchanged.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| feed_id | path | string | yes |  | Feed UUID, from GET /feeds. |

### Request body · FeedUpdate

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| name | string or null | no | New feed name; omit to keep it. |
| description | string or null | no | New description; omit to keep it. |
| mssp_customer_id | integer or null | no | The managed customer the feed belongs to, if not personal. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X PATCH \
  -H "Content-Type: application/json" -d '{}' \
  "https://threatcluster.io/api/public/v1/feeds/{feed_id}"
```

### Response fields

400 if neither `name` nor `description` is sent.

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | Feed UUID |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |
| updated | boolean | Always true |
| fields | array | Names of the fields that were sent, sorted |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "mssp_customer_id": null,
  "updated": true,
  "fields": [
    "description",
    "name"
  ]
}
```

## DELETE · /feeds/{feed_id}

Delete a feed

1 credit per call · scope `feeds:write`

Delete a feed and its entities and keywords. Alert rules that used it stop matching.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| feed_id | path | string | yes |  | Feed UUID, from GET /feeds. |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X DELETE \
  "https://threatcluster.io/api/public/v1/feeds/{feed_id}"
```

### Response fields

404 if the feed is not found in that workspace.

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | Feed UUID |
| deleted | boolean | Always true |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "deleted": true
}
```

## DELETE · /keywords/{keyword}

Stop tracking a keyword

1 credit per call · scope `feeds:write or watches:write`

Stop tracking a keyword or entity on your personal feed.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| keyword | path | string | yes |  | The keyword to remove, URL-encoded. |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X DELETE \
  "https://threatcluster.io/api/public/v1/keywords/{keyword}"
```

### Response fields

Matching is case-insensitive. 404 if the keyword is not tracked.

| Field | Type | Meaning |
| --- | --- | --- |
| keyword | string | The keyword removed, as it was stored |
| removed | boolean | Always true |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "keyword": "Qilin",
  "removed": true
}
```

## POST · /feeds/{feed_id}/entities

Add typed entities or keywords to a feed

1 credit per call · scope `feeds:write`

Add entities (typed, such as a threat actor or product) or plain keywords to a feed. The feed matches new incidents against them from then on.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| feed_id | path | string | yes |  | Feed UUID, from GET /feeds. |

### Request body · FeedEntitiesAdd

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| entities | array or null | no | The entities to add, each {keyword, entity_type, is_custom}. |
| keyword | string or null | no | Shorthand for a single entity. |
| entity_type | string or null | no | Type hint for the single keyword. |
| is_custom | boolean | no | True when the single keyword is free text, not a known entity. |
| mssp_customer_id | integer or null | no | Business: the managed customer this applies to (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X POST \
  -H "Content-Type: application/json" -d '{"entities":[{"entity_type":"platform","keyword":"FortiOS"},{"entity_type":"company","keyword":"Okta"}]}' \
  "https://threatcluster.io/api/public/v1/feeds/{feed_id}/entities"
```

### Response fields

403 with error `limit_exceeded` (plus `limit` and `current`) when the feed would go over the plan's per-feed limit.

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | Feed UUID |
| added | array | Entries added |
| added[].keyword | string | Keyword, lower-cased |
| added[].entity_type | string or null | Entity type sent with it |
| added[].is_custom | boolean | Whether it is a free-text keyword |
| skipped | array | Keywords not added (already on the feed, or the write failed) |
| count | integer | Entries on the feed now |
| limit | integer | Most entries this feed can hold on your plan |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "added": [
    {
      "keyword": "qilin",
      "entity_type": "ransomware_group",
      "is_custom": false
    },
    {
      "keyword": "cve-2024-3400",
      "entity_type": "cve",
      "is_custom": false
    }
  ],
  "skipped": [
    "Example Vendor"
  ],
  "count": 14,
  "limit": 100
}
```

## GET · /feeds/{feed_id}/entities

Entities tracked by a feed

1 credit per call · scope `feeds:read`

Get entities tracked in a custom feed.

Pass `?mssp_customer_id=N` to read a customer-scoped feed (default: personal).

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| feed_id | path | string | yes |  | Feed UUID, from GET /feeds. |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/feeds/{feed_id}/entities"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | Feed UUID, as requested. |
| entities | array | Entities and keywords the feed tracks. |
| entities[].keyword | string | The tracked entity name or keyword. |
| entities[].entity_type | string or null | Entity type it is tracked as, such as malware or cve; empty or null for a free-text keyword. |
| entities[].is_custom | boolean or null | True for a free-text keyword, which matches any mention of the phrase rather than only the entity. |
| count | integer | Entries in entities. |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "entities": [
    {
      "keyword": "example vendor",
      "entity_type": "company",
      "is_custom": false
    },
    {
      "keyword": "supplier portal outage",
      "entity_type": "",
      "is_custom": true
    }
  ],
  "count": 2
}
```

## DELETE · /feeds/{feed_id}/entities/{keyword}

Remove an entity or keyword from a feed

1 credit per call · scope `feeds:write`

Remove one entity or keyword from a feed.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| feed_id | path | string | yes |  | Feed UUID, from GET /feeds. |
| keyword | path | string | yes |  | The keyword or entity value to remove, URL-encoded. |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X DELETE \
  "https://threatcluster.io/api/public/v1/feeds/{feed_id}/entities/{keyword}"
```

### Response fields

404 if the feed or the entry is not found.

| Field | Type | Meaning |
| --- | --- | --- |
| feed_id | string | Feed UUID |
| keyword | string | The keyword removed, lower-cased |
| removed | boolean | Always true |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "feed_id": "00000000-0000-4000-8000-000000000011",
  "keyword": "qilin",
  "removed": true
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

## Standards and sources

- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What is the difference between a feed and keywords?
A feed is a saved set of typed entities or keywords you query with GET /feed?feed_type=custom&feed_id=. Your personal keywords (GET /keywords) drive feed_type=my_feed.

Which plan do I need?
Feeds need the feeds:read and feeds:write scopes, on Starter and up. GET /feed itself only needs threats:read.

How do I poll a feed?
Pass since (or ingested_since, where the endpoint has it) set to the newest timestamp you stored last run. You pay for one call, not for re-reading the whole window, and ingested_since also catches rows that changed after you first saw them.

## Related

[Customer feeds guide · →](https://threatcluster.io/guides/customer-feeds) · [n8n integration · →](https://threatcluster.io/integrations/n8n)

---
Canonical: https://threatcluster.io/about/api-reference/feeds  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
