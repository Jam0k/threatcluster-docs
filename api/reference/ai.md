# Ask AI endpoints

> Ask cited questions about one incident or the whole corpus over the API. Starter and up. 2 endpoints with parameters, response fields and credit costs.

Cited answers about one incident or across the corpus. Starter and up.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 6 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| POST | /ask | 50 | ai:read |
| POST | /threats/{identifier}/ask | 25 | ai:read |

## POST · /ask

Ask AI across the whole corpus

50 credits per call · scope `ai:read`

One question across every incident, indicator, entity and leak-site record, answered with citations. 50 credits.

The context is assembled by searching the corpus for the question, inlining the matching clusters' reporting and enriching the CVEs and actors it finds. Pass `history` for a follow-up turn. Model failures refund the credits.

### Request body · AskCorpusRequest

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| query | string | yes | The question, 2 to 500 characters. |
| history | array or null | no | Prior turns as [{role: user\|assistant, content}], up to 20 |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X POST \
  -H "Content-Type: application/json" -d '{"query":"value"}' \
  "https://threatcluster.io/api/public/v1/ask"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| answer | string | Markdown, with inline citation tags like [A1] that map to sources |
| sources | array | Citation tags → article/cluster they point at |
| references | any | Clusters and articles the answer drew on: {clusters: [...], articles: [...]} |
| context_used | object | What the answer was built from, such as the cluster id and title, or the corpus search and tool calls behind it. |
| cost | integer | Credits charged for this call |
| cached | boolean | True when the answer came from the one-hour cache of an identical threat ask; always false for /ask. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "answer": "Searched the last 30 days. Lazarus Group activity in the corpus:\n\n- **PHP server campaign (14–15 Nov):** Lazarus reportedly targeted 30 South Korean servers. This was part of a larger operation covering 581 servers in 10 countries. It exploited two PHP remote code execution fl...",
  "sources": [
    {
      "tag": "E1",
      "kind": "entity",
      "label": "Lazarus Group (apt_group)",
      "url": "https://threatcluster.io/entities/apt-group/Lazarus%20Group"
    },
    {
      "tag": "L1",
      "kind": "cluster",
      "label": "Lazarus Group Targets 30 South Korean Servers Using PHP Vulnerabilities",
      "url": "https://threatcluster.io/cluster/e4e2245c",
      "date": "2026-11-14"
    }
  ],
  "references": {
    "clusters": [],
    "articles": []
  },
  "context_used": {
    "engine": "agent",
    "model": "claude-sonnet-5-5",
    "rounds": 2,
    "tool_calls": [
      {
        "tool": "lookup_entity",
        "args": {
          "name": "Lazarus Group",
          "entity_type": "apt_group"
        }
      },
      {
        "tool": "search_clusters",
        "args": {
          "query": "Lazarus Group",
          "days": 30,
          "limit": 8
        }
      }
    ],
    "clusters_matched": 8,
    "clusters_used": [
      {
        "cluster_id": "b3ef5e56-175b-45da-b302-97d3e4e2245c",
        "title": "Lazarus Group Targets 30 South Korean Servers Using PHP Vulnerabilities",
        "date": "2026-11-14"
      },
      {
        "cluster_id": "ad06fea0-7c10-4ecd-8246-45645cd31f80",
        "title": "North Korean Cyberattacks Exploit Job Platforms and Supply Chains in 2026",
        "date": "2026-11-20"
      }
    ],
    "victims_listed": 0
  },
  "cost": 50,
  "cached": false
}
```

## POST · /threats/{identifier}/ask

Ask AI about one incident

25 credits per call · scope `ai:read`

A grounded, cited answer about one cluster. 25 credits.

`action` picks a canned analysis (executive_summary, extract_iocs, threat_actor, related_campaigns, vulnerability, recommended_actions) or `custom` with your own `question`. The context is the cluster's own reporting: article bodies, sub-articles, IOCs, enriched CVEs and actors, related clusters. Answers cite sources with inline tags that map to `sources`. Identical canned asks are cached for an hour and cost the same either way; model failures refund the credits.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request body · AskThreatRequest

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| action | string | no | executive_summary · extract_iocs · threat_actor · related_campaigns · vulnerability · recommended_actions · custom |
| question | string or null | no | Required when action is custom |

### Request

```
curl -H "X-API-Key: $TC_KEY" -X POST \
  -H "Content-Type: application/json" -d '{}' \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/ask"
```

### Response fields

Same fields as POST /ask.

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "answer": "# What a defender should do first\n\nGreedyRat is a botnet on cheap Android TV boxes, so the first steps are about **finding the devices and cutting their network access**. The domain takeover did not clean the boxes [A4, A5].\n\n## 1. Find affected devices (first)\n\n- **Inventory ...",
  "sources": [
    {
      "tag": "A1",
      "kind": "article",
      "label": "GreedyRat botnet hijacks Android TV boxes to sell home internet bandwidth",
      "url": "https://cyberinsider.com/greedyrat-android-tv-box-botnet/",
      "meta": {
        "source": "Cyberinsider",
        "pub_date": "2026-11-30",
        "uuid": "d5dee80b-d2cb-011d-4ed1-0f747be47239"
      }
    },
    {
      "tag": "A2",
      "kind": "article",
      "label": "GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth ...",
      "url": "https://thehackernews.com/2026/11/greedyrat-botnet-turns-hijacked-android.html",
      "meta": {
        "source": "Thehackernews",
        "pub_date": "2026-11-30",
        "uuid": "24ad1203-c1ce-41b2-3d0b-ec77918474df"
      }
    }
  ],
  "references": {
    "clusters": [
      {
        "id": "4a0ddf13-152b-4c5e-82f7-0b604cb63a79",
        "title": "GreedyRat botnet hijacks Android TV boxes to resell their bandwidth",
        "threat_score": 62.784965
      }
    ],
    "entities": []
  },
  "context_used": {
    "cluster_id": "4a0ddf13-152b-4c5e-82f7-0b604cb63a79",
    "cluster_title": "GreedyRat botnet hijacks Android TV boxes to resell their bandwidth",
    "primary_articles_used": 7,
    "sub_articles_used": 3,
    "cves_enriched": 0,
    "actors_enriched": 0,
    "related_clusters": 3,
    "sources_count": 13
  },
  "cost": 25,
  "cached": true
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

Answers come only from ThreatCluster records, so they miss anything not yet clustered.

## Standards and sources

- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What are answers based on?
Only on ThreatCluster's own records: for one cluster, its articles, IOCs, CVEs and related clusters; across the corpus, the clusters and articles retrieved for the question. Answers cite their sources with tags that map to the sources list.

Can an answer be wrong?
Yes. Answers are written by a language model from the cited records and can miss or misread something. Check the cited sources before acting on a claim.

What does it cost?
POST /threats/{identifier}/ask costs 25 credits and POST /ask 50, refunded if the model fails. Ask AI needs the ai:read scope, on Starter and up.

## Related

[Give your AI agent threat intelligence · →](https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence) · [Claude integration · →](https://threatcluster.io/integrations/claude) · [How the analysis works · what is generated, from what, and the checks a page passes · →](https://threatcluster.io/about/how-analysis-works)

---
Canonical: https://threatcluster.io/about/api-reference/ai  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
