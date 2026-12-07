# Dark web endpoints

> Ransomware leak-site victims, groups and listings from our own collection, over REST. 10 endpoints with parameters, response fields and credit costs.

Ransomware leak-site listings, groups and victim records from our own collection. A listing is a claim by the group, not a confirmed breach.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /darkweb/keyword-hits | 3 | darkweb:read |
| GET | /darkweb/stats | 1 | darkweb:read |
| GET | /darkweb/trends | 3 | darkweb:read |
| GET | /darkweb/ransomware/groups | 1 | darkweb:read |
| GET | /darkweb/ransomware/victims | 1 | darkweb:read |
| GET | /darkweb/ransomware/group/{group_name} | 1 | darkweb:read |
| GET | /darkweb/ransomware/victim/{victim_id} | 10 | darkweb:read |
| GET | /darkweb/ransomware/victims/export | 5 | darkweb:read |
| GET | /darkweb/ransomware/victims/facets | 1 | darkweb:read |
| GET | /entities/company/{name}/darkweb-profile | 3 | darkweb:read |

## GET · /darkweb/keyword-hits

Keyword match across ransomware victims and groups

3 credits per call · scope `darkweb:read`

Match one or more keywords against ransomware victim names and group names. Case-insensitive substring match: ideal for supply-chain / brand monitoring.

Returns: { keywords, hits: {victims, groups}, total }

Starter and up (2026-09-20): brand / supply-chain monitoring across leak sites is the paid feature; a free key's FIRST call here starts its 7-day Starter trial and is served, later free calls get 403 upgrade_required.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| keywords | query | string | no |  | Comma-separated keywords to look for (required). Your stored monitoring keywords are not used here. |
| per_bucket_limit | query | integer | no | 25 | Hits per bucket, up to 100. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/keyword-hits"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| keywords | array | Echo of the keywords matched against |
| hits | object | Matches, split into victim listings and groups. |
| hits.victims | array | Listings whose victim name, website, description or post URL contains a keyword, newest first; held to your plan's lookback. |
| hits.groups | array | Groups whose name contains a keyword, with listing counts, most listings first. |
| total | integer | Sum across all buckets |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "keywords": [
    "acme"
  ],
  "hits": {
    "victims": [
      {
        "id": "0000000000000001",
        "victim_name": "Acme Holdings",
        "group_name": "qilin",
        "country": "US",
        "sector": "Manufacturing",
        "discovered": "2026-11-28T14:02:11+00:00"
      }
    ],
    "groups": []
  },
  "total": 1
}
```

## GET · /darkweb/stats

Dark-web counts + last-sync timestamp

1 credit per call · scope `darkweb:read`

Get dark web monitoring statistics.

Returns ransomware group counts and victim counts.

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/stats"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| ransomware_groups | integer | Ransomware groups we track. |
| total_victims | integer | All leak-site listings in the collection. |
| victims_last_7d | integer | Listings first seen in the last 7 days. |
| victims_last_30d | integer | Listings first seen in the last 30 days. |
| last_updated | string or null | When these counts were computed. |
| data_source | string or null | Where the counts were read from; currently always database. |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "ransomware_groups": 178,
  "total_victims": 23992,
  "victims_last_7d": 274,
  "victims_last_30d": 1438,
  "last_updated": "2026-12-01T21:45:02.163335+00:00",
  "data_source": "database"
}
```

## GET · /darkweb/trends

Dark-web trends: weekly victims, top industries, group heatmap

3 credits per call · scope `darkweb:read`

Time-series dark-web trends for dashboards: weekly victim counts, top industries, and a group×week activity heatmap.

