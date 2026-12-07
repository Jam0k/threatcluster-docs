# Account endpoints

> Check the plan, credits left and scopes for the calling API key. Free to call. 2 endpoints with parameters, response fields and credit costs.

Credits left, tier and scopes for the calling key. Free to call.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /me | Free | any key |
| GET | /me/for-you | 1 | feeds:read |

## GET · /me

Your plan, credits left and key

Free to call · any key

Returns what this key can do and how much budget is left.

Costs nothing (weight 0), so an agent or a cron job can check before a batch instead of parsing headers off every response. Reads the same per-key bucket that every request is charged against, so `used_today` matches the `X-RateLimit-Remaining` header on your last call. Works with an API key or a bearer minted from one.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/me"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| tier | string | Plan this key is on, e.g. free, starter, growth or business. |
| rate_limit | string | Per-minute burst limit for this key, e.g. 120/minute |
| credits | object | Daily credit budget and what is left of it. |
| credits.daily_limit | integer or null | Credits per UTC day on this plan: Free 100, Starter 1,000, Growth 5,000. Omitted on Business, whose budget is pooled across the organisation (10,000 a day plus 10,000 per managed customer, enforced); read that from X-RateLimit-Limit on any charged response. |
| credits.used_today | integer or null | Credits charged to this key's bucket since 00:00 UTC; null = counter unavailable |
| credits.remaining_today | integer or null | daily_limit minus used_today, never below 0; null when either is null. |
| credits.resets_at | string or null | ISO-8601 UTC, when the daily allowance refills |
| credits.pack_balance | integer | Prepaid credits, spent only after the daily allowance; never expire |
| key | object | The key or bearer that made this call. |
| key.source | string | api_key (X-API-Key) or bearer (tc login / agent token) |
| key.key_class | string or null | live, test, agent, org |
| key.key_id | string or null | Identifier of the key used (for a bearer, the key it was minted from), never the secret. Null when none is recorded. |
| key.scopes | array | Scopes granted to this key or bearer, sorted, e.g. threats:read. |
| request_costs | object | Credits per request by endpoint family; everything else costs default |
| docs | string | Link to the API documentation. |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "tier": "starter",
  "rate_limit": "60/minute",
  "credits": {
    "daily_limit": 1000,
    "used_today": 12,
    "remaining_today": 988,
    "resets_at": "2026-12-07T00:00:00Z",
    "pack_balance": 0
  },
  "key": {
    "source": "api_key",
    "key_class": "live",
    "key_id": "key_0000000000000001",
    "scopes": [
      "alerts:read",
      "alerts:write",
      "darkweb:read",
      "feeds:read",
      "feeds:write",
      "threats:read",
      "vulns:read",
      "watches:write"
    ]
  },
  "request_costs": {
    "default": 1,
    "me": 0,
    "search": 5,
    "darkweb_keyword_hits": 3,
    "darkweb_trends": 3,
    "iocs_feed_export": 3
  },
  "docs": "https://threatcluster.io/api"
}
```

## GET · /me/for-you

What you watch, as this week's numbers

1 credit per call · scope `feeds:read`

Each name you watch (My Feeds) or have on your asset list, with stories this week and the week before, 14 daily counts, the week's top stories and what it most appears with; plus each alert rule's matches this week and last. Names with no stories in 14 days are listed in `quiet`. A key bound to a managed customer answers for that customer; a Business key can pass `mssp_customer_id`. The same data as "For you" on /explore.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business plans: answer for this managed customer instead of your own account. Ignored for a key already bound to a customer. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/me/for-you"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| days | array | The 14 dates (YYYY-MM-DD) that each watch's daily counts cover |
| watches | array | Names with stories in the last 14 days, busiest first, up to 40 |
| watches[].value | string | The name you watch or have on your asset list |
| watches[].type | string or null | Its entity type, when known |
| watches[].source | string | watch (My Feeds) or asset (your asset list) |
| watches[].this_week | integer | Stories naming it in the last 7 days |
| watches[].last_week | integer | Stories naming it in the 7 days before |
| watches[].newest | object or null | The newest story naming it |
| watches[].daily | array | Stories per day for the 14 days in days, oldest first; the last is today so far |
| watches[].stories | array | This week's top stories naming it, highest score first, up to 5 |
| watches[].seen_with | array | The entities it shared most stories with this week, up to 4 |
| quiet | array | Names with no stories in the last 14 days |
| rules | array | Your active alert rules and their matches |
| rules[].uuid | string | Rule id |
| rules[].name | string | Rule name |
| rules[].source | string | What it watches: stories, cves or darkweb |
| rules[].this_week | integer | Matches in the last 7 days |
| rules[].last_week | integer | Matches in the 7 days before |
| watch_count | integer | How many names you watch and have on your asset list |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "days": [
    "2026-11-23",
    "2026-11-24",
    "2026-11-25",
    "2026-11-26",
    "2026-11-27",
    "2026-11-28",
    "2026-11-29",
    "2026-11-30",
    "2026-12-01",
    "2026-12-02",
    "2026-12-03",
    "2026-12-04",
    "2026-12-05",
    "2026-12-06"
  ],
  "watches": [
    {
      "value": "Example Vendor",
      "type": "company",
      "source": "watch",
      "this_week": 3,
      "last_week": 1,
      "newest": {
        "id": "00000000-0000-4000-8000-000000000001",
        "title": "Example Vendor patches actively exploited VPN flaw",
        "slug": "example-vendor-patches-actively-exploited-vpn-flaw-00000001",
        "at": "2026-12-03T09:00:00+00:00"
      },
      "daily": [
        0,
        0,
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        1,
        2,
        0,
        0,
        0
      ],
      "stories": [
        {
          "id": "00000000-0000-4000-8000-000000000001",
          "title": "Example Vendor patches actively exploited VPN flaw",
          "slug": "example-vendor-patches-actively-exploited-vpn-flaw-00000001",
          "at": "2026-12-03T09:00:00+00:00",
          "score": 81.5
        }
      ],
      "seen_with": [
        {
          "value": "CVE-2024-3400",
          "type": "cve",
          "stories": 2
        }
      ]
    }
  ],
  "quiet": [
    "Example Supplier"
  ],
  "rules": [
    {
      "uuid": "00000000-0000-4000-8000-000000000101",
      "name": "Example Vendor: KEV or Qilin",
      "source": "stories",
      "this_week": 2,
      "last_week": 0
    }
  ],
  "watch_count": 2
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

Does GET /me cost a credit?
No. Call it before a batch job to see credits used today, the daily limit, when it resets (00:00 UTC) and any prepaid pack balance.

What happens when I run out?
Calls return 429 daily_budget_exceeded with Retry-After until the allowance refills at 00:00 UTC. Prepaid credit packs are spent after the daily allowance and never expire.

Which scopes does my key have?
GET /me lists them. Your personal tc_live_ key always holds the scopes your current plan allows; agent keys hold the scopes chosen when they were made.

## Related

[Get started · →](https://threatcluster.io/get-started) · [Pricing · →](https://threatcluster.io/pricing)

---
Canonical: https://threatcluster.io/about/api-reference/account  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
