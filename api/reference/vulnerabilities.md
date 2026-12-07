# Vulnerabilities endpoints

> CVE lookups joined with EPSS scores, CISA KEV status and exploitation reporting. 6 endpoints with parameters, response fields and credit costs.

CVEs joined with EPSS, KEV and exploitation reporting.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /vulnerabilities | 1 | vulns:read |
| GET | /vulnerabilities/{cve_id} | 1 | vulns:read |
| GET | /vulnerabilities/by-product | 2 | vulns:read |
| GET | /vulnerabilities/stats | 1 | vulns:read |
| GET | /vulnerabilities/{cve_id}/attack-flow | 3 | vulns:read |
| GET | /vulnerabilities/{cve_id}/exploits | 1 | vulns:read |

## GET · /vulnerabilities

List CVEs

1 credit per call · scope `vulns:read`

CVEs published in a window, newest first, with CVSS, EPSS, KEV status and whether a public exploit is known. Paged with page and limit; free keys get the last 7 days and 10 rows.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| days | query | integer | no | 30 | CVEs published in the last N days, up to 730. Ignored when published_after is set. |
| severity | query | string | no |  | Comma-separated: CRITICAL, HIGH, MEDIUM, LOW. |
| kev_only | query | boolean | no | false | Only CVEs in the CISA Known Exploited Vulnerabilities catalog. |
| has_exploit | query | boolean | no | false | Only CVEs with a known public exploit. |
| vendor | query | string | no |  | Only CVEs naming this vendor in affected_vendors. |
| product | query | string | no |  | Only CVEs naming this product in affected_products. |
| published_after | query | string | no |  | ISO-8601 date. Absolute start of the range instead of days. Also the polling parameter: pass the newest published_date you saw last run. |
| published_before | query | string | no |  | ISO-8601 date. Absolute end of the range. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only CVEs we first stored after it, whatever their publish date. Use it as a cursor set to your last poll time. |
| page | query | integer | no | 1 | Page number, from 1. |
| limit | query | integer | no | 50 | Results per page, up to 100. Free keys get at most 10. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| cves | array | CVEs matching the filters, newest published first. |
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
| total | integer | Matching CVEs before paging. |
| page | integer | Page number returned, from 1. |
| limit | integer | Page size applied, after plan limits. |
| pages | integer | Total pages at this limit; 0 when nothing matched. |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "cves": [
    {
      "cve_id": "CVE-2026-129243",
      "description": "GeoServer is an open source server that allows users to share and edit geospatial data. Prior to \"org.geoserver:gs-ows\" versions 2.27.7, 2.28.6, and 3.0.2, a service parameter with a prefix, such as service=x/WFS, was resolved to the WFS service by the dispatcher, but service security checked the unresolved name x/WFS. No rule matched, so operations restricted in service security ran without a role check. The default configuration restricts CreateStoredQuery and DropStoredQuery to administrators, so anonymous users could create and delete WFS stored queries. This issue has been patched in versions 2.27.7, 2.28.6, and 3.0.2.",
      "published_date": "2026-11-30T18:18:30.483000",
      "last_modified": "2026-11-30T20:54:53.117000",
      "cvss_v3_score": 8.6,
      "cvss_v3_severity": "HIGH",
      "cvss_v3_vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:L",
      "cvss_v4_score": 8.8,
      "cvss_v4_severity": "HIGH",
      "cvss_v4_vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:L/VI:H/VA:L/SC:N/SI:N/SA:N/E:X/CR:X/IR:X/AR:X/MAV:X/MAC:X/MAT:X/MPR:X/MUI:X/MVC:X/MVI:X/MVA:X/MSC:X/MSI:X/MSA:X/S:X/AU:X/R:X/V:X/RE:X/U:X",
      "cvss_score": 8.6,
      "cvss_severity": "HIGH",
      "cwe_ids": [
        "CWE-863"
      ],
      "affected_vendors": [
        "osgeo"
      ],
      "affected_products": [
        "geoserver"
      ],
      "in_kev": true,
      "kev_added_date": "2026-11-27",
      "kev_due_date": "2026-11-30",
      "ransomware_use": "Unknown",
      "has_exploit": false,
      "exploit_count": 0,
      "exploit_urls": [],
      "mention_count": 10
    }
  ],
  "total": 31,
  "page": 1,
  "limit": 1,
  "pages": 31,
  "tier": "free"
}
```

## GET · /vulnerabilities/{cve_id}

CVE detail

1 credit per call · scope `vulns:read`

Get detailed CVE information.

Returns full CVE details including CVSS, affected products, KEV status, and exploit info.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| cve_id | path | string | yes |  | CVE id, such as CVE-2026-136716. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities/{cve_id}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| cve_id | string | CVE identifier, e.g. CVE-2026-136716 |
| description | string or null | NVD description |
| cvss_v3_score | number or null | CVSS v3 base score, 0.0 to 10.0 |
| cvss_v3_severity | string or null | CRITICAL, HIGH, MEDIUM, LOW or NONE |
| affected_vendors | array or null | Vendors named in the CPE data, lower case |
| affected_products | array or null | Products named in the CPE data, lower case |
| cpe_configurations | array or null | Structured CPE data with version ranges: [{vendor, product, vulnerable, version, version_start, version_end, ...}] |
| in_kev | boolean or null | True when the CVE is in CISA's Known Exploited Vulnerabilities catalog |
| has_exploit | boolean or null | True when exploitation or a public exploit has been reported |
| epss_score | number or null | EPSS probability of exploitation in the next 30 days, 0 to 1 (0.0546 = 5.46%) |
| epss_percentile | number or null | EPSS percentile, 0 to 1 (0.9353 = higher than 93.5% of CVEs) |
| published_date | string or null | NVD publication time, ISO 8601 |
| last_modified | string or null | NVD last-modified time, ISO 8601 |
| kev_added_date | string or null | Date CISA added it to KEV, YYYY-MM-DD |
| kev_due_date | string or null | CISA remediation due date for US federal agencies, YYYY-MM-DD |
| ransomware_use | string or null | CISA's 'Known' or 'Unknown' use in ransomware campaigns |
| exploit_count | integer or null | Number of public exploits or exploitation reports found |
| id | integer or null | Internal row id |
| cvss_v3_vector | string or null | CVSS v3 vector string |
| cwe_ids | array or null | CWE weakness ids, e.g. CWE-754 |
| reference_urls | array or null | NVD references: {url, tags, source} objects, or plain URLs on older rows |
| first_exploit_date | string or null | Date exploitation or a public exploit was first reported, YYYY-MM-DD |
| fetched_at | string or null | When ThreatCluster last refreshed this record |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "cve_id": "CVE-2026-136716",
  "description": "Improper Check for Unusual or Exceptional Conditions vulnerability in Drupal Drupal core allows Forceful Browsing. This issue affects Drupal core versions: from 0.0.0 to 10.6.23, from 11.0.0 to 11.3.23, from 11.4.0 to 11.4.14.",
  "cvss_v3_score": 9.8,
  "cvss_v3_severity": "CRITICAL",
  "cvss_v3_vector": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
  "cwe_ids": [
    "CWE-754"
  ],
  "affected_vendors": [
    "drupal"
  ],
  "affected_products": [
    "drupal"
  ],
  "in_kev": true,
  "kev_added_date": "2026-11-27",
  "kev_due_date": "2026-11-30",
  "ransomware_use": "Unknown",
  "has_exploit": true,
  "exploit_count": 1,
  "first_exploit_date": "2026-11-26",
  "epss_score": 0.0546,
  "epss_percentile": 0.9353,
  "published_date": "2026-11-26T01:17:10.517000",
  "reference_urls": [
    {
      "url": "https://www.drupal.org/sa-core-2026-019",
      "tags": [
        "Vendor Advisory"
      ],
      "source": "Drupal Security Team"
    }
  ]
}
```