Returns: { victims_weekly, top_industries, group_heatmap }

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| weeks | query | integer | no | 52 | Weeks in the weekly timeline, up to 156. |
| industry_days | query | integer | no | 90 | Days behind the top-industries list, up to 365. |
| heatmap_top_n | query | integer | no | 12 | Groups in the heatmap, up to 30. |
| heatmap_weeks | query | integer | no | 12 | Weeks in the heatmap, up to 52. |
| sector | query | string | no |  | Limit the weekly timeline and the group heatmap to one sector. top_industries is always returned in full. Values from GET /darkweb/ransomware/victims/facets. |
| mssp_customer_id | query | integer or null | no |  | Business: use this managed customer's stored sector when sector is not given. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/trends"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| victims_weekly | array | Listings per week, oldest first, filtered to sector when given. |
| victims_weekly[].week | string | ISO date of the week-start (Monday) |
| victims_weekly[].count | integer | Listings first recorded that week; weeks with none are 0. |
| top_industries | array | Up to 25 sectors by listing count over industry_days; never filtered by sector. |
| top_industries[].industry | string | Victim sector as stored on the listings. |
| top_industries[].count | integer | Listings in that sector within industry_days. |
| group_heatmap | object | Weekly listing counts for the most active groups, filtered to sector when given. |
| group_heatmap.groups | array | Group names, row order in the heatmap |
| group_heatmap.weeks | array | Week-start dates, column order |
| group_heatmap.cells | object | group_name → weekly victim counts (aligned with weeks) |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "victims_weekly": [
    {
      "week": "2025-12-01",
      "count": 1
    },
    {
      "week": "2025-12-08",
      "count": 190
    }
  ],
  "top_industries": [
    {
      "industry": "Manufacturing",
      "count": 517
    },
    {
      "industry": "Professional Services",
      "count": 418
    }
  ],
  "group_heatmap": {
    "groups": [
      "n0n",
      "thegentlemen"
    ],
    "weeks": [
      "2026-09-07",
      "2026-09-14"
    ],
    "cells": {
      "n0n": [
        0,
        11
      ],
      "thegentlemen": [
        0,
        30
      ],
      "qilin": [
        0,
        31
      ],
      "incransom": [
        0,
        5
      ],
      "akira": [
        0,
        10
      ],
      "silentransomgroup": [
        0,
        1
      ],
      "safepay": [
        0,
        9
      ],
      "booba project": [
        0,
        2
      ],
      "rhysida": [
        0,
        2
      ],
      "settra": [
        0,
        6
      ],
      "everest": [
        0,
        0
      ],
      "vortex": [
        0,
        0
      ]
    }
  }
}
```

## GET · /darkweb/ransomware/groups

List ransomware groups

1 credit per call · scope `darkweb:read`

Get ransomware groups.

Returns list of ransomware groups with victim counts and activity status.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| active_only | query | boolean | no | false | Only groups with recent leak-site activity. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/groups"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| groups | array | Ransomware groups we track. |
| groups[].name | string | Group name as listed. |
| groups[].active | boolean or null | True when the group has posted recently. |
| groups[].victim_count | integer or null | All listings by the group in our collection. |
| groups[].recent_victim_count_30d | integer or null | Listings in the last 30 days. |
| groups[].last_seen | string or null | Date of the group's latest listing. |
| groups[].description | string or null | Background on the group. |
| groups[].has_captcha | boolean or null | True when its leak site sits behind a captcha. |
| groups[].profile_links | array or null | Research write-ups about the group. |
| groups[].tools | array or null | Tools the group is reported to use. |
| count | integer | Groups in this response. |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "groups": [
    {
      "name": "akira",
      "active": true,
      "victim_count": 1480,
      "recent_victim_count_30d": 35,
      "last_seen": "2026-11-30 00:00:00+00:00",
      "description": "The Akira ransomware group is said to have emerged in March 2023, and there's much speculation about its ties to the former CONTI ransomware group. …",
      "has_captcha": false,
      "profile_links": [],
      "tools": [
        "DonPAPI",
        "LaZagne",
        "Mimikatz",
        "PowerTool",
        "ThrottleStop driver"
      ]
    }
  ],
  "count": 1
}
```

## GET · /darkweb/ransomware/victims

List ransomware victims

1 credit per call · scope `darkweb:read`

Get ransomware victims.

