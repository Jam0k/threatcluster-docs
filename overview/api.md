# Threat intelligence API

> Search threat incidents, CVEs, threat actors, IOCs and ransomware leak-site victims over REST. Free key with 100 credits a day, no card. OpenAPI spec.

Ransomware leak-site listings, incidents, CVEs and IOCs over REST. Free key, 100 credits a day.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last verified against the live API 19 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [Run in Postman](https://app.getpostman.com/run-collection/57999126-cb27a859-ce4c-4003-8fc2-c1365fae1c1d?entityId=57999126-cb27a859-ce4c-4003-8fc2-c1365fae1c1d&entityType=collection&workspaceId=8f0015e6-098c-4279-83df-ff5428c53693)

## Quick start

### Create a key

[Settings → API → Generate API key](https://threatcluster.io/settings/api). It is shown once.

```
export TC_KEY=tc_live_...
```

### Send it in the X-API-Key header

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/search?q=lockbit"
```

### Read the response

Every response says what it cost and what is left today.

```
HTTP/1.1 200
X-Request-Cost: 5
X-RateLimit-Remaining: 95

{
  "query": "lockbit",
  "clusters": [ { "ai_title": "…", "threat_score": 78.5 } ],
  "entities": [ { "entity_value": "LockBit", "cluster_count": 212 } ],
  "darkweb":  [ { "type": "victim", "date": "2026-09-01" } ]
}
```

 [Get started](https://threatcluster.io/get-started) walks you through the first call in your own stack.

## Leak-site monitoring

Check whether your company or a supplier is listed on a ransomware leak site.

| You want | Call | Cost | Plan |
| --- | --- | --- | --- |
| New listings, newest first | GET /darkweb/ransomware/victims?days=7 | 1 | Every plan |
| A check of names you choose | GET /darkweb/keyword-hits?keywords= | 3 | Starter |
| The full archive as a file | GET /darkweb/ransomware/victims/export | 5 + 1 per 100 rows | Growth |
| One group's profile and victims | GET /darkweb/ransomware/group/{name} | 1 | Every plan |

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/darkweb/ransomware/victims?days=7"
```

 A free key gets listings 72 hours after we see them. Paid plans get them in real time.

You can skip the code. Starter watches your own company and alerts you. Growth watches 100 companies. Set it up in [Settings](https://threatcluster.io/settings/ransomware).

## Try it

Runs on your key when you are signed in, and a demo key when you are not.

**Run it here****Demo key** · threats only
Demo key, 20 calls a day. Get a free key for 100 credits a day and every endpoint. [Get a free key](https://threatcluster.io/auth/login?signup=1)
Try one:

Send a request to see the response, its cost and what is left of today's budget.

## Endpoints

The most used calls. Costs are in credits. Empty results are free.

| You want | Call | Cost |
| --- | --- | --- |
| Ransomware victims | GET /darkweb/ransomware/victims | 1 |
| Everything about a name | GET /search?q= | 5 |
| What is trending | GET /threats?time_filter=24h | 1 |
| One incident, its IOCs, as STIX | GET /threats/{id} · /iocs · /stix | 1 · 1 · 3 |
| A blocklist | GET /iocs/feed | 3 |
| An actor, malware family or CVE | GET /entities/{type}/{value} | 1 |
| Exploited CVEs | GET /vulnerabilities | 1 |
| Only what is new since your last poll | GET /threats?since= | 1 |
| Alerts when your vendors are named | /alert-rules · /webhooks | 1, Starter |
| Credits left | GET /me | 0 |

All 90+ endpoints are in the [API reference](https://threatcluster.io/about/api-reference).

## Limits

| Plan | Credits a day | Requests a minute | History |
| --- | --- | --- | --- |
| Free | 100 | 30 | 7 days |
| Starter, $19 | 1,000 | 120 | 90 days |
| Growth, $59 | 5,000 | 240 | All |
| Business, from $199 | 10,000 + 10,000 per customer | 600 | All |

Plans with a larger daily allowance are on the [pricing page](https://threatcluster.io/pricing).

## Errors

| Status | Meaning | Fix |
| --- | --- | --- |
| 401 | Missing or wrong key | Check the X-API-Key header |
| 403 | Missing scope, or older than your plan allows | Generate a new key after upgrading |
| 429 | Out of credits or too fast | Wait for Retry-After, or move to a larger plan |

## Formats and clients

JSON everywhere. STIX 2.1 per incident, CSV and text on the IOC endpoints, and MISP and RSS on the [free feeds](https://threatcluster.io/feeds).

Python client from the GitHub repo

```
from tc_api import ThreatCluster
tc = ThreatCluster()  # reads TC_KEY
for t in tc.threats(time_filter="24h", limit=10):
    print(t["threat_score"], t["ai_title"])
```

 [GitHub repo](https://github.com/Jam0k/Cyber-Threat-Intelligence-API) · [Integrations](https://threatcluster.io/integrations) · [tc CLI](https://threatcluster.io/cli) · [Guides](https://threatcluster.io/guides)

## FAQ

Is the API free?
Yes. Every account gets a read-only key with 100 credits a day and the last 7 days of data. No card.

What does a free key leave out?
Anything older than 7 days, the full summaries and article excerpts on a cluster, and the feeds and alerts. Lists stop at 10 rows.

Is there an OpenAPI spec?
Yes, at /api/public/v1/openapi.json, with Swagger UI at /api/public/v1/docs and a Postman collection.

Can I redistribute the data?
Use it in your own tools and for non-commercial defense with attribution. Reselling it or passing it to your customers needs a license.

---
Canonical: https://threatcluster.io/api  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
