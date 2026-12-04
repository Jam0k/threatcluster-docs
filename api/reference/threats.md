# Threats endpoints

> Deduplicated, scored threat incidents with articles, entities, IOCs and STIX 2.1 export. 9 endpoints with parameters, response fields and credit costs.

Incident clusters: one deduplicated, scored record per story, with its articles, entities, IOCs and STIX export.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 4 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /breaking | 1 | threats:read |
| GET | /early-warning | 1 | threats:read |
| GET | /search | 5 | threats:read |
| GET | /threats | 1 | threats:read |
| GET | /d3fend/{d3fend_id} | 1 | threats:read |
| GET | /threats/{identifier} | 1 | threats:read |
| GET | /threats/{identifier}/attack-flow | 3 | threats:read |
| GET | /threats/{identifier}/iocs | 1 | iocs:read |
| GET | /threats/{identifier}/stix | 3 | threats:read |

## GET · /breaking

Breaking: stories independent sources piled onto within hours

1 credit per call · scope `threats:read`

Breaking clusters: stories that five or more independent sources picked up within three hours of the first report (ten within six), carrying a threat entity and passing an event check. Stamped once, at detection, a median of six hours after the earliest article; `breaking_at` is that moment and `breaking_reason` says why. Newest stamp first. Same shape and cost as a /threats call.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/breaking"
```

### Response fields

Same fields as GET /threats.

## GET · /early-warning

Early warning: single-source disclosures before the press covers them

1 credit per call · scope `threats:read`

Early-warning clusters: stories that currently rest on ONE trusted source (a researcher disclosure, a vendor advisory, a CERT notice, a Hacker News warning) and would otherwise wait for a second publisher before getting a page. `early_signal` is true while that is still the case; the cluster stays in this list after corroboration, since it started here.

Same shape and parameters as /threats, newest first. Costs the same as a /threats call.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/early-warning"
```

### Response fields

Same fields as GET /threats.

## GET · /search

Search clusters, entities and the dark web in one call

5 credits per call · scope `threats:read`

One query across the corpus. Case-insensitive substring match on cluster titles and summaries, entity names, and dark-web victims, groups, markets, breaches and underground sites. The same fan-out the site's search box uses.

Returns buckets: clusters (same shape as GET /threats, chain the short_id to /threats/{id}), entities (pass entity_type + entity_value to /entities/{type}/{value}), darkweb (typed hits: victim, group, market, breach, underground, underground_victim) and, on request, articles.

Results are most-recent first within each bucket.

