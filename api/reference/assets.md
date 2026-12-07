# Assets endpoints

> Send an asset list for your account or a managed customer and get alerts on its products. Starter and up. 3 endpoints with parameters and credit costs.

Send your asset list and keep two alert rules for the products on it. Starter and up.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /assets | 1 | feeds:read |
| PUT | /assets | 1 | feeds:write |
| DELETE | /assets | 1 | feeds:write |

## GET · /assets

Read the stored asset snapshot for a scope

1 credit per call · scope `feeds:read`

The current asset snapshot for your scope (or one managed customer), each software item annotated with the entity it resolved to and the match confidence.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/assets"
```

### Response fields

Up to 1,000 assets, sorted by name.

| Field | Type | Meaning |
| --- | --- | --- |
| assets | array | The stored snapshot |
| assets[].asset_ref | string | Your reference for the asset |
| assets[].name | string | Asset name |
| assets[].device_type | string or null | Device type |
| assets[].role | string or null | Role |
| assets[].internet_facing | boolean or null | Whether it is internet-facing |
| assets[].criticality | string or null | Criticality |
| assets[].os | object or null | name, version, cpe, plus entity_type, entity_value and confidence when it resolved |
| assets[].hardware | object or null | vendor, model |
| assets[].software | array | vendor, product, version, cpe, purl, plus entity_type, entity_value and confidence when the product resolved |
| assets[].source | string | Where the record came from (agent by default) |
| assets[].source_product | string or null | Tool that produced the record |
| assets[].snapshot_at | string | ISO-8601, when the snapshot was stored |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "assets": [
    {
      "asset_ref": "api:vpn-gw-01",
      "name": "vpn-gw-01",
      "device_type": "network",
      "role": "vpn_gateway",
      "internet_facing": true,
      "criticality": "high",
      "os": {
        "name": "PAN-OS",
        "version": "10.2.9",
        "cpe": null,
        "entity_type": "platform",
        "entity_value": "PAN-OS",
        "confidence": "exact"
      },
      "hardware": {
        "vendor": "Example Vendor",
        "model": "EX-3200"
      },
      "software": [
        {
          "vendor": "Example Vendor",
          "product": "GlobalProtect",
          "version": "6.2.1",
          "cpe": null,
          "purl": null,
          "entity_type": "platform",
          "entity_value": "GlobalProtect",
          "confidence": "exact"
        }
      ],
      "source": "agent",
      "source_product": "Example RMM",
      "snapshot_at": "2026-12-05T10:00:00+00:00"
    }
  ],
  "mssp_customer_id": null
}
```

## PUT · /assets

Submit an asset snapshot (replaces the previous one)

1 credit per call · scope `feeds:write`

Submit the FULL current asset set for one scope (your account, or one managed customer). Vendors, products and OSes are resolved to ThreatCluster entities. The scope gets two alert rules built from the result, kept up to date on every submission: "My assets: vulnerabilities" (CVEs for your products that are on CISA KEV, have a public exploit or are in the top 5% by EPSS) and "My assets: news" (stories about your products). They alert in the app until you choose other delivery, and you can tune their filters in the rule builder (GET /alert-rules lists them). An auto-managed "My Assets" custom feed (with its own RSS URL) mirrors the names. Your default feed is not changed. Snapshot semantics: the submitted set replaces the previous import. Returns resolution counts, the rules and the unmatched raw strings.