Returns list of ransomware victims with group, date, and country info.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| days | query | integer | no | 30 | Listings from the last N days. Capped by plan: Free 7, Starter 90, Growth and Business the full archive. Free keys see listings at least 24 hours old. |
| group | query | string | no |  | Only this ransomware group. |
| country | query | string | no |  | Only this country code. |
| sector | query | string | no |  | Only this victim sector. Use the values from GET /darkweb/ransomware/victims/facets. |
| limit | query | integer | no | 100 | Rows to return, up to 500. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only listings first observed after it. Pass the newest discovered value you saw last run to poll. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/victims"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| victims | array | Leak-site listings matching the filters, newest first. Free keys get the listing fields only, at least 24 hours old. |
| victims[].id | string | 16-char victim id; stable primary key |
| victims[].group | string or null | Ransomware group short name (e.g. 'qilin') |
| victims[].name | string or null | Victim organisation name as posted on the leak site |
| victims[].discovered | string or null | ISO-8601 timestamp we first saw this victim |
| victims[].country | string or null | ISO-2 country code or full name |
| victims[].sector | string or null | Victim sector, as classified from the listing. |
| victims[].description | string or null | Text of the listing, as the group wrote it. |
| victims[].website | string or null | Victim website named in the listing. |
| victims[].screenshot_url | string or null | Screenshot of the listing, when we hold one |
| victims[].post_url | string or null | Onion URL of the original leak post |
| count | integer | Items returned in this response (not total) |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "victims": [
    {
      "id": "0000000000000001",
      "group": "obsoft",
      "name": "Example Company 1",
      "discovered": "2026-12-06 15:22:23.160199+00:00",
      "country": "US",
      "sector": "Not Found",
      "description": "Description withheld in documentation examples.",
      "first_party": false,
      "delisted": false,
      "fp_has_note": false,
      "fp_cats": 0
    },
    {
      "id": "0000000000000002",
      "group": "spirals",
      "name": "Example Company 2",
      "discovered": "2026-12-06 15:03:44.130200+00:00",
      "country": "JP",
      "sector": "Technology",
      "website": "https://example.com/victim-2",
      "victim_tld": "jp",
      "is_sea_hit": false,
      "domains": [
        "example2.com"
      ],
      "group_tags": [],
      "publication_at": "2026-12-11",
      "page_language": "en",
      "extracted_at": "2026-12-06 15:55:16.012522+00:00",
      "countries": [
        "Japan"
      ],
      "first_party": false,
      "delisted": false,
      "fp_has_note": false,
      "fp_cats": 0
    }
  ],
  "count": 2
}
```

## GET · /darkweb/ransomware/group/{group_name}

Ransomware group detail

1 credit per call · scope `darkweb:read`

Get detailed information about a specific ransomware group.

Returns group details, recent victims, and activity timeline.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| group_name | path | string | yes |  | Group name as listed, such as akira or qilin. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/group/{group_name}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| name | string | Group name as listed. |
| description | string or null | Background on the group. |
| active | boolean or null | Computed from recent victim activity, not upstream flag |
| has_captcha | boolean or null | True when its leak site sits behind a captcha. |
| first_seen | string or null | First time we saw the group. |
| last_seen | string or null | Date of its latest listing. |
| victim_count | integer or null | All listings by the group in our collection. |
| recent_victim_count_30d | integer or null | Listings in the last 30 days. |
| tools | array or null | Tools the group is reported to use. |
| urls | array or null | Tor leak-site URLs |
| profile_links | array or null | Analyst write-ups / research blogs |
| recent_victims | array or null | The group's newest listings. |
| recent_victims[].id | string | 16-char listing id; pass it to GET /darkweb/ransomware/victim/{victim_id}. |
| recent_victims[].name | string or null | Victim name as the group posted it. |
| recent_victims[].discovered | string or null | When the listing was first recorded. |
| recent_victims[].country | string or null | Victim country on the listing; our own crawl's reading wins when we have one. |
| recent_victims[].sector | string or null | Victim sector on the listing; our own crawl's reading wins when we have one. |
| screenshot_url | string or null | Screenshot from our own capture of the group's leak site, or of one of its listing pages, when we hold one. |
| page_title | string or null | Page title of the leak site at our last scrape. |
| ai_description | string or null | Short model-written description of what the leak site shows, from our last scrape. |
| ai_risk_tags | array or null | Short keywords for what the leak site shows, e.g. double_extortion, countdown_timer. |
| ai_language | string or null | ISO 639-1 language of the leak site, or 'unknown'. |
| captcha_or_login_gate | boolean or null | True when our last scrape met a captcha or login gate. |
| scraped_at | string or null | When we last scraped the group's leak site. |
| entities | object or null | Names seen on the leak site at our last scrape, keyed by type (company, country, industry, product). Companies listed there are the group's claims. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "name": "rhysida",
  "description": "Rhysida is a ransomware-as-a-service (RAAS) group that emerged in May 2023. The group utilizes a namesake ransomware through phishing attacks and Cobalt Strike to breach the targets' networks and deploy their payloads.<br> <br> The group threatens to publicly distribute exfilt...",
  "active": true,
  "has_captcha": false,
  "first_seen": "2023-06-05 11:25:22.945172+00:00",
  "last_seen": "2026-11-30 16:08:20.876312+00:00",
  "victim_count": 266,
  "tools": [
    "PowerView",
    "WinSCP"
  ],
  "urls": [
    "http://rhysidafc6lm7qa2mkiukbezh7zuth3i4wof4mh2audkymscjm6yegad.onion",
    "http://rhysidafohrhyy2aszi7bm32tnjat5xri65fopcxkdfxhi4tidsg7cad.onion"
  ],
  "profile_links": [],
  "recent_victims": [
    {
      "id": "00000000000000",
      "name": "Example Company 1",
      "discovered": "2026-11-30 16:08:20.876312+00:00",
      "country": "US",
      "sector": "Professional Services",
      "first_party": false,
      "delisted": false
    },
    {
      "id": "00000000000001",
      "name": "Example Company 2",
      "discovered": "2026-11-29 13:19:04.030289+00:00",
      "country": "US",
      "sector": "Professional Services",
      "first_party": false,
      "delisted": false
    }
  ],
  "screenshot_url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-groups/<group>/<timestamp>.png",
  "page_title": "Rhysida",
  "ai_description": "Ransomware leak site listing 'auctions' and published data catalogs for victims, with countdown timers, BTC price demands, a news section, and a contact form. It advertises stolen data sold for 10 BTC and publishes full file catalogs for three named victims.",
  "ai_risk_tags": [
    "double_extortion",
    "countdown_timer"
  ],
  "ai_language": "en",
  "captcha_or_login_gate": false,
  "scraped_at": "2026-11-21T06:24:34.285755+00:00",
  "entities": {
    "company": [
      "BK Law Group LLC",
      "M.C.S. Steel Public Company Limited"
    ],
    "country": [
      "Japan",
      "Myanmar"
    ],
    "industry": [
      "judicial services",
      "Legal"
    ]
  },
  "mirrors": [
    {
      "url": "http://rhysidafc6lm7qa2mkiukbezh7zuth3i4wof4mh2audkymscjm6yegad.onion",
      "alive": true,
      "last_alive_at": "2026-12-06T16:16:10.8952+00:00",
      "last_checked_at": "2026-12-06T16:16:10.8952+00:00",
      "consecutive_failures": 0,
      "text_bytes": 1499
    },
    {
      "url": "http://rhysidafohrhyy2aszi7bm32tnjat5xri65fopcxkdfxhi4tidsg7cad.onion",
      "alive": true,
      "last_alive_at": "2026-12-06T16:16:10.8952+00:00",
      "last_checked_at": "2026-12-06T16:16:10.8952+00:00",
      "consecutive_failures": 0,
      "text_bytes": 1499
    }
  ],
  "corpus_description": "Rhysida is a ransomware group that lists its victims on a dark web leak site and publishes claimed stolen records as pressure for payment, as in its threat to leak 2.6 terabytes of Anne Arundel County documents unless a $2 million ransom was paid. Across more than 250 claimed ...",
  "corpus_description_at": "2026-11-25 06:00:02.139202+00:00",
  "screenshot_is_victim_page": false,
  "first_party_only": [],
  "first_party_count": 0,
  "crawl": {
    "last_attempt_at": "2026-12-06 16:16:10.895200+00:00",
    "last_attempt_ok": true,
    "last_success_at": "2026-12-06 16:16:10.895200+00:00"
  },
  "total_victims": 266,
  "recent_30d": 31,
  "prev_30d": 20,
  "first_listing_at": "2024-01-01 13:06:21.368593+00:00",
  "last_listing_at": "2026-11-30 16:08:20.876312+00:00",
  "monthly": [
    {
      "month": "2026-01",
      "victims": 3
    },
    {
      "month": "2026-02",
      "victims": 6
    }
  ]
}
```