## GET · /vulnerabilities/by-product

CVEs grouped by product

2 credits per call · scope `vulns:read`

One entry per product, with every CVE published for it in the window: the CVEs for the same product consolidated instead of one row each (3 Dec 2026). Products are keyed on the first vendor and product each CVE names. Sorted by how many CVEs, then by highest CVSS.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| days | query | integer | no | 30 | CVEs published in the last N days, up to 365. |
| vendor | query | string or null | no |  | Comma-separated vendor names, however written ("Palo Alto Networks" = paloaltonetworks). |
| product | query | string or null | no |  | Comma-separated product names; a name also matches as whole words inside a longer one ("FortiOS" in fortios_7.2). |
| kev_only | query | boolean | no | false | Only CVEs on CISA KEV. |
| has_exploit | query | boolean | no | false | Only CVEs with a known public exploit. |
| min_cvss | query | number or null | no |  | Only CVEs with at least this CVSS v3 score. |
| limit | query | integer | no | 25 | Products to return, up to 100. |
| cves_per_product | query | integer | no | 20 | CVEs listed per product, up to 50. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities/by-product"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| groups | array | One entry per product, most CVEs first, then highest CVSS. |
| groups[].product | string | The product as its CVEs write it, with the vendor, e.g. "Fortinet FortiOS" |
| groups[].vendor_key | string or null | Vendor as stored in affected_vendors (lower case) |
| groups[].product_key | string or null | Product as stored in affected_products (lower case) |
| groups[].cve_count | integer | CVEs in the window for this product |
| groups[].kev_count | integer | Of those, how many are on CISA KEV |
| groups[].exploit_count | integer | Of those, how many have a public exploit |
| groups[].max_cvss | number or null | Highest CVSS v3 score among them |
| groups[].newest | string or null | Publication time of the newest, ISO 8601 |
| groups[].cves | array | The product's CVEs, newest first (up to cves_per_product) |
| total_groups | integer | Products with at least one matching CVE, before limit. |
| total_cves | integer | Matching CVEs across every product. |
| days | integer | Window applied, in days, after plan limits. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "groups": [
    {
      "product": "Palo Alto Networks PAN-OS",
      "vendor_key": "palo alto networks",
      "product_key": "pan-os",
      "cve_count": 5,
      "kev_count": 0,
      "exploit_count": 0,
      "newest": "2026-11-11T20:17:03.780000",
      "cves": [
        {
          "cve_id": "CVE-2026-0330",
          "title": "A remote code execution (RCE) vulnerability in Palo Alto Networks PAN-OS® software on Panorama enables an authenticated administrator with network access to execute arbitrary code with root privileges.\n\n\n\nThe security risk posed by this issue is significantly minimized by rest...",
          "in_kev": false,
          "has_exploit": false,
          "epss_percentile": 0.5236,
          "published_date": "2026-11-11T20:17:03.780000"
        },
        {
          "cve_id": "CVE-2026-0329",
          "title": "A buffer overflow vulnerability in Palo Alto Networks PAN-OS® software enables an unauthenticated attacker with network access to cause a denial of service (DoS) condition by sending specially crafted network traffic to or through a dataplane interface.\n\n\n\nCloud NGFW and Panor...",
          "in_kev": false,
          "has_exploit": false,
          "epss_percentile": 0.426,
          "published_date": "2026-11-11T20:17:03.140000"
        }
      ]
    },
    {
      "product": "Palo Alto Networks Cloud Ngfw",
      "vendor_key": "palo alto networks",
      "product_key": "cloud ngfw",
      "cve_count": 2,
      "kev_count": 0,
      "exploit_count": 0,
      "newest": "2026-11-11T20:17:04.380000",
      "cves": [
        {
          "cve_id": "CVE-2026-0331",
          "title": "An information disclosure vulnerability in Palo Alto Networks PAN-OS® software enables an unauthenticated remote attacker with network access  to obtain sensitive firewall and session information by sending traffic to or through a dataplane interface.\n\n\n\nPanorama is not affect...",
          "in_kev": false,
          "has_exploit": false,
          "epss_percentile": 0.516,
          "published_date": "2026-11-11T20:17:04.380000"
        },
        {
          "cve_id": "CVE-2026-0326",
          "title": "A buffer overflow vulnerability in Palo Alto Networks PAN-OS software enables an unauthenticated attacker to disrupt service processing by causing a service process crash or memory corruption.\n\n\n\nPanorama and Prisma® Access are not affected by this vulnerability.",
          "in_kev": false,
          "has_exploit": false,
          "epss_percentile": 0.426,
          "published_date": "2026-11-11T20:17:01.890000"
        }
      ]
    }
  ],
  "total_groups": 2,
  "total_cves": 7,
  "days": 30
}
```

## GET · /vulnerabilities/stats

CVE counts + severity breakdown

1 credit per call · scope `vulns:read`

Get vulnerability statistics.

Returns total CVEs, KEV count, severity breakdown, and recent trends.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities/stats"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| total_cves | integer | All CVEs we hold. |
| kev_count | integer | CVEs in CISA's Known Exploited Vulnerabilities catalog. |
| with_exploits | integer | CVEs with reported exploitation or a public exploit. |
| last_7_days | integer | CVEs published in the last 7 days. |
| severity_breakdown | object | CVEs published in the last 30 days, by CVSS v3 severity. |
| severity_breakdown.CRITICAL | integer or null | CVEs rated CRITICAL (CVSS v3) published in the last 30 days. |
| severity_breakdown.HIGH | integer or null | CVEs rated HIGH published in the last 30 days. |
| severity_breakdown.MEDIUM | integer or null | CVEs rated MEDIUM published in the last 30 days. |
| severity_breakdown.LOW | integer or null | CVEs rated LOW published in the last 30 days. |
| severity_breakdown.NONE | integer or null | CVEs rated NONE published in the last 30 days. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "total_cves": 115089,
  "kev_count": 1814,
  "with_exploits": 1134,
  "last_7_days": 5903,
  "severity_breakdown": {
    "CRITICAL": 1087,
    "HIGH": 5922,
    "MEDIUM": 6683,
    "LOW": 868,
    "NONE": 3
  }
}
```

