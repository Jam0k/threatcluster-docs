# Elastic Security threat intelligence feed

> Ingest the ThreatCluster IOC feed as STIX 2.1 with the Elastic Custom Threat Intelligence integration and alert on matches. Start with a free key.

Load ThreatCluster's STIX 2.1 feed with the Custom Threat Intelligence integration and alert on matches.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Integration docs](https://www.elastic.co/docs/reference/integrations/ti_custom) · [TAXII instead](https://threatcluster.io/integrations/taxii)

## What do I need?

| Key needed | Any plan. A free key gets a 10-indicator sample per pull; the full feed is Starter and up. |
| --- | --- |
| Cost | Each pull costs 3 credits. Hourly polling is 72 credits a day, inside the free 100. |
| Integration | Custom Threat Intelligence, REST API input |
| Minimum versions | Kibana 8.19.16 or 9.3.5, per the integration reference |

- An API key from **Settings → API**, sent in an `X-API-Key` header
- A Fleet-managed Elastic Agent
- Elastic Security, if you want the indicator match rules

## How do I set it up?

### 1. Add the integration

In Kibana, open Integrations, find **Custom Threat Intelligence** and add it to an agent policy.

### 2. Point the REST API input at the feed

```
URL:      https://threatcluster.io/api/public/v1/iocs/feed?format=stix&hours=24
Method:   GET
Header:   X-API-Key: YOUR_KEY
Interval: 1h
```

 The response is a STIX 2.1 bundle with one `indicator` per IOC in `objects`. If your version expects bare objects, unwrap `objects` with the CEL option.

### 3. Confirm ingestion

Events land in the `logs-ti_custom.indicator` data stream. Active indicators sit behind the `logs-ti_custom_latest.indicator` alias.

| ECS field | From STIX |
| --- | --- |
| threat.indicator.type | Indicator type |
| threat.indicator.confidence | Confidence |
| threat.indicator.description | The reason it was flagged |
| threat.indicator.url.original | URL patterns |
| threat.indicator.file.hash.* | Hash patterns |

### 4. Turn on detection

On the Security Rules page, enable the prebuilt rules such as Threat Intel IP Address Indicator Match. Or build a custom indicator match rule on `logs-ti_custom_latest.indicator`.

Elastic matches against indicators ingested in the last 30 days.

## Worked example

Test your key with the JSON feed before you configure the agent.

```
GET https://threatcluster.io/api/public/v1/iocs/feed?format=json
X-API-Key: YOUR_KEY

{
  "iocs": [
    {
      "type": "domain",
      "value": "acrobatreaderonline.com",
      "confidence": "high",
      "reason": "Used as a malicious site impersonating Adobe Acrobat Reader."
    },
    {
      "type": "domain",
      "value": "bookcheckarrival-gueststayhotel.com",
      "confidence": "high",
      "reason": "Indicates attacker-controlled phishing domain targeting hotel reservations."
    }
  ],
  "count": 629,
  "confidence_filter": "confirmed",
  "hours": 720
}
```

 A real response from a paid key, trimmed. A free key returns at most 10 indicators and clamps `hours` to 168.

With `format=stix` a domain becomes a `[domain-name:value = '...']` pattern and a hash `[file:hashes.'SHA-256' = '...']`. The reason goes in `description` and confidence maps to the STIX 0 to 100 scale.

| Parameter | Values |
| --- | --- |
| types | all, ip, domain, hash |
| confidence | Default confirmed, which leaves out false positives and unreviewed IOCs |

## What does it cost?

| Each pull | 3 credits for /iocs/feed or /iocs/export. Empty pulls are refunded. |
| --- | --- |
| Hourly polling | 24 pulls a day, 72 credits |
| Free key | 100 credits a day, 30 requests a minute, 7 days of lookback (hours above 168 is clamped) |
| Free feed | The 10 newest high-confidence indicators from the last 7 days per pull |
| Full feed | Starter and up, see pricing |

Endpoint reference: [API reference](https://threatcluster.io/about/api-reference) and the [OpenAPI document](https://threatcluster.io/api/public/v1/docs). Output formats: [formats](https://threatcluster.io/formats).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Elastic docs: Custom Threat Intelligence integration](https://www.elastic.co/docs/reference/integrations/ti_custom)
- [Elastic docs: create a detection rule](https://www.elastic.co/docs/solutions/security/detect-and-alert/create-detection-rule)
- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)

## FAQ

Which Elastic versions does this need?
The Custom Threat Intelligence integration reference lists Kibana 8.19.16 or 9.3.5 as the minimum versions.

What if the integration expects bare STIX objects?
Use its CEL option to unwrap the objects array of the bundle. The integration reference covers both.

REST feed or TAXII?
On a paid plan the integration's TAXII input can point straight at our TAXII server. The REST feed works on any plan.

How far back does Elastic match?
Elastic matches against threat intelligence ingested during the last 30 days.

## Related

[SIEM IOC enrichment script · →](https://threatcluster.io/build/siem-ioc-enrichment) · [TAXII 2.1 guide · →](https://threatcluster.io/integrations/taxii)

---
Canonical: https://threatcluster.io/integrations/elastic  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
