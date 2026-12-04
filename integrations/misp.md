# MISP threat intelligence feed

> Add ThreatCluster to MISP as a feed: one event per incident, indicators as attributes, actors and CVEs as tags. Free CSV feed on any plan.

Add ThreatCluster to MISP as a feed: one event per incident, with indicators as attributes and actors, malware and CVEs as tags.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [MISP feed docs](https://www.circl.lu/doc/misp/managing-feeds/)

## What do I need?

| Key needed | Starter and up for the MISP feed; none for the public CSV feed |
| --- | --- |
| Cost | Feed fetches are gated by plan, not metered in credits |
| MISP feed | One event per incident, 50 most recent, 60 requests a minute |
| Public CSV | Free, refreshed hourly, last 30 days |

| Feed | Plan | What you get |
| --- | --- | --- |
| MISP feed | Starter and up | 50 events, historical replay |
| Public MISP mirror | No key | The 10 newest events at https://threatcluster.io/misp/manifest.json, indicator values only |
| Public CSV | No key | Indicators from the last 30 days |

For the keyed feed, generate a key under **Settings → API**; it is also the feed token. In MISP you need the site admin or org admin role to add feeds.

## Setup: the MISP feed

### 1. Add the feed

In MISP go to **Sync Actions → List Feeds → Add Feed** and fill in:

```
Name:           ThreatCluster
Provider:       ThreatCluster
Input source:   Network
URL:            https://threatcluster.io/api/misp/
Source format:  MISP Feed
Headers:        X-API-Key: YOUR_KEY
Enabled:        yes
```

### 2. Fetch once

Save, then select **Fetch and store all feed data** to pull the 50 most recent events. MISP's scheduled fetch keeps it current after that.

### 3. Replay older events

The manifest covers 7 days by default. For a first load or a replay, add a range:

```
https://threatcluster.io/api/misp/manifest.json?token=YOUR_KEY&days=30
https://threatcluster.io/api/misp/manifest.json?token=YOUR_KEY&since=2026-08-01
```

## Setup: CSV feed on any plan

Add a **Simple CSV Parsed Feed**. The public CSV needs no key and has two columns, `type,value`.

```
Name:           ThreatCluster public IOCs
Input source:   Network
URL:            https://threatcluster.io/api/iocs/public/feed.csv
Source format:  Simple CSV Parsed Feed
Value field:    2
Delimiter:      ,
```

 On a paid plan, use `https://threatcluster.io/api/public/v1/iocs/feed?format=csv` for a longer window. Put `X-API-Key: YOUR_KEY` in the feed's **Headers** field.

## What arrives

| MISP field | Content |
| --- | --- |
| Event info | The incident title |
| Date | The day the story broke |
| Attributes | Every validated indicator, with its source article as the comment |
| Tags | A TLP tag, plus actors, malware and CVEs in the threatcluster: namespace |
| UUID | Stable, so a re-fetch updates the event |

```
GET https://threatcluster.io/api/misp/manifest.json?token=YOUR_KEY

{
  "3f6c…": { "info": "Critical Oracle WebLogic Flaw Under Active Exploitation",
             "date": "2026-08-27", "timestamp": 1787868000,
             "Tag": [ {"name": "tlp:clear"}, {"name": "threatcluster:cve=\"CVE-2026-21962\""} ] },
  …
}
```

## What does it cost?

| Credits | None. Feed fetches are gated by plan. |
| --- | --- |
| MISP feed | Starter and up, 60 requests a minute |
| Public CSV | Free, refreshed hourly, last 30 days |

Format details: [formats](https://threatcluster.io/formats). Keyed endpoints: [IOC endpoint reference](https://threatcluster.io/about/api-reference/iocs). Plans: [pricing](https://threatcluster.io/pricing).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [MISP project: feeds](https://www.misp-project.org/feeds/)
- [MISP book: managing feeds](https://www.circl.lu/doc/misp/managing-feeds/)

## FAQ

Can I use MISP on the free plan?
Yes, through the public CSV feed added as a Simple CSV parsed feed. The full MISP feed with events is Starter and up.

Will re-fetching duplicate events?
No. Event UUIDs are stable, so a re-fetch updates the event instead of adding a duplicate.

How do I load more than a week?
Add days or since to the manifest URL for a first load or a replay.

Do feed fetches use credits?
No. Feed fetches are gated by plan, not metered in credits.

## Related

[TAXII 2.1 guide · →](https://threatcluster.io/integrations/taxii) · [SIEM IOC enrichment script · →](https://threatcluster.io/build/siem-ioc-enrichment)

---
Canonical: https://threatcluster.io/integrations/misp  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
