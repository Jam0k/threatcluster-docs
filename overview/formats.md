# Get IOCs into your tools

> Every way to consume ThreatCluster IOCs and STIX/MISP feeds in one table, endpoint, format, authentication, intended consumer.

Blocklists, MISP, STIX 2.1 and lookups. Four paths need no key.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last verified against the live endpoints 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [IOC feed](https://threatcluster.io/iocs) · [RSS feeds](https://threatcluster.io/feeds)

## Start here

All four are public. No key needed.

### Block malicious IPs and domains

For a firewall, pi-hole, pfSense or DNS sinkhole. High confidence, last 30 days, one indicator per line.

```
curl https://threatcluster.io/api/iocs/public/feed.txt
```

 Also as [.json](https://threatcluster.io/api/iocs/public/feed.json) and [.csv](https://threatcluster.io/api/iocs/public/feed.csv). Details on the [IOC feed page](https://threatcluster.io/iocs).

### Sync with MISP

Point MISP at one URL. Without a key you get the 10 newest events as values only.

A Starter key in the X-API-Key header gives full events (summary, sources, tags, Galaxy links), 50 events and backfill.

```
https://threatcluster.io/misp/manifest.json
```

 Full feed with replay: `/api/misp/manifest.json?token=…&since=YYYY-MM-DD`.

### Pull one incident

A STIX 2.1 bundle with the report, actors, malware, attack patterns and indicators, for MISP, OpenCTI or Anomali.

```
curl "https://threatcluster.io/api/threats/{id}/stix?tlp=clear"
```

 Indicators only: `/api/threats/{id}/iocs`. TTPs as an [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator) layer: `/api/threats/{id}/attack-navigator`.

### Look up one indicator

Which reports mention an IP, domain or hash, with titles, scores and dates. Case-insensitive, `?limit=N` up to 100.

```
curl "https://threatcluster.io/api/iocs/lookup?value=1.2.3.4"
```

## With a key

- History follows your plan: free 7 days, Starter 90, Growth and above everything.
- Every IOC type, hashes and wallets as well as domains and IPs.
- Medium confidence as well as high.

The versioned `/api/public/v1` endpoints work on every plan.

Starter is $19 a month. See [plans](https://threatcluster.io/pricing) or [manage API keys](https://threatcluster.io/settings).

## Every endpoint

### Bulk feeds

| Endpoint | Format | Access | Notes |
| --- | --- | --- | --- |
| /api/public/v1/taxii2/ | STIX 2.1 over TAXII 2.1 | API key, Starter and up | For Sentinel, Elastic, OpenCTI. Two collections, 90 days, 3 credits a page. |
| /api/iocs/public/feed.txt | txt | Public | One IOC per line, 30 days, domains and IPs, high confidence. |
| /api/iocs/public/feed.json | json | Public, CORS | Adds confidence, reason, first and last seen, up to 5 sources per IOC. |
| /api/iocs/public/feed.csv | csv | Public | Sources pipe-separated in the cell. |
| /api/iocs/feed | txt, csv, json, stix | API key, Starter and up | Wider window, every type, medium included, defang option. Cached 15 minutes. |
| /api/iocs/export | txt, csv, json | API key, Starter and up | The same as a file. Filter ?confidence=, ?hours=, ?types=. |
| /api/public/v1/iocs/feed | txt, csv, json, stix | API key, any plan | Versioned, scope iocs:read. History follows your plan. |
| /api/public/v1/iocs/export | txt, csv, json | API key, any plan | Versioned /api/iocs/export. |

### One incident

| Endpoint | Format | Access | Notes |
| --- | --- | --- | --- |
| /api/threats/{id}/iocs | txt, csv, json | Public | Excludes false_positive. Optional ?defang=true. |
| /api/threats/{id}/stix | STIX 2.1 bundle | Public | Report, ThreatActor, Malware, AttackPattern, Vulnerability, Indicator and relationships. TLP-marked. |
| /api/threats/{id}/attack-navigator | ATT&CK Navigator layer | Public | JSON layer, no IOCs. |
| /api/public/v1/threats/{id}/iocs | txt, csv, json | API key, any plan | Versioned, for integrations. |
| /api/public/v1/threats/{id}/stix | STIX 2.1 bundle | API key, any plan | Versioned, for integrations. |

### One indicator and MISP

| Endpoint | Format | Access | Notes |
| --- | --- | --- | --- |
| /api/iocs/lookup?value=… | json | Public | Clusters naming the IOC, with titles, scores and dates. ?limit=N up to 100. |
| /misp/manifest.json | MISP feed | Public, 10 events, values only (Starter key: full events) | Per event /misp/{event_uuid}.json, bulk hashes /misp/hashes.csv. |
| /api/misp/manifest.json?token=… | MISP feed | Token, Starter and up, 50 events | Replay with ?since=YYYY-MM-DD or ?days=N. |

Standards: [STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html), [MISP feeds](https://www.misp-project.org/feeds/), [TLP](https://www.first.org/tlp/).

## Confidence

The confidence= filter on feeds and exports.

| Value | Meaning |
| --- | --- |
| confirmed (default) | High or medium from the offline classifier. |
| high / medium | One slice of the validated set. |
| low | Website only, never exported, so confidence=low returns an empty file. |
| pending | Not yet validated and never exported. The count is in the X-IOC-Pending-Count header on every response. |
| false_positive | Rejected (legitimate domains, security-vendor IPs). Left out of every default response. |

## Limits and licence

Public endpoints allow 60 requests a minute per IP. Keyed endpoints follow the plan: free 30 a minute, Starter 120, Growth 240, Business 600 ([API limits](https://threatcluster.io/api#limits)).

The public feed is free inside your own environment and for non-commercial defence work, with attribution to ThreatCluster.

A commercial product or paid service needs a licence, so [talk to us](https://threatcluster.io/contact) first. Keyed exports follow your plan's terms.

## FAQ

Can I use the IOC feeds commercially?
Free inside your own environment and for non-commercial defence work, with attribution. Putting them in a commercial product or paid service needs a licence; ask at threatcluster.io/contact.

How often are the feeds refreshed?
The public blocklist and MISP mirror refresh hourly, and /api/iocs/feed is cached for 15 minutes. Indicators leave the blocklist after 30 days.

What happens with false positives?
Rejected values are marked false_positive and barred from every export for good. Report one at threatcluster.io/contact and it is removed within a business day.

What does confidence mean here?
An offline classifier checks each indicator against the articles that reported it. The public blocklist carries high only, keyed feeds add medium, and low or pending are never exported.

Where do the indicators come from?
From the articles behind each incident cluster, read from 30,000+ sources. There is no private telemetry or sensor data.

---
Canonical: https://threatcluster.io/formats  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