Free keys: the window is fixed at 7 days and clusters are trimmed like /threats.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| q | query | string | no |  | Search term, at least 2 characters. |
| limit | query | integer | no | 10 | Hits per bucket, up to 20. Free keys get 10. |
| days | query | integer | no |  | Only hits dated within the last N days (clusters, articles and dark-web hits). No window by default; free keys are held to 7. |
| include_articles | query | boolean | no | false | Also return single articles whose title matches. Clusters are the main unit; articles are noisier. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/search"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| query | string | The query as searched, after whitespace normalisation and trimming to 200 characters. |
| clusters | array | Clusters in the same shape as GET /threats |
| entities | array | Entities whose name contains a searched term, exact and prefix matches ranked first. |
| entities[].entity_type | string | Entity type, such as malware, apt_group or cve. |
| entities[].entity_value | string | Entity name as stored; pass it with entity_type to /entities/{type}/{value}. |
| entities[].cluster_count | integer or null | Clusters that mention it. |
| entities[].article_count | integer or null | Articles that mention it. |
| entities[].last_seen | string or null | Not returned by /search (the stored value is the entity row's creation date, not its latest mention). |
| entities[].is_new | boolean or null | Not returned by /search (it was derived from the entity row's creation date). |
| darkweb | array | Leak-site hits: victims (newest first) and ransomware groups whose name matches. |
| darkweb[].type | string | victim \| group \| market \| breach \| underground \| underground_victim |
| darkweb[].name | string or null | Victim name as the group posted it (type victim) or the group name (type group). |
| darkweb[].id | integer or string or null | 16-char listing id for victim hits; pass it to GET /darkweb/ransomware/victim/{victim_id}. Absent on group hits. |
| darkweb[].date | string or null | Event date where the hit has one (victims, breaches, underground) |
| articles | array or null | Only present when include_articles=true |
| articles[].title | string or null | Headline of the article. |
| articles[].source | string or null | Publisher name. |
| articles[].url | string or null | Link to the article. |
| articles[].pub_date | string or null | Publish time, ISO 8601. |
| include_articles | boolean | Echo of the include_articles parameter. |
| limit | integer | Hits per bucket applied, after plan limits (free keys: at most 10). |
| days | integer or null | Window applied, when one was (free keys: always 7) |
| total | integer | Sum across the returned buckets |
| tier | string or null | Set to free on free-key responses only. |
| lookback_days | integer or null | Window a free key is held to (7); absent for paid keys. |
| terms_searched | array or null | Every term searched: the query plus any aliases, spacing variants, significant words or the near name in corrected_to. |
| indicator | object or null | Set when the query is an indicator (IP, hash, domain, email or URL): {value, type, seen, ...}. seen=false means neither the corpus nor the IOC feed has it. |
| did_you_mean | array or null | Near names (up to 5) offered when nothing matched the query. |
| corrected_to | string or null | Set when nothing matched the query and the results are for this near name instead |
| matched_stage | string or null | 'words' when the phrase matched nothing and the results come from its significant words |

## GET · /threats

List threat clusters

1 credit per call · scope `threats:read`

Incident clusters in a time window, trending or newest first, each with its threat score, summary and the entities it names. Free keys get the trimmed record and at most 10 rows.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| sort_by | query | string | no | trending | trending (the default ranking) or new (newest first). |
| keyword | query | string | no |  | Only clusters that mention this keyword. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |
| early_signal | query | integer | no | 0 | 1 to return only early-signal clusters: stories that still rest on one trusted source. Same as GET /early-warning without the corroborated ones. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| threats | array | Clusters matching the filters. Free keys get a trimmed record without the sub-scores and severity reasoning. |
| threats[].cluster_id | string | Cluster UUID. The last 8 characters are the short id the detail endpoints also accept. |
| threats[].title | string or null | Headline of the cluster's primary article. |
| threats[].ai_title | string or null | Headline written for the cluster as a whole from all its articles. |
| threats[].ai_summary | string or null | Summary of the story across its sources, with key points. |
| threats[].image_url | string or null | Lead image from the primary article, when it has one. |
| threats[].timeline | string or array or null | Dated events in the story, each {date, event, detail, source, source_url}, written from the cluster's articles. |
| threats[].article_count | integer or null | Articles in the cluster. |
| threats[].threat_score | number or null | 0 to 100. Weighted blend of four 0-100 assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical 10%, actionability 15%. Until the cluster is summarised it holds a provisional keyword-based score. |
| threats[].recency_score | number or null | Legacy field, no longer computed (0 on clusters scored since it was retired). Use date_range_latest for recency. |
| threats[].coverage_score | number or null | 0 to 100. How widely the story is covered: article count on a log scale (60%) and source diversity (40%). |
| threats[].severity_score | number or null | 0 to 100. How severe the threat is, assessed from the reporting. Carries 60% of threat_score. |
| threats[].sentiment_score | number or null | 0 to 100. How alarmed the reporting is. Carries 15% of threat_score. |
| threats[].geopolitical_score | number or null | 0 to 100. Geopolitical relevance (state actors, conflicts, sanctions). Carries 10% of threat_score. |
| threats[].actionability_score | number or null | 0 to 100. How much a defender can act on it now (patches, IOCs, detections). Carries 15% of threat_score. |
| threats[].severity_reason | string or null | One-line reason for the severity assessment. |
| threats[].early_signal | boolean or null | True while the story rests on one trusted source. Cleared when a second independent publisher covers it. |
| threats[].breaking_at | string or null | When the cluster met the breaking bar (5 independent sources within 3 hours of the first report, or 10 within 6). Null if it never did. |
| threats[].breaking_reason | string or null | Why the cluster was marked breaking, in words. |
| threats[].keywords | array or null | Keywords extracted from the cluster's articles. |
| threats[].sources | array or null | Names of the publishers in the cluster. |
| threats[].severity_indicators | array or null | Severity keywords found in the headline and keywords. |
| threats[].date_range_earliest | string or null | Publish time of the earliest article. |
| threats[].date_range_latest | string or null | Publish time of the newest article. |
| threats[].created_at | string or null | When the cluster was first formed. |
| threats[].updated_at | string or null | When the cluster last changed (new article, new summary or new score). |
| threats[].recent_article_count_12h | integer or null | Articles added in the last 12 hours. |
| threats[].recent_article_count_6h | integer or null | Articles added in the last 6 hours. |
| threats[].insights_count | integer or null | Analyst insights posted on the cluster. Paid keys only. |
| threats[].articles | array or null | Articles in the cluster, each {title, source, pub_date, url, is_primary, kind}. |
| threats[].entities | object or null | Entities named in the cluster, keyed by type (cve, malware, apt_group, company, country, industry and so on), each a list of values. |
| count | integer or null | Rows in this response. |
| total | integer or null | Rows matching the filters before paging, when known. |
| limit | integer or null | Page size applied (after plan limits). |
| offset | integer or null | Rows skipped. |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "threats": [
    {
      "cluster_id": "136f4be9-5d32-4ffd-831b-82472151987b",
      "title": "Critical Security Vulnerability In React Server Components",
      "ai_title": "React Server Components RCE Vulnerability CVE-2025-55182 Disclosed and Patched",
      "slug": "react-server-components-rce-vulnerability-cve-2025-55182-dis-2151987b",
      "ai_summary": "A critical unauthenticated remote code execution vulnerability, CVE-2025-55182, exists in React Server Components, reported by Lachlan Davidson on November 29 and rated CVSS 10.0. The flaw lies in how React decodes payloads sent to React Server Function endpoints. Vulnerable versions are 19.0, 19.1.0, 19.1.1, and…",
      "timeline": [
        {
          "date": "2025-11-29",
          "event": "Vulnerability reported to React",
          "detail": "Lachlan Davidson reported an unauthenticated RCE flaw in how React decodes Server Function payloads.",
          "source": "uk.react.dev",
          "source_url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components"
        },
        {
          "date": "2025-12-03",
          "event": "CVE-2025-55182 published",
          "detail": "The vulnerability was disclosed with a CVSS score of 10.0 and fixes released in 19.0.1, 19.1.2, and 19.2.1.",
          "source": "uk.react.dev",
          "source_url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components"
        },
        {
          "date": "2026-01-09",
          "event": "First public PoC released",
          "detail": "First public proof-of-concept code for CVE-2025-55182 appeared.",
          "source": "",
          "source_url": ""
        }
      ],
      "article_count": 1,
      "threat_score": 86.95771500000001,
      "early_signal": false,
      "keywords": [
        "vulnerability",
        "critical",
        "security",
        "react",
        "server",
        "components",
        "remote"
      ],
      "sources": [
        "Sploitus"
      ],
      "date_range_earliest": "2026-11-30T00:51:29+00:00",
      "date_range_latest": "2026-12-01T10:00:48.304084+00:00",
      "created_at": "2026-12-01T10:17:56.641260+00:00",
      "updated_at": "2026-12-01T10:20:20.425268+00:00",
      "recent_article_count_12h": 1,
      "recent_article_count_6h": 0,
      "ioc_count": 0,
      "articles": [
        {
          "title": "CVE-2025",
          "source": "Sploitus",
          "pub_date": "2026-11-30T00:51:29+00:00",
          "url": "https://sploitus.com/exploit?id=KITPLOIT:TOOLS-GITHUB-SIMANTCHAUDHARI-CVE-2025-55182&utm_source=rss&utm_medium=rss",
          "is_primary": false,
          "kind": "article"
        },
        {
          "title": "Critical Security Vulnerability In React Server Components",
          "source": "uk.react.dev",
          "pub_date": "2026-12-01T10:00:48.304084+00:00",
          "url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components",
          "is_primary": true,
          "kind": "cited"
        }
      ],
      "entities": {
        "attack_type": [
          "Remote Code Execution"
        ],
        "cve": [
          "CVE-2025-55182"
        ],
        "platform": [
          "React",
          "React Server Components",
          "React-server-dom-parcel",
          "React-server-dom-turbopack",
          "React-server-dom-webpack",
          "Rwsdk",
          "Waku"
        ],
        "tool": [
          "React2Shell Ultimate"
        ]
      }
    }
  ],
  "count": 1,
  "limit": 1,
  "offset": 0,
  "tier": "free",
  "lookback_days": 7
}
```

## GET · /d3fend/{d3fend_id}

D3FEND countermeasure detail

1 credit per call · scope `threats:read`

One MITRE D3FEND countermeasure: what it is and which attack techniques it counters.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| d3fend_id | path | string | yes |  | MITRE D3FEND technique id, starting D3- (for example D3-MFA). |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/d3fend/{d3fend_id}"
```

### Response fields

400 if the id does not start with D3-; 404 if the technique is unknown.

| Field | Type | Meaning |
| --- | --- | --- |
| d3fend_id | string | D3FEND technique id |
| label | string | Technique name |
| tactic | string | D3FEND tactic |
| definition | string | MITRE's definition |
| parent_id | string or null | Parent technique id |
| parent_label | string or null | Parent technique name |
| url | string | Technique page on d3fend.mitre.org |
| artifacts | array | Digital artefacts the technique acts on |
| artifacts[].label | string | Artefact name |
| artifacts[].relation | string | How the technique relates to it |
| synonyms | array | Other names |
| kb_article | string | MITRE knowledge-base text; empty if none |
| implementations | array | Implementations MITRE lists |
| references | array | MITRE references |
| weakness_count | integer | Weaknesses MITRE links to the technique |
| cached | boolean | Whether the answer came from our cache |

## GET · /threats/{identifier}

Threat cluster detail

1 credit per call · scope `threats:read`

One cluster by its UUID, its 8-character short id or its page slug, with its articles and entities. A free key gets 403 lookback_exceeded for a cluster older than 7 days.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| cluster_id | string | Cluster UUID. The last 8 characters are the short id the detail endpoints also accept. |
| title | string or null | Headline of the cluster's primary article. |
| ai_title | string or null | Headline written for the cluster as a whole from all its articles. |
| ai_summary | string or null | Summary of the story across its sources, with key points. |
| image_url | string or null | Lead image from the primary article, when it has one. |
| timeline | string or array or null | Dated events in the story, each {date, event, detail, source, source_url}, written from the cluster's articles. |
| article_count | integer or null | Articles in the cluster. |
| threat_score | number or null | 0 to 100. Weighted blend of four 0-100 assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical 10%, actionability 15%. Until the cluster is summarised it holds a provisional keyword-based score. |
| recency_score | number or null | Legacy field, no longer computed (0 on clusters scored since it was retired). Use date_range_latest for recency. |
| coverage_score | number or null | 0 to 100. How widely the story is covered: article count on a log scale (60%) and source diversity (40%). |
| severity_score | number or null | 0 to 100. How severe the threat is, assessed from the reporting. Carries 60% of threat_score. |
| sentiment_score | number or null | 0 to 100. How alarmed the reporting is. Carries 15% of threat_score. |
| geopolitical_score | number or null | 0 to 100. Geopolitical relevance (state actors, conflicts, sanctions). Carries 10% of threat_score. |
| actionability_score | number or null | 0 to 100. How much a defender can act on it now (patches, IOCs, detections). Carries 15% of threat_score. |
| severity_reason | string or null | One-line reason for the severity assessment. |
| early_signal | boolean or null | True while the story rests on one trusted source. Cleared when a second independent publisher covers it. |
| breaking_at | string or null | When the cluster met the breaking bar (5 independent sources within 3 hours of the first report, or 10 within 6). Null if it never did. |
| breaking_reason | string or null | Why the cluster was marked breaking, in words. |
| keywords | array or null | Keywords extracted from the cluster's articles. |
| sources | array or null | Names of the publishers in the cluster. |
| severity_indicators | array or null | Severity keywords found in the headline and keywords. |
| date_range_earliest | string or null | Publish time of the earliest article. |
| date_range_latest | string or null | Publish time of the newest article. |
| created_at | string or null | When the cluster was first formed. |
| updated_at | string or null | When the cluster last changed (new article, new summary or new score). |
| recent_article_count_12h | integer or null | Articles added in the last 12 hours. |
| recent_article_count_6h | integer or null | Articles added in the last 6 hours. |
| insights_count | integer or null | Analyst insights posted on the cluster. Paid keys only. |
| articles | array or null | Articles in the cluster, each {title, source, pub_date, url, is_primary, kind}. |
| entities | object or null | Entities named in the cluster, keyed by type (cve, malware, apt_group, company, country, industry and so on), each a list of values. |

### Example response

Real data as served on 4 December 2026, trimmed for length.

```
{
  "cluster_id": "4a0ddf13-152b-4c5e-82f7-0b604cb63a79",
  "title": "GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth ...",
  "ai_title": "GreedyRat botnet hijacks Android TV boxes to resell their bandwidth",
  "ai_summary": "XLab, the threat research team of QiAnXin, reports that the GreedyRat botnet has run for at least four years, infecting cheap Android TV boxes and selling their owners' internet bandwidth through legitimate bandwidth-sharing platforms such as Pawns.app, Honeygain, and Repocket...",
  "timeline": [
    {
      "date": "2022-11-01",
      "event": "C2 domain iot.pansy[.]pw begins resolving",
      "detail": "XLab's passive DNS data shows the control domain resolving from November 2022, the basis for its estimate of at least four years of activity.",
      "source": "blog.xlab.qianxin.com",
      "source_url": "https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/"
    },
    {
      "date": "2023-08-01",
      "event": "Earliest known GreedyRat samples",
      "detail": "The earliest in-the-wild samples XLab has found date to August 2023.",
      "source": "Cyberinsider",
      "source_url": "https://cyberinsider.com/greedyrat-android-tv-box-botnet/"
    }
  ],
  "article_count": 7,
  "threat_score": 62.784965,
  "recency_score": 0,
  "coverage_score": 63.11,
  "severity_score": 69.366,
  "sentiment_score": 65.27250000000001,
  "geopolitical_score": 9.726500000000001,
  "actionability_score": 69.3456,
  "severity_reason": "A large residential-proxy botnet with DDoS and app-control capability, but the main operator control was temporarily disrupted and no direct data theft or destructive activity is reported.",
  "early_signal": false,
  "keywords": [
    "greedyrat",
    "botnet"
  ],
  "sources": [
    "Thehackernews",
    "Cyberinsider"
  ],
  "severity_indicators": [
    "ot",
    "botnet"
  ],
  "date_range_earliest": "2026-11-30T15:39:17+00:00",
  "date_range_latest": "2026-11-30T16:47:14+00:00",
  "created_at": "2026-11-30T18:24:00.752833+00:00",
  "updated_at": "2026-12-02T08:50:52.576314+00:00",
  "articles": [
    {
      "uuid": "d5dee80b-d2cb-011d-4ed1-0f747be47239",
      "title": "GreedyRat botnet hijacks Android TV boxes to sell home internet bandwidth",
      "content": "<p>A botnet called GreedyRat hijacks Android TV boxes and sells access to their owners’ internet connections without consent.</p>\n<p>Researchers counted more than 450,000 active nodes in a single bandwidth-sharing account on September 28, with 97.9% using residential IP addres...",
      "source": "Cyberinsider",
      "pub_date": "2026-11-30T15:39:17+00:00",
      "url": "https://cyberinsider.com/greedyrat-android-tv-box-botnet/",
      "author": "",
      "og_image_url": "https://cyberinsider.com/wp-content/uploads/2026/11/GreedyRat-botnet-hijacks-Android-TV-boxes-to-sell-home-internet-bandwidth.jpg",
      "is_reference_only": false,
      "link_source_article_uuid": null,
      "link_source_title": null,
      "link_source_name": null,
      "similarity_score": 0.8830812573432922,
      "is_primary": false,
      "kind": "article"
    },
    {
      "uuid": "24ad1203-c1ce-41b2-3d0b-ec77918474df",
      "title": "GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth ...",
      "content": "<p>A botnet called GreedyRat has spent years hijacking cheap Android TV boxes and selling their owners' internet bandwidth, XLab , the threat research team of Chinese cybersecurity company QiAnXin, said today.</p>\n<p>A typical infected box quietly runs 6 to 8 bandwidth-sharing...",
      "source": "Thehackernews",
      "pub_date": "2026-11-30T16:47:14+00:00",
      "url": "https://thehackernews.com/2026/11/greedyrat-botnet-turns-hijacked-android.html",
      "author": "",
      "og_image_url": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhuA97ApO38qgDS4eWumWTXoYFsY00GsioSdgwVmSmO9FIFfkbp1ttRVeUq18cogESoje8nK7WwlsRUS2aSNXxq8joaDOpeFObaN3YlZBm86aafqN5gPrylT_11tx08mjpVSaOLNzfv2qCItsqXQ9Ri_V2S6hFU2jxkvSezS1dLIsjxQUMcHm6fQnUR2_A/s1700-nu-rw-lo-l85-e365/andr...",
      "is_reference_only": false,
      "link_source_article_uuid": null,
      "link_source_title": null,
      "link_source_name": null,
      "similarity_score": 0.8830812573432922,
      "is_primary": true,
      "kind": "article"
    }
  ],
  "entities": {
    "attack_type": [
      "Botnet",
      "DDoS"
    ],
    "company": [
      "Honeygain",
      "QiAnXin"
    ],
    "tool": [
      "Repocket",
      "Android Debug Bridge"
    ],
    "country": [
      "Brazil"
    ],
    "domain": [
      "aibigdatausa.com",
      "nas-lh.com"
    ],
    "malware": [
      "GreedyRat",
      "Kimwolf"
    ],
    "md5": [
      "1db2b8ba7460b55ebea8920d2814b7bf",
      "45ee3caf8a79f326e2f5f76c0f5281bb"
    ],
    "mitre_attack": [
      "T1071 - Application Layer Protocol"
    ],
    "platform": [
      "Android"
    ]
  },
  "enhanced_summary": "**Impact**\nGreedyRat has compromised a large population of cheap Android TV boxes, with XLab reporting more than 100,000 daily active nodes and one account showing over 450,000 active nodes worldwide on September 28, 97.9% on residential IP addresses. The operator reportedly e...",
  "slug": "greedyrat-botnet-hijacks-android-tv-boxes-to-resell-home-ban-4cb63a79",
  "credibility_score": 0,
  "exploitation": "active_exploitation",
  "source_confidence": "medium",
  "source_confidence_reason": "Multiple outlets report the same XLab research, but all trace back to a single original report by one firm, with no independent confirmation.",
  "faq": [
    {
      "a": "Models named by XLab include T95MAX, T95N, MXQ PRO, A95X F3, and HK1 RBOX, plus HY320 projectors running TXCZ firmware. A model match alone does not confirm infection; XLab also cites matching MAC prefixes and unexplained freezing as warning signs.",
      "q": "Am I affected if I own a cheap Android TV box?"
    },
    {
      "a": "No. The takeover temporarily disrupted operator control, but XLab warns the operators could regain access by pushing new malware through the firmware update channel.",
      "q": "Did the domain takeover remove the malware?"
    }
  ],
  "ai_prompts": [
    "Extract the IOCs",
    "Check my Android TV box"
  ],
  "summary_generated_at": "2026-12-01T13:52:36.999349Z",
  "entity_metadata": {
    "domain:aibigdatausa.com": {
      "confidence": "high",
      "reason": "Core GreedyRat infrastructure domain (s.aibigdatausa.com serves C2/config manifests), registered by the botnet operators and later taken over by researchers"
    },
    "domain:nas-lh.com": {
      "confidence": "medium",
      "reason": "Operator-run Android box sales/product site used to pre-install GreedyRat; attacker-operated storefront"
    },
    "domain:oss.aibigdatausa.com": {
      "confidence": "medium",
      "reason": "Listed in GreedyRat botnet IOC list as attacker domain used for C2 infrastructure"
    },
    "md5:1db2b8ba7460b55ebea8920d2814b7bf": {
      "confidence": "high",
      "reason": "GreedyRat malware sample hash listed in the IOC list for the botnet"
    },
    "md5:45ee3caf8a79f326e2f5f76c0f5281bb": {
      "confidence": "high",
      "reason": "Downloader malware MD5 listed in the defender IOC list for GreedyRat"
    }
  },
  "insights": []
}
```

## GET · /threats/{identifier}/attack-flow

Stored attack flow (CTID Attack Flow) for a cluster

3 credits per call · scope `threats:read`

The stored attack flow for an incident, in the CTID Attack Flow format: the attacker's steps in order, mapped to MITRE ATT&CK. Returns 404 when none has been built.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/attack-flow"
```

### Response fields

Starter and up. Read-only: returns a stored flow, or 404 with error `not_generated` if none has been generated yet. `stix` is null for older flows.

| Field | Type | Meaning |
| --- | --- | --- |
| cluster_id | string | Cluster UUID |
| flow | object | The attack flow |
| flow.nodes | array | Steps in the flow |
| flow.edges | array | Links between steps |
| flow.notes | string or null | Notes on the flow |
| flow.confidence | string or null | Confidence in the flow |
| stix | object or null | The flow as a STIX bundle (CTID Attack Flow), when stored |
| source_article_uuid | string | Article the flow was built from, when stored |
| source_title | string | Title of that article, when stored |
| source_url | string | URL of that article, when stored |
| source_name | string | Publisher of that article, when stored |
| confidence | string | Confidence of the generation, when stored |
| model | string | Model that generated the flow, when stored |
| generated_at | string | When the flow was generated, when stored |

## GET · /threats/{identifier}/iocs

Threat cluster IOCs

1 credit per call · scope `iocs:read`

The indicators named in one cluster's reporting, as JSON, CSV or plain text.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |
| types | query | string | no | all | Comma-separated: ip, domain, url, hash or all. |
| format | query | string | no | json | json, csv or txt. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/iocs"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| iocs | array | Each entry: {type, value, confidence, reason, ...} |
| count | integer | IOCs in this response. |
| cluster_id | string | Cluster UUID the IOCs belong to. |

### Example response

Real data as served on 4 December 2026, trimmed for length.

```
{
  "iocs": [
    {
      "type": "domain",
      "value": "aibigdatausa.com",
      "confidence": "high",
      "reason": "Core GreedyRat infrastructure domain (s.aibigdatausa.com serves C2/config manifests), registered by the botnet operators and later taken over by researchers"
    },
    {
      "type": "domain",
      "value": "nas-lh.com",
      "confidence": "medium",
      "reason": "Operator-run Android box sales/product site used to pre-install GreedyRat; attacker-operated storefront"
    }
  ],
  "count": 5,
  "cluster_id": "4cb63a79"
}
```

## GET · /threats/{identifier}/stix

Threat cluster as STIX 2.1 bundle

3 credits per call · scope `threats:read`

Export threat cluster to STIX 2.1 format.

Returns STIX 2.1 bundle with threat actors, malware, attack patterns, and indicators.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |
| tlp | query | string | no | white | TLP marking on the bundle: white, green, amber or red. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/stix"
```

### Response fields

Returns a STIX 2.1 bundle as a file (application/json, Content-Disposition attachment). Only high- and medium-confidence indicators are included. The `tlp` marking is applied through `object_marking_refs`. 501 if STIX export is unavailable on the server.

| Field | Type | Meaning |
| --- | --- | --- |
| type | string | Always "bundle" |
| id | string | Bundle id (bundle--<uuid>) |
| objects | array | STIX objects: identity (ThreatCluster), threat-actor, malware, attack-pattern, vulnerability, tool, campaign, indicator, report (the cluster) and relationship |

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

A free key asking for a cluster older than 7 days gets 403 lookback_exceeded, not a 404. Check the cluster date, or use Starter for 90 days.

time_filter and since narrow by story date; a story that changed after you first saw it is only caught by ingested_since.

### What the data can miss

A cluster forms when sources cover a story, so an incident nobody reports is not here. threat_score is an assessment made from the reporting, not a measurement of impact.

## Standards and sources

- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html)
- [FIRST Traffic Light Protocol](https://www.first.org/tlp/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [MITRE D3FEND](https://d3fend.mitre.org/)
- [Attack Flow (Center for Threat-Informed Defense)](https://center-for-threat-informed-defense.github.io/attack-flow/)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What is a cluster?
One story, deduplicated across every source that covered it: its articles, a summary, a timeline, the entities and IOCs named, and a threat score. A cluster id is a UUID; the last 8 characters are the short id the detail endpoints also accept.

How do I poll only new stories?
Pass since (or ingested_since, where the endpoint has it) set to the newest timestamp you stored last run. You pay for one call, not for re-reading the whole window, and ingested_since also catches rows that changed after you first saw them.

Which endpoint should I use: /threats, /breaking or /early-warning?
/threats lists everything in a window; /breaking only stories that five or more independent sources picked up within three hours (ten within six); /early-warning stories that started on one trusted source, before others covered them. All three return the same shape and cost 1 credit.

What does a free key get?
Free keys cover the last 7 days, with at most 10 rows a list and trimmed records; an older record returns 403 lookback_exceeded. Starter has 90 days of history, Growth and Business the full archive.

How is threat_score worked out?
It is a 0 to 100 blend of four assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical relevance 10% and actionability 15%. Free keys get the score; paid keys also get the four parts and the severity reason.

## Related

[Early-warning report · how far ahead of the press breaking and early-signal clusters land, month by month · →](https://threatcluster.io/reports/early-warning) · [STIX and TAXII feed guide · incidents and indicators in STIX 2.1 · →](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed) · [SIEM IOC enrichment script · IOC context for SIEM alerts · →](https://threatcluster.io/build/siem-ioc-enrichment) · [How the analysis works · what is generated, from what, and the checks a page passes · →](https://threatcluster.io/about/how-analysis-works)

---
Canonical: https://threatcluster.io/about/api-reference/threats  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
