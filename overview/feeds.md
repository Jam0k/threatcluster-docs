# RSS, CSV, JSON and MISP feeds

> Free public RSS feeds: threat intelligence clusters, latest CVEs, exploited vulnerabilities with PoCs, and dark-web victim drops. Refreshed hourly.

Threats, CVEs, exploits, ransomware victims and a blocklist. Public, no key, refreshed hourly.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last checked against the live feeds 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Download OPML bundle](https://threatcluster.io/feeds.opml) · [STIX, TAXII and API](https://threatcluster.io/formats) · [Feeds on GitHub](https://github.com/Jam0k/Public-Feeds-IOCs)

## Start here

Import the OPML bundle once and your reader picks up every public feed.

```
https://threatcluster.io/feeds.opml
```

 Feedly: Organize, Import OPML. Inoreader: Preferences, Import/Export. NewsBlur, Reeder and other readers take the same file.

## Threat intelligence

RSS 2.0, 50 items each.

### Threat feed

Hourly: the top 50 trending clusters from the last 7 days, as on [the home page](https://threatcluster.io/). Also at [/rss](https://threatcluster.io/rss) and [/feed](https://threatcluster.io/feed).

```
https://threatcluster.io/feed.xml
```

### Early warning

Every 15 minutes: early warnings, stories our model expects the security press to cover soon, as on [/early-warning](https://threatcluster.io/early-warning).

Titled `[Early signal, one source]` until a second publisher covers them, then `[Corroborated]`.

```
https://threatcluster.io/early-warning/feed.xml
```

### Vulnerabilities

Hourly: CVEs in the news in the last 7 days with severity, CISA KEV and PoC status. Titled like `CVE-2026-28318 [KEV] [Exploit]`.

```
https://threatcluster.io/vulnerabilities/feed.xml
```

### Exploits

Hourly: CVEs with public proof-of-concept code from the last 30 days, as on [/exploits](https://threatcluster.io/exploits).

```
https://threatcluster.io/exploits/feed.xml
```

### Dark web victims

Hourly: new ransomware leak-site victims from the last 14 days, from [/dark-web](https://threatcluster.io/dark-web). Titled "Victim, claimed by [Group]", with country, sector and post text.

```
https://threatcluster.io/dark-web/feed.xml
```

## Dark web data

The same leak-site corpus as CSV and JSON, refreshed hourly.

```
https://threatcluster.io/api/darkweb/public/victims.csv
```

 

```
https://threatcluster.io/api/darkweb/public/victims.json
```

 

```
https://threatcluster.io/api/darkweb/public/onions.csv
```

 

```
https://threatcluster.io/api/darkweb/public/groups.csv
```

 Victim rows carry group, country, sector and the leak-site post URL.

Onion rows carry the page title, claimed operator, status, language, login or captcha gate, and our watermarked screenshot where we have one.

### Access

| No key | Free keys get the last 7 days, 10 rows per request and listing fields only, 24 hours behind. |
| --- | --- |
| Free key | The same through /darkweb/ransomware/victims. Get a free API key. |
| Starter | 90 days in real time, with legal name, headquarters and data size where the post had them. |

Snapshotted daily to [Jam0k/Ransomware-Intel](https://github.com/Jam0k/Ransomware-Intel): victims (90 days, 365 days, first-party only), groups and onion addresses.

These are claims published by the groups. A listing does not confirm a breach.

## For tooling

### IOC blocklist

Hourly: high-confidence malicious domains and IPs from the last 30 days, values only, for pfSense, Pi-hole or a firewall.

Reasons, sources and tags come with [Starter](https://threatcluster.io/pricing). Hosts, AdGuard, Suricata and per-type files are on the [IOC page](https://threatcluster.io/iocs).

```
https://threatcluster.io/api/iocs/public/feed.txt
```

 

```
https://threatcluster.io/api/iocs/public/feed.json
```

 

```
https://threatcluster.io/api/iocs/public/feed.csv
```

### MISP feed

Hourly. Add it in [MISP](https://www.misp-project.org/feeds/) under Sync Actions, List Feeds.

```
https://threatcluster.io/misp/manifest.json
```

 Without a key you get the 10 newest events as indicator values. A Starter key in the `X-API-Key` header of your feed settings gives 50 full events and replay.

Full events add the summary, sources, actor and malware tags and Galaxy links ([formats](https://threatcluster.io/formats)). One event is at `/misp/{uuid}.json`, hashes at `/misp/hashes.csv`.

### AlienVault OTX pulses

Clusters published as pulses. Subscribe to `projectargus` in OTX and the indicators reach any tool already connected to it.

```
https://otx.alienvault.com/user/projectargus/pulses
```

## Your own feed

Starter and above, $19 a month.

RSS filtered to the entities and keywords you track. Set them in [Settings, What you watch](https://threatcluster.io/settings), or save a custom feed from any filter.

A signed-in browser needs no token. See [plans](https://threatcluster.io/pricing) and [custom feeds](https://threatcluster.io/about#custom-feeds).

```
https://threatcluster.io/api/feed/interests.xml
https://threatcluster.io/api/feed/custom/{feed-uuid}.xml
```

## Notes

| Format | RSS 2.0 with atom:link rel="self". The threat feed also has a WebSub hub for push. No Atom feeds. |
| --- | --- |
| Rate limit | 60 requests a minute per IP. Readers on one office IP share it, so use one shared poller. |
| Delays | Hosted readers poll on their own schedule, so new items can show up later there. |
| Blocklist rules | Validated, high confidence, last 30 days. See /formats. |
| Sources | Public reporting from 30,000+ sources and our own leak-site collection. No private telemetry. |
| Send findings | Get in touch about ingestion partnerships. |

## FAQ

Do the feeds need an API key or an account?
No. Every feed here is public; only the feeds under "Your own feed" need a signed-in Starter account.

How often are the feeds refreshed?
Hourly, except early warning at 15 minutes. Polling faster returns the same items.

Which feed should I use?
feed.xml for news, the IOC blocklist (feed.txt) for blocking, the MISP feed for a threat intelligence platform, and the dark web victims feed or CSV for leak-site monitoring.

What is the rate limit?
60 requests a minute per IP across the public feeds. Hourly polling is far inside it.

Is a leak-site listing in the dark web feed a confirmed breach?
No. A listing is a claim published by a ransomware group, not confirmation that a breach happened or that the claim is accurate.

Can I use the feeds commercially?
Free in your own environment and for non-commercial defense, with attribution. Redistributing them in a product you sell needs a Business agreement; see the data licensing section of the terms.

---
Canonical: https://threatcluster.io/feeds  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