## GET · /darkweb/ransomware/victim/{victim_id}

Victim detail

10 credits per call · scope `darkweb:read`

Full enriched victim payload: base record + LLM-extracted fields (headquarters, revenue, data_size, publication_status, negotiation state), mirrored entities, leak images with personal details redacted and captioned, the full-page site screenshot captured via our own Tor pipeline, and `timeline`: the listing's dated events, oldest first, each with {at, event_type, precision, title, detail, source, upcoming}.

Returns 404 if not found.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| victim_id | path | string | yes |  | 16-character hex listing id, from GET /darkweb/ransomware/victims. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/victim/{victim_id}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| id | string | 16-char listing id; stable primary key. |
| victim_name | string or null | Victim organisation name as the group posted it. |
| group_name | string or null | Ransomware group that posted the listing. |
| discovered | string or null | ISO 8601 time the listing was first recorded. |
| country | string or null | Victim country on the listing; our own crawl's reading wins when we have one. |
| sector | string or null | Victim sector on the listing; our own crawl's reading wins when we have one. |
| description | string or null | Text of the listing, as the group wrote it. |
| website | string or null | Victim website named in the listing; our own crawl's reading wins when we have one. |
| post_url | string or null | Onion URL of the original leak post. |
| screenshot_url | string or null | Screenshot of the listing, when we hold one |
| scraped_at | string or null | When our collector fetched the leak post behind the extracted fields. |
| extracted_at | string or null | When the fields were extracted from that fetch. |
| scrape_ok | boolean or null | True when that fetch of the leak post succeeded. |
| scrape_error | string or null | Why that fetch failed, when it did. |
| legal_name | string or null | Victim's legal name, as stated on the leak post. |
| legal_form | string or null | Legal form as stated on the leak post, e.g. GmbH, Ltd, Inc. |
| headquarters | object or null | Headquarters as stated on the leak post: {city, region, country, address_raw}, or {raw} when only text was read. |
| revenue | object or null | Revenue as stated on the leak post: {value, currency, scale, raw}, or {raw} when only text was read. |
| employee_count | integer or null | Employee count as stated on the leak post. |
| founded_year | integer or null | Year founded, as stated on the leak post. |
| victim_description | string or null | AI-generated victim description |
| domains | array or null | The victim's own domains named on the leak post. |
| people | array or null | People the leak post names in connection with the victim; each object has name and may carry a role. |
| platforms | array or null | Commercial technologies the leak post says the victim uses, e.g. SAP, VMware. |
| data_size | object or null | Volume of data the group claims to hold: {value, unit, raw}, or {raw} when only text was read. |
| data_size_bytes | integer or null | The extracted data_size converted to bytes (1 GB = 1024^3). |
| file_count | integer or null | Number of files the group claims to hold. |
| view_count | integer or null | View counter shown on the leak post, when the site displays one. |
| data_categories | array or null | Kinds of data the group claims to hold, normalised, e.g. HR data, Financial data. |
| group_tags | array or null | Tags the leak site puts on the post, verbatim. |
| publication_status | string or null | listed \| countdown \| partial_leak \| fully_leaked \| removed |
| victim_status_raw | string or null | Status text exactly as the leak post displays it. |
| countdown | object or null | Countdown shown on the leak post when read: {days, hours, raw}, or {raw} when only text was read. |
| countdown_ends_at | string or null | When the post's countdown runs out, as read by our own crawl of the leak site. |
| posted_at | string or null | Date the leak post says the victim was added, YYYY-MM-DD. |
| publication_at | string or null | Date the group says the data will be published, YYYY-MM-DD. |
| ransom_amount | object or null | Ransom amount the group's post states: {value, currency, raw}, or {raw} when only text was read. |
| sample_files | array or null | File names the group shows as samples (up to 25), each {name, ...}. |
| file_types | object or null | Sample files per extension as the post lists them, e.g. {"pdf": 12}. |
| negotiation_contacts | object or null | Contact channels the group's post gives, keyed by channel, e.g. tox or onion. |
| negotiation_state | string or null | Negotiation status as the group's post presents it, as read by our own crawl of the leak site. |
| negotiation_chat_excerpts | array or null | Up to 10 excerpts of a negotiation chat shown on the post, each {speaker, text, ts}. |
| page_language | string or null | ISO 639-1 language of the leak post. |
| victim_tld | string or null | Top-level domain of the first domain in domains, e.g. com. |
| is_sea_hit | boolean or null | True when a victim domain has a Southeast Asian country TLD or the post places the victim in Southeast Asia. |
| image_count | integer or null | Images from the leak post we host (see images). |
| image_bytes | integer or null | Total size of those hosted images, in bytes. |
| images | array or null | The hosted images from the leak post, personal details redacted: each with its url, caption, hash, mime and bytes. |
| images[].url | string | URL of the redacted, watermarked thumbnail we host |
| images[].hash | string or null | First 32 hex characters of the SHA-256 of the image as we first stored it. |
| images[].bytes | integer or null | Size of the hosted image, in bytes. |
| images[].mime | string or null | Image MIME type, e.g. image/jpeg. |
| images[].source | string or null | Original onion URL the image was scraped from |
| images[].caption | string or null | Short factual caption of the image, written without reproducing personal data |
| images[].blurred | boolean or null | Always true for customer-facing images |
| site_screenshot_url | string or null | Full-page screenshot of the leak post from our own capture, watermarked with faces redacted. |
| site_screenshot_at | string or null | When that screenshot was captured. |
| site_screenshot_error | string or null | Why the last screenshot attempt failed, when it did. |
| entities | object or null | Entities extracted from the leak post, keyed by entity_type (company, country, industry, ...) → [{value, confidence}] |
| timeline | array or null | Dated events for this listing, oldest first, with any deadline the group printed as the last, upcoming entry. Built only from stored timestamps. |
| timeline[].at | string | ISO 8601 UTC instant. When precision is 'day' the source printed a date only and this is midnight UTC of that date. |
| timeline[].event_type | string | Derived from stored timestamps: posted \| first_recorded \| first_read \| screenshot_captured \| images_archived \| last_read \| last_seen \| delisted \| countdown_deadline \| publication_date. Observed changes between two of our reads: data_size_changed \| file_count_changed \| status_changed \| countdown_set \| countdown_changed \| countdown_cleared \| relisted \| screenshot_changed \| mirror_down \| mirror_up (a mirror of the group's leak site). |
| timeline[].precision | string | 'time' or 'day' |
| timeline[].title | string | Short sentence, e.g. "Aurora's countdown deadline". The group is the subject of every claim. |
| timeline[].detail | string | Context for the event, e.g. the claims as of our last read or the countdown text as printed. |
| timeline[].source | string | Where the date came from: 'leak site' (printed by the group), 'leak-site monitoring' (when the listing was first recorded) or 'ThreatCluster crawl' (our own collector). |
| timeline[].upcoming | boolean | True for a deadline (countdown_deadline, publication_date) still in the future at response time. |
| last_scraped_at | string or null | ISO 8601 UTC: the latest time ThreatCluster fetched the leak post (successful or not). |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "id": "0000000000000001",
  "victim_name": "Example Company 1",
  "group_name": "qilin",
  "discovered": "2026-11-28 14:02:11+00:00",
  "country": "US",
  "sector": "Manufacturing",
  "description": "Example Company 1 is a manufacturer of industrial parts. Data will be published if contact is not made.",
  "website": "example.com",
  "post_url": "http://exampleonionaddress.onion/blog/0000000000000001",
  "screenshot_url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-victim-shots/0000000000000001.png",
  "scraped_at": "2026-11-28 15:10:00+00:00",
  "extracted_at": "2026-11-28 15:11:30+00:00",
  "scrape_ok": true,
  "legal_name": "Example Company 1 Inc.",
  "legal_form": "Inc",
  "headquarters": {
    "city": "Springfield",
    "region": "IL",
    "country": "US",
    "address_raw": "Springfield, IL"
  },
  "revenue": {
    "value": 45,
    "currency": "USD",
    "scale": "million",
    "raw": "$45M"
  },
  "employee_count": 220,
  "founded_year": 1987,
  "victim_description": "Industrial parts manufacturer listed by the group with a claimed data set and a publication countdown.",
  "domains": [
    "example.com"
  ],
  "platforms": [
    "SAP"
  ],
  "data_size": {
    "value": 120,
    "unit": "GB",
    "raw": "120 GB"
  },
  "data_size_bytes": 128849018880,
  "file_count": 54000,
  "data_categories": [
    "Financial data",
    "HR data"
  ],
  "group_tags": [
    "countdown"
  ],
  "publication_status": "countdown",
  "victim_status_raw": "Publication in 6 days",
  "countdown": {
    "days": 6,
    "hours": 4,
    "raw": "6d 4h"
  },
  "countdown_ends_at": "2026-12-04 18:00:00+00:00",
  "posted_at": "2026-11-28",
  "publication_at": "2026-12-04",
  "sample_files": [
    {
      "name": "invoice_sample.pdf"
    }
  ],
  "file_types": {
    "pdf": 12,
    "xlsx": 4
  },
  "page_language": "en",
  "victim_tld": "com",
  "is_sea_hit": false,
  "image_count": 1,
  "image_bytes": 84211,
  "images": [
    {
      "url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-images/0000000000000001/0.jpg",
      "hash": "00000000000000000000000000000000",
      "bytes": 84211,
      "mime": "image/jpeg",
      "source": "http://exampleonionaddress.onion/img/0000000000000001/1.jpg",
      "caption": "Folder listing of the claimed data set, personal details redacted",
      "blurred": true
    }
  ],
  "site_screenshot_url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-victim-shots/0000000000000001-full.png",
  "site_screenshot_at": "2026-11-28 15:12:00+00:00",
  "entities": {
    "company": [
      {
        "value": "Example Company 1",
        "confidence": 0.95
      }
    ],
    "country": [
      {
        "value": "United States",
        "confidence": 0.9
      }
    ]
  },
  "timeline": [
    {
      "at": "2026-11-28T14:02:11+00:00",
      "event_type": "first_recorded",
      "precision": "time",
      "title": "Listing first recorded",
      "detail": "",
      "source": "leak-site monitoring",
      "upcoming": false
    }
  ],
  "last_scraped_at": "2026-12-05T06:00:00+00:00",
  "first_party": true,
  "delisted": false,
  "related_group_victims": [
    {
      "id": "0000000000000002",
      "victim_name": "Example Company 2",
      "discovered": "2026-11-27 09:15:00+00:00",
      "country": "DE",
      "sector": "Healthcare"
    }
  ]
}
```

## GET · /darkweb/ransomware/victims/export

Bulk export of ransomware victims (CSV or JSONL)

5 credits per call · scope `darkweb:read`

Export ransomware leak-site victims in bulk. Growth and Business.

Columns: id, name, group, discovered, ingested_at, country, sector, website, domains (`;`-separated in CSV, a list in JSONL), victim_tld, publication_status, data_size, url.

Rows are oldest first. When a file stops at `limit`, the `X-Export-Next-Since` header is the `since` for the next file.

Cost: 5 credits plus 1 per 100 rows in the file (a 10,000-row file is 105 credits). An empty file costs nothing. If the file needs more than your remaining credits it is refused with 429 and nothing is charged.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| format | query | string | no | csv | csv (default) or jsonl (one JSON object per line). |
| since | query | string | no |  | ISO-8601; listings discovered at or after it. |
| until | query | string | no |  | ISO-8601; listings discovered before it. |
| ingested_since | query | string | no |  | ISO-8601; rows that reached our store after it (a poll cursor). |
| group | query | string | no |  | ransomware group, case-insensitive substring (as /victims). |
| country | query | string | no |  | two-letter country code. |
| sector | query | string | no |  | victim sector, case-insensitive substring. Values: /victims/facets. |
| limit | query | integer | no | 10000 | rows per file, default 10,000, max 50,000. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/victims/export"
```