Scoping: pass `mssp_customer_id` as a QUERY parameter (a customer-bound key is refused without the matching value: the binding is enforced before this handler runs). Omit it entirely for your personal scope.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request body · AssetImportRequest

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| assets | array | yes | The full asset list for this scope, 1 to 500 records; it replaces the previous list. |
| mssp_customer_id | integer or null | no | Deprecated here: pass mssp_customer_id as a QUERY parameter instead (required to match for customer-bound keys; the body field is a fallback for unbound keys). Omit both for your own account's scope. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X PUT \
  -H "Content-Type: application/json" -d '{"assets":[{"criticality":4,"device_type":"network_appliance","hardware":{"model":"FortiGate 60F","vendor":"Fortinet"},"internet_facing":true,"name":"edge-fw-01","os":{"name":"FortiOS","version":"7.2.8"},"role":"firewall","software":[],"source":"manual"},{"criticality":4,"device_type":"server","name":"dc-01","os":{"name":"Windows Server 2019","version":"10.0.17763"},"role":"domain controller","software":[{"product":"Backup & Replication","vendor":"Veeam","version":"12.1.2"}]}],"mssp_customer_id":4}' \
  "https://threatcluster.io/api/public/v1/assets"
```

### Response fields

Replaces the scope's previous snapshot.

| Field | Type | Meaning |
| --- | --- | --- |
| assets | integer | Assets stored from this snapshot |
| entities | object | How the vendor, product and OS names resolved |
| entities.resolved | integer | Distinct ThreatCluster entities matched |
| entities.exact | integer | Of those, exact matches |
| entities.probable | integer | Of those, probable matches |
| entities.added | integer | Names newly added to the scope |
| entities.kept | integer | Names already there and kept |
| entities.removed | integer | Earlier names removed (confirmed ones are kept) |
| unmatched | array | Text that matched no entity (first 50 strings) |
| feed | object or null | The auto-managed My Assets feed: uuid, entity_count; null when there are no names |
| rules | array | The asset alert rules that exist now: kind, uuid, products |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "assets": 1,
  "entities": {
    "resolved": 2,
    "exact": 2,
    "probable": 0,
    "added": 2,
    "kept": 0,
    "removed": 0
  },
  "unmatched": [
    "Example Internal Tool 3.1"
  ],
  "feed": {
    "uuid": "00000000-0000-4000-8000-000000000301",
    "entity_count": 2
  },
  "rules": [
    {
      "kind": "cves",
      "uuid": "00000000-0000-4000-8000-000000000302",
      "products": 2
    },
    {
      "kind": "stories",
      "uuid": "00000000-0000-4000-8000-000000000303",
      "products": 2
    }
  ],
  "mssp_customer_id": null
}
```

## DELETE · /assets

Clear a scope's imported assets

1 credit per call · scope `feeds:write`

Remove the scope's asset snapshot, its imported names, its two asset alert rules and the auto-managed "My Assets" feed. Your default feed is untouched.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| mssp_customer_id | query | integer or null | no |  | Business: act for one managed customer (its id from GET /mssp/customers). Omit for your own workspace. |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X DELETE \
  "https://threatcluster.io/api/public/v1/assets"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| ok | boolean | Always true |
| mssp_customer_id | integer or null | Managed customer the call acted for; null for your own workspace |
| keywords_removed | integer | Imported names removed |
| assets_removed | integer | Assets removed |
| rules_removed | integer | Asset alert rules removed |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "ok": true,
  "mssp_customer_id": null,
  "keywords_removed": 2,
  "assets_removed": 1,
  "rules_removed": 2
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

### What the data can miss

Matching is by vendor and product name, so software with an unusual or internal name may not match.

## Standards and sources

- [NIST National Vulnerability Database](https://nvd.nist.gov/)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What happens when I send an asset list?
We match the vendors and products in it and keep two alert rules for them, so new CVEs and stories about your software alert you. Sending a new list replaces the old one.

Which scope do I need?
GET /assets needs feeds:read; PUT and DELETE need feeds:write. Both are on Starter and up.

Can I keep a list per customer?
Yes, on Business: pass mssp_customer_id to keep a separate list for each managed customer.

## Related

[My assets guide · →](https://threatcluster.io/guides/my-assets) · [Alerts reference · →](https://threatcluster.io/about/api-reference/alerts)

---
Canonical: https://threatcluster.io/about/api-reference/assets  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