## GET · /vulnerabilities/{cve_id}/attack-flow

Stored attack flow for a CVE

3 credits per call · scope `vulns:read`

The stored attack flow for a CVE, in the CTID Attack Flow format: how it is exploited, step by step, mapped to MITRE ATT&CK.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| cve_id | path | string | yes |  | CVE id, such as CVE-2026-136716. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities/{cve_id}/attack-flow"
```

### Response fields

Starter and up. Read-only: returns a stored flow, or 404 with error `not_generated`. `stix` is null for older flows.

| Field | Type | Meaning |
| --- | --- | --- |
| cve_id | string | CVE id, upper case |
| flow | object | The attack flow |
| flow.nodes | array | Steps in the flow |
| flow.edges | array | Links between steps |
| flow.notes | string or null | Notes on the flow |
| flow.confidence | string or null | Confidence in the flow |
| stix | object or null | The flow as a STIX bundle, when stored |
| source_cluster_id | string | Cluster the flow was built from, when stored |
| confidence | string | Confidence of the generation, when stored |
| model | string | Model that generated the flow, when stored |
| generated_at | string | When the flow was generated, when stored |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "cve_id": "CVE-2026-20127",
  "flow": {
    "nodes": [
      {
        "id": "n1",
        "type": "initial_access",
        "label": "Vulnerability in Cisco SD-WAN Controller",
        "tactic": "TA0001",
        "evidence": "Exploitable via crafted requests to the SD-WAN Controller, allowing unauthenticated remote access.",
        "technique": "T1190",
        "entity_ref": "cve: CVE-2026-20127"
      },
      {
        "id": "n2",
        "type": "initial_access",
        "label": "Unauthenticated remote access to vManage",
        "tactic": "TA0001",
        "evidence": "Attackers send crafted requests to bypass authentication and log in as high-privileged user.",
        "technique": "T1190",
        "entity_ref": "cve: CVE-2026-20127"
      }
    ],
    "edges": [
      {
        "to": "n2",
        "from": "n1",
        "label": "exploits"
      },
      {
        "to": "n3",
        "from": "n2",
        "label": "accesses"
      }
    ],
    "notes": "Attack chain based on technical details and indicators; assumes active exploitation and successful privilege escalation.",
    "confidence": 0.9
  },
  "stix": {
    "id": "bundle--5308c2f3-fdea-4ac4-80b1-7f488b903196",
    "type": "bundle",
    "objects": [
      {
        "id": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d",
        "name": "ThreatCluster",
        "type": "identity",
        "created": "2026-09-28T06:33:29.000Z",
        "modified": "2026-09-28T06:33:29.000Z",
        "spec_version": "2.1",
        "identity_class": "organization"
      },
      {
        "id": "attack-flow--94c4f860-7cec-55fd-b4ba-285ca81fa334",
        "name": "CVE-2026-20127",
        "type": "attack-flow",
        "scope": "incident",
        "created": "2026-09-28T06:33:29.000Z",
        "modified": "2026-09-28T06:33:29.000Z",
        "extensions": {
          "extension-definition--fb9c968a-a3ea-42f5-b3bf-fc9a9ebad18f": {
            "extension_type": "new-sdo"
          }
        },
        "start_refs": [
          "attack-action--5147ccae-42bc-5cbd-ad9d-0494831a8643"
        ],
        "description": "Attack chain based on technical details and indicators; assumes active exploitation and successful privilege escalation.",
        "spec_version": "2.1",
        "created_by_ref": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d"
      }
    ]
  },
  "source_cluster_id": "8ee7ff8d-a138-43ea-a409-44d67c1b3696",
  "confidence": 0.9,
  "model": "gpt-5-nano",
  "generated_at": "2026-09-28T06:33:29.627467+00:00"
}
```