### Response fields

Growth and Business only. Streams a file, oldest first: format=csv (default, text/csv, `domains` joined with ;) or format=jsonl (application/x-ndjson, one object per line). Each row is a ransomware group's leak-site claim, not a confirmed breach. Headers: `X-Export-Rows`, `X-Export-Total`, and when the file stopped at `limit`, `X-Export-Truncated` and `X-Export-Next-Since`. The fields below are one row.

| Field | Type | Meaning |
| --- | --- | --- |
| id | integer | Listing id |
| name | string | Name the group posted |
| group | string | Ransomware group |
| discovered | string | ISO-8601, when the listing was discovered |
| ingested_at | string | ISO-8601, when the row reached our store |
| country | string or null | Country on the listing |
| sector | string or null | Sector on the listing |
| website | string or null | Website on the listing |
| domains | array | Domains linked to the listing (a ;-separated string in CSV) |
| victim_tld | string or null | Top-level domain of the listed website |
| publication_status | string or null | Whether the group says the data has been published |
| data_size | string or null | Data volume the group claims |
| url | string | ThreatCluster page for the listing |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
[
  {
    "id": "0000000000000001",
    "name": "Example Company 1",
    "group": "bianlian",
    "discovered": "2024-01-01T09:46:25.808356+00:00",
    "ingested_at": "2026-01-19T14:49:41.510545+00:00",
    "country": "US",
    "sector": "Transportation/Logistics",
    "website": "https://example.com/victim-1",
    "domains": [],
    "victim_tld": null,
    "publication_status": null,
    "data_size": null,
    "url": "https://example.com/victim-1"
  },
  {
    "id": "0000000000000002",
    "name": "Example Company 2",
    "group": "rhysida",
    "discovered": "2024-01-01T13:06:21.368593+00:00",
    "ingested_at": "2026-01-19T14:49:41.510545+00:00",
    "country": "GB",
    "sector": "Education",
    "website": "https://example.com/victim-2",
    "domains": [],
    "victim_tld": null,
    "publication_status": null,
    "data_size": null,
    "url": "https://example.com/victim-2"
  }
]
```

## GET · /darkweb/ransomware/victims/facets

Victim filter facets (countries, sectors, groups)

1 credit per call · scope `darkweb:read`

Distinct values for victim filter fields (countries, sectors, groups) with counts. For building filter dropdowns in customer integrations.

Returns: { countries, sectors, groups }: each is [{value, count}, ...]

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| days | query | integer | no | 365 | Lookback in days, up to 3650 (10 years). |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/victims/facets"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| countries | array | Countries on listings in the window, most frequent first. |
| countries[].value | string | The country, sector or group as stored on the listings. |
| countries[].count | integer | Listings with this value in the window. |
| sectors | array | Victim sectors on listings in the window, most frequent first. |
| sectors[].value | string | The country, sector or group as stored on the listings. |
| sectors[].count | integer | Listings with this value in the window. |
| groups | array | Ransomware groups with listings in the window, most frequent first. |
| groups[].value | string | The country, sector or group as stored on the listings. |
| groups[].count | integer | Listings with this value in the window. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "countries": [
    {
      "value": "US",
      "count": 681
    },
    {
      "value": "GB",
      "count": 103
    }
  ],
  "sectors": [
    {
      "value": "Not Found",
      "count": 341
    },
    {
      "value": "Manufacturing",
      "count": 197
    }
  ],
  "groups": [
    {
      "value": "n0n",
      "count": 377
    },
    {
      "value": "thegentlemen",
      "count": 129
    }
  ]
}
```

