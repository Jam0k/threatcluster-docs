# Compliance log endpoints

> Read the compliance log: every match your alert rules fired and what was done about it. Starter and up. 1 endpoint with parameters and credit costs.

What your alert rules fired and how each alert was handled. Starter and up.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /alerts | 1 | alerts:read |

## GET · /alerts

List what your alert rules fired

1 credit per call · scope `alerts:read`

List what your alert rules fired, newest first: one row per match, with the rule, what matched and when.

`alert_source` is `rule` for rules made in the rule builder (every rule since 24 Nov 2026, including those created through /alert-rules and /cve-alerts), with `rule_source` saying whether `entity_ref` is a story (cluster id), a CVE id or a dark-web leak-site listing; `cluster` and `cve` are rows fired by the older rule tables. `trigger_id` and `entity_ref` are the same identifiers the rule webhook sends.

Filters: mssp_customer_id (scope to one client), alert_source (cluster|cve|rule), since (ISO timestamp on triggered_at).

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |
| state | query | string or null | no |  | open (no disposition yet), or one disposition: acknowledged, actioned, escalated, dismissed, false_positive. |
| alert_source | query | string or null | no |  | rule (rule-builder rules, every rule since 24 Nov 2026), cluster or cve (rows fired by the older rule tables). |
| since | query | string or null | no |  | ISO-8601 timestamp. Only alerts that fired at or after it. |
| limit | query | integer | no | 100 | Rows per page, up to 500. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/alerts"
```

### Response fields

Newest first. `alert_source` is rule for rule-builder rules; cluster and cve are rows fired by the older rule tables.

| Field | Type | Meaning |
| --- | --- | --- |
| count | integer | Rows in this page |
| limit | integer | Page size applied (500 at most) |
| offset | integer | Rows skipped |
| alerts | array | One row per match |
| alerts[].alert_source | string | rule, cluster or cve |
| alerts[].trigger_id | integer | Id of the match, as sent in the rule webhook |
| alerts[].mssp_customer_id | integer or null | Managed customer the match belongs to |
| alerts[].rule_name | string | Name of the rule that fired |
| alerts[].entity_ref | string | What matched: a cluster id, a CVE id or a leak-site listing id |
| alerts[].rule_source | string or null | For rule rows: stories, cves or darkweb, which says what entity_ref is |
| alerts[].triggered_at | string or null | ISO-8601, when the rule fired |
| alerts[].disposition | string | open, or acknowledged, actioned, escalated, dismissed or false_positive |
| alerts[].disposition_note | string or null | Note left with the disposition |
| alerts[].disposed_by | string or null | Who set the disposition |
| alerts[].disposed_at | string or null | ISO-8601, when the disposition was set |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "count": 2,
  "limit": 100,
  "offset": 0,
  "alerts": [
    {
      "alert_source": "rule",
      "trigger_id": 1,
      "mssp_customer_id": null,
      "rule_name": "Example Vendor: KEV or Qilin",
      "entity_ref": "00000000-0000-4000-8000-000000000001",
      "rule_source": "stories",
      "triggered_at": "2026-12-04T22:30:00+00:00",
      "disposition": "open",
      "disposition_note": null,
      "disposed_by": null,
      "disposed_at": null
    },
    {
      "alert_source": "rule",
      "trigger_id": 2,
      "mssp_customer_id": null,
      "rule_name": "Example Vendor KEV",
      "entity_ref": "CVE-2024-3400",
      "rule_source": "cves",
      "triggered_at": "2026-12-03T08:00:00+00:00",
      "disposition": "acknowledged",
      "disposition_note": "Patched on all gateways",
      "disposed_by": "00000000-0000-4000-8000-000000000900",
      "disposed_at": "2026-12-03T11:20:00+00:00"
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

## Standards and sources

- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What is recorded for each alert?
The rule, what matched (a story, a CVE or a leak-site listing), when it fired, and the disposition: acknowledged, actioned, escalated, dismissed or false positive, with who set it and when.

How do I list only alerts nobody has handled?
Pass state=open.

Can I match a row to the webhook call?
Yes. trigger_id and entity_ref are the same identifiers the rule webhook sends.

## Related

[Alerts reference · →](https://threatcluster.io/about/api-reference/alerts) · [Alerts guide · →](https://threatcluster.io/guides/alerts)

---
Canonical: https://threatcluster.io/about/api-reference/compliance  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