## GET · /vulnerabilities/{cve_id}/exploits

Public exploit intelligence for a CVE

1 credit per call · scope `vulns:read`

Public exploit intelligence for a CVE: known proof-of-concept code, exploit modules and in-the-wild reports.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| cve_id | path | string | yes |  | CVE id, such as CVE-2026-136716. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/vulnerabilities/{cve_id}/exploits"
```

### Response fields

Rows come from our store (`source` db) or, failing that, a live PoC-in-GitHub lookup (`source` live), whose rows keep the upstream's own keys rather than the ones listed here. A free key gets only exploits published in the last 7 days, at most 10.

| Field | Type | Meaning |
| --- | --- | --- |
| cve_id | string | CVE id, upper case |
| exploits | array | Public exploits and proofs of concept |
| exploits[].url | string | Exploit URL (also in html_url) |
| exploits[].source | string or null | Where it was found |
| exploits[].full_name | string | Repository owner/name, or the last path segment |
| exploits[].name | string | Repository name |
| exploits[].description | string or null | Description |
| exploits[].stars | integer | GitHub stars (also in stargazers_count) |
| exploits[].published_at | string or null | When it was published (also in created_at) |
| exploits[].updated_at | string or null | When it was last updated |
| exploits[].cve_id | string | The CVE id |
| exploit_count | integer | Number of exploits known (on a free key, the rows returned) |
| cached | boolean | Whether the answer came from a store or cache |
| source | string | db or live |
| updated_at | string or null | ISO-8601, when our store last refreshed the list; db rows only |
| upstream_error | boolean | Present and true when the live lookup failed |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "cve_id": "CVE-2024-3400",
  "exploits": [
    {
      "html_url": "https://github.com/0x0d3ad/CVE-2024-3400",
      "url": "https://github.com/0x0d3ad/CVE-2024-3400",
      "source": "github",
      "full_name": "0x0d3ad/CVE-2024-3400",
      "name": "CVE-2024-3400",
      "description": "CVE-2024-3400",
      "stargazers_count": 26,
      "stars": 26,
      "created_at": "2024-04-13 23:00:31",
      "published_at": "2024-04-13 23:00:31",
      "updated_at": "2024-04-18 04:08:06",
      "cve_id": "CVE-2024-3400"
    },
    {
      "html_url": "https://github.com/h4x0r-dz/CVE-2024-3400",
      "url": "https://github.com/h4x0r-dz/CVE-2024-3400",
      "source": "github",
      "full_name": "h4x0r-dz/CVE-2024-3400",
      "name": "CVE-2024-3400",
      "description": "CVE-2024-3400 Palo Alto OS Command Injection",
      "stargazers_count": 14,
      "stars": 14,
      "created_at": "2024-04-16 23:18:08",
      "published_at": "2024-04-16 23:18:08",
      "updated_at": "2024-04-17 03:34:21",
      "cve_id": "CVE-2024-3400"
    }
  ],
  "exploit_count": 20,
  "cached": true,
  "source": "db",
  "updated_at": "2026-12-05T05:04:28.773589"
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

A free key looking up a CVE published more than 7 days ago gets 403 lookback_exceeded. A script that walks a scanner export should skip those ids, as the CVE triage script does.

published_after filters by NVD publish date; a CVE we stored late is only caught by ingested_since.

### What the data can miss

has_exploit=false means no public proof-of-concept was found in the sources we index, not that none exists.

EPSS is a probability, not a sign of exploitation; KEV only lists exploitation CISA has confirmed.

## Standards and sources

- [NIST National Vulnerability Database](https://nvd.nist.gov/)
- [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [FIRST EPSS (Exploit Prediction Scoring System)](https://www.first.org/epss/)
- [FIRST CVSS](https://www.first.org/cvss/)
- [MITRE CWE](https://cwe.mitre.org/)
- [PoC-in-GitHub, the index of public proof-of-concept repositories behind has_exploit](https://poc-in-github.motikan2010.net/)
- [Attack Flow (Center for Threat-Informed Defense)](https://center-for-threat-informed-defense.github.io/attack-flow/)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

Where do the fields come from?
The CVE record, CVSS and CWE come from NVD; in_kev and the KEV dates from the CISA KEV catalog; epss_score and epss_percentile from FIRST EPSS; has_exploit, exploit_count and first_exploit_date from public proof-of-concept repositories on GitHub, indexed by PoC-in-GitHub and refreshed daily.

How do I poll for new CVEs?
Use ingested_since set to your last poll time, which catches CVEs we stored late whatever their publish date, or published_after set to the newest published_date you saw.

Which endpoint should I use?
GET /vulnerabilities to list and filter (KEV only, severity, published dates); GET /vulnerabilities/{cve_id} for one full record; /exploits for the exploit links behind has_exploit; /stats for counts; /attack-flow for the attack-flow graph of one CVE.

How should I combine KEV, EPSS and exploits?
A common order is: in_kev first, then has_exploit, then a high epss_percentile, then CVSS. The CVE triage script on /build/cve-triage does this in a few lines.

What does a free key get?
Free keys cover the last 7 days, with at most 10 rows a list and trimmed records; an older record returns 403 lookback_exceeded. Starter has 90 days of history, Growth and Business the full archive.

## Related

[CVE triage script · combine KEV, EPSS and exploit data into one priority · →](https://threatcluster.io/build/cve-triage) · [Exploited this week script · →](https://threatcluster.io/build/exploited-this-week) · [Is this CVE exploited? · →](https://threatcluster.io/guides/is-this-cve-exploited)

---
Canonical: https://threatcluster.io/about/api-reference/vulnerabilities  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