## GET · /entities/company/{name}/darkweb-profile

Leak-site sightings, clusters and articles for one company

3 credits per call · scope `darkweb:read`

Everything we hold on one company from the dark web: leak-site postings that name it, plus the incidents and articles that mention it.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| name | path | string | yes |  | Company name, URL-encoded. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/entities/company/{name}/darkweb-profile"
```

### Response fields

Leak-site rows are claims posted by ransomware groups, not confirmed breaches. On a free key, `leak_sites` and `articles` are limited to the last 7 days, the three lists are capped at 10 rows, and the paid-only leak-site fields are absent. Names are matched loosely after stripping company suffixes and punctuation.

| Field | Type | Meaning |
| --- | --- | --- |
| name | string | The name as requested |
| normalised | string | The name used for matching (lower case, suffixes and punctuation removed) |
| authed | boolean | Whether the paid-only fields were included |
| hero | object | Totals: total_articles, total_clusters, total_leak_sights, first_seen, last_seen, multi_claim, multi_claim_actors |
| leak_sites | array | Ransomware leak-site listings naming the company, newest first (up to 50) |
| leak_sites[].actor | string | Group that posted the listing |
| leak_sites[].category | string | Always ransomware_leak |
| leak_sites[].published_at | string or null | ISO-8601, when the listing was discovered |
| leak_sites[].first_seen_at | string or null | Same value as published_at |
| leak_sites[].country | string or null | Country on the listing |
| leak_sites[].industry | string or null | Sector on the listing |
| leak_sites[].victim_id | integer | Listing id |
| leak_sites[].victim_domain | string or null | Website on the listing. Paid only |
| leak_sites[].description | string or null | The group's post text. Paid only |
| leak_sites[].screenshot_url | string or null | Our screenshot of the post. Paid only |
| news_clusters | array | Clusters whose articles name the company (up to 25) |
| news_clusters[].cluster_id | string | Cluster UUID |
| news_clusters[].ai_title | string | Cluster title |
| news_clusters[].article_count | integer | Articles in the cluster |
| news_clusters[].threat_score | number or null | Cluster threat score |
| news_clusters[].date_range_latest | string or null | ISO-8601, newest article in the cluster |
| news_clusters[].og_image_url | string or null | Cluster image |
| news_clusters[].mentions | integer | Articles in the cluster that name the company |
| articles | array | Articles naming the company, newest first (up to 40): uuid, title, source, url, pub_date, og_image_url |
| related | object | Co-occurring entities, up to 10 each: actors, malware, cves, industries, each row value and count |
| timeline | array | Merged events, oldest first (newest 40): date, event, detail, source, source_url, kind |
| tier | string | "free" on a free key; left out otherwise |

### Example response

An example of the shape; ids, names and values are illustrative.

```
{
  "name": "Example Company 1",
  "normalised": "example company 1",
  "authed": true,
  "hero": {
    "multi_claim_actors": [],
    "multi_claim": false,
    "total_articles": 1,
    "total_clusters": 1,
    "total_leak_sights": 1,
    "first_seen": "2026-11-28T14:02:11+00:00",
    "last_seen": "2026-12-02T08:00:00+00:00"
  },
  "leak_sites": [
    {
      "actor": "qilin",
      "category": "ransomware_leak",
      "published_at": "2026-11-28T14:02:11+00:00",
      "first_seen_at": "2026-11-28T14:02:11+00:00",
      "country": "US",
      "industry": "Manufacturing",
      "victim_id": "0000000000000001",
      "victim_domain": "example.com",
      "description": "Example Company 1 is a manufacturer of industrial parts. Data will be published if contact is not made.",
      "screenshot_url": "https://threatcluster.lon1.digitaloceanspaces.com/darkweb-victim-shots/0000000000000001.png"
    }
  ],
  "news_clusters": [
    {
      "cluster_id": "00000000-0000-4000-8000-000000000002",
      "ai_title": "Example Company 1 confirms ransomware attack on production systems",
      "article_count": 3,
      "threat_score": 64,
      "date_range_latest": "2026-12-02T08:00:00+00:00",
      "og_image_url": "https://example.com/images/incident.jpg",
      "mentions": 3
    }
  ],
  "articles": [
    {
      "uuid": "00000000-0000-4000-8000-000000000003",
      "title": "Example Company 1 discloses cyber incident",
      "source": "Example Source",
      "url": "https://example.com/news/example-company-1-incident",
      "pub_date": "2026-12-01T12:00:00+00:00",
      "og_image_url": "https://example.com/images/incident.jpg"
    }
  ],
  "related": {
    "actors": [
      {
        "value": "Qilin",
        "count": 2
      }
    ],
    "malware": [],
    "cves": [],
    "industries": [
      {
        "value": "Manufacturing",
        "count": 1
      }
    ]
  },
  "timeline": [
    {
      "date": "2026-11-28T14:02:11+00:00",
      "event": "Leak-site listing by qilin",
      "detail": "Example Company 1 is a manufacturer of industrial parts. Data will be published if contact is not made.",
      "source": null,
      "source_url": null,
      "kind": "leak_site"
    },
    {
      "date": "2026-12-02T08:00:00+00:00",
      "event": "News cluster: Example Company 1 confirms ransomware attack on production systems",
      "detail": "3 sources",
      "source": "ThreatCluster",
      "source_url": "/cluster/example-company-1-confirms-ransomware-attack-on-production-systems-00000002",
      "kind": "cluster_active"
    }
  ]
}
```

## Ransomware watch alerts

Watch domains and company names in [Settings, Ransomware monitoring](https://threatcluster.io/settings/ransomware). New leak-site listings are checked every 15 minutes, and a match alerts once per watch and listing.

Delivery is an in-app alert, an email, a webhook call or any mix. Watches are on Growth (100) and Business (250 per workspace: your own and each managed customer).

### How names match

Domains match the listing's website, the domains we extract from the post and a domain written as the victim's name, including subdomains. Fuzzy look-alikes never alert.

Company names match after legal forms (Ltd, GmbH, Tbk) and punctuation are removed, or when the listing contains the full name.

### Webhook payload

JSON webhooks receive this body (version 1; fields are only ever added). Slack, Discord and Teams webhooks receive the message line and the link.

X-ThreatCluster-Event is ransomware.watch.matched. With a secret set, X-ThreatCluster-Signature is sha256= plus the HMAC-SHA256 of the raw body.

```
{
  "event": "ransomware.watch.matched",
  "version": 1,
  "id": "rwm_3f1c0b9e8d7a6c5b4a3f2e1d",
  "timestamp": "2026-11-19T09:15:02+00:00",
  "message": "acme.com matched a leak-site listing by akira: Acme Corp",
  "watch": { "id": 42, "kind": "domain", "value": "acme.com", "mssp_customer_id": null },
  "match": { "confidence": 10, "reason": "domain acme.com", "matched_on": "domain", "domain": "acme.com" },
  "victim": {
    "id": "c9fdabd0a0fb20c3", "name": "Acme Corp", "group": "akira",
    "discovered": "2026-11-19T08:51:00+00:00", "country": "US", "sector": "Manufacturing",
    "website": "acme.com", "domains": ["acme.com"],
    "url": "https://threatcluster.io/dark-web/victim/acme-corp-c9fdabd0a0fb20c3"
  },
  "group": { "name": "akira", "url": "https://threatcluster.io/dark-web/group/akira" }
}
```

 

| Field | Meaning |
| --- | --- |
| id | Stable per watch and listing; use it to dedupe on your side |
| match.confidence | 10 exact domain, 9 subdomain, 8 exact name, 6 the listing contains the full name |
| watch.mssp_customer_id | The managed customer the watch belongs to (Business), or null |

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

Free keys see listings at least 24 hours old; a listing posted this morning will not appear yet.

### What the data can miss

Only leak sites our collector reaches are covered, and a group can post, edit or remove a listing at any time.

## Standards and sources

- [RFC 2104, HMAC](https://www.rfc-editor.org/rfc/rfc2104)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

Does a listing mean the company was breached?
No. A listing is a claim made by a ransomware group on its leak site: we record what the group posted and when, and groups do post false or recycled claims.

Where does the data come from?
Our own collector reads the groups' leak sites over Tor and records each listing, with screenshots and images redacted before they are stored.

How do I poll for new listings?
Call GET /darkweb/ransomware/victims with since set to the newest discovered value you stored, or ingested_since set to your last poll time. Free keys see listings at least 24 hours old.

What does a victim record cost?
Lists cost 1 credit, keyword hits, trends and the company profile 3, the full victim record 10, and the bulk export 5.

## Related

[Sector ransomware watch script · →](https://threatcluster.io/build/sector-ransomware-watch) · [Check a supplier on leak sites · →](https://threatcluster.io/guides/check-supplier-ransomware-leak-site) · [Track ransomware leak sites · →](https://threatcluster.io/guides/track-ransomware-leak-sites) · [Ransomware monitoring guide · →](https://threatcluster.io/guides/ransomware-monitoring)

---
Canonical: https://threatcluster.io/about/api-reference/darkweb  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
