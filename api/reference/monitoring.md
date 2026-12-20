# Monitoring endpoints

> Watch your company name and domains for leak-site postings that name them. Starter and up. 3 endpoints with parameters, response fields and credit costs.

Your company name and domains, and the leak-site postings that name them. Starter and up.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /monitoring/company | 1 | darkweb:read |
| PUT | /monitoring/company | 1 | feeds:write |
| GET | /monitoring/company/threats | 3 | darkweb:read |

## GET · /monitoring/company

Your monitored company name and domains

1 credit per call · scope `darkweb:read`

The company name and domains this account watches on ransomware leak sites.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/monitoring/company"
```

### Response fields

Starter and up. An organization's settings take precedence over the account's own.

| Field | Type | Meaning |
| --- | --- | --- |
| source | string | organization or account: where the settings come from |
| org_id | integer or null | Organization id; null for account settings |
| company_name | string or null | Company name being watched |
| domains | array | Domains being watched (lower-case strings) |
| max_domains | integer | Most domains allowed (1 for an account) |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "source": "account",
  "org_id": null,
  "company_name": "Acme Holdings",
  "domains": [
    "example.com"
  ],
  "max_domains": 1
}
```

## PUT · /monitoring/company

Set the company name and domains to watch on leak sites

1 credit per call · scope `feeds:write`

Set the company name and domains to watch on ransomware leak sites. Replaces the current list.

### Request body · CompanyMonitoringUpdate

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| company_name | string or null | no | Your organization's name as it would appear in a leak-site listing. |
| domains | array or null | no | Domains to watch on ransomware leak sites. Organization accounts may list several (up to their cap); personal accounts one. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X PUT \
  -H "Content-Type: application/json" -d '{"company_name":"Acme Corp","domains":["acme.com","acme-supplier.io"]}' \
  "https://threatcluster.io/api/public/v1/monitoring/company"
```

### Response fields

Starter and up. A personal account can watch one domain; sending more returns 400 `limit_exceeded`.

| Field | Type | Meaning |
| --- | --- | --- |
| source | string | organization or account: where the settings are stored |
| org_id | integer or null | Organization id; null for account settings |
| company_name | string or null | Company name now watched |
| domains | array | Domains now watched |
| max_domains | integer | Most domains allowed |
| updated | boolean | Always true |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "source": "account",
  "org_id": null,
  "company_name": "Acme Holdings",
  "domains": [
    "example.com"
  ],
  "max_domains": 1,
  "updated": true
}
```

## GET · /monitoring/company/threats

Leak-site victim postings naming your company or domains

3 credits per call · scope `darkweb:read`

Leak-site victim postings that name your monitored company or one of its domains, newest first.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/monitoring/company/threats"
```

### Response fields

Starter and up. Each row is a ransomware group's leak-site claim that matches your company name or domains, not a confirmed breach; matching is loose (substring). With no name or domains set, returns an empty `victims` list, `count` 0 and a `message`. Up to 50 rows, newest first.

| Field | Type | Meaning |
| --- | --- | --- |
| source | string | organization or account: where the settings come from |
| org_id | integer or null | Organization id; null for account settings |
| company_name | string or null | Company name being watched |
| domains | array | Domains being watched |
| max_domains | integer | Most domains allowed |
| victims | array | Matching leak-site listings |
| victims[].id | integer | Listing id |
| victims[].name | string | Name the group posted |
| victims[].group | string | Ransomware group |
| victims[].discovered | string or null | ISO-8601, when the listing was discovered |
| victims[].country | string or null | Country on the listing |
| victims[].sector | string or null | Sector on the listing |
| victims[].website | string or null | Website on the listing |
| victims[].screenshot_url | string or null | Our screenshot of the post, if we host one |
| count | integer | Number of rows in victims |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "source": "account",
  "org_id": null,
  "company_name": "Acme Holdings",
  "domains": [
    "example.com"
  ],
  "max_domains": 1,
  "victims": [
    {
      "id": "0000000000000001",
      "name": "Acme Holdings",
      "group": "qilin",
      "discovered": "2026-11-28T14:02:11+00:00",
      "country": "US",
      "sector": "Manufacturing",
      "website": "example.com",
      "screenshot_url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-victim-shots/0000000000000001.png"
    }
  ],
  "count": 1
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

Which plan do I need?
Starter and up. Starter watches 1 domain. Growth and Business watch more.

Does a match mean we were breached?
No. A leak-site posting is a claim made by a ransomware group, not a confirmed breach. Treat it as a lead to check.

What does GET /monitoring/company/threats cost?
3 credits a call. Reading and saving the profile cost 1.

## Related

[Ransomware monitoring guide · →](https://threatcluster.io/guides/ransomware-monitoring) · [Brand and domain monitor script · →](https://threatcluster.io/build/brand-domain-monitor)

---
Canonical: https://threatcluster.io/about/api-reference/monitoring  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
