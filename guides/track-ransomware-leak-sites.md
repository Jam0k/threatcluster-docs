# Track ransomware leak sites programmatically

> Track ransomware leak sites from code: victim listings by group, sector and country over a free API, an RSS feed and an open dataset of 20k+ listings.

Call the leak-site API with a free key and filter by group, sector, country or time window.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 18 November 2026 ·Public steps last verified 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Leak-site tracker](https://threatcluster.io/dark-web) · [Open dataset](https://huggingface.co/datasets/threatcluster/ransomware-leak-site-victims)

## How many listings are there?

ThreatCluster recorded 1,438 listings in the 30 days to 1 December 2026, about 48 a day. It holds 23,992 in all, going back to January 2024.

November 2026 was the busiest month so far with 1,410, 95% more than November 2025 (723). January to November 2026 had 9,669 listings against 7,273 in 2025.

Peak 1,410 listings

Jun 2026 · Sep 2026 · Nov 2026
**Leak-site listings per month, June to November 2026.** Listings ThreatCluster recorded each month, from /api/darkweb/ransomware/victims/monthly on 1 December 2026. A listing is a group's claim, not a confirmed breach.

| Period | listings |
| --- | --- |
| Jun 2026 | 726 |
| Jul 2026 | 980 |
| Aug 2026 | 1197 |
| Sep 2026 | 877 |
| Oct 2026 | 1190 |
| Nov 2026 | 1410 |

Live figures are on [/dark-web/statistics](https://threatcluster.io/dark-web/statistics).

## What is a listing?

Group, victim name, date discovered, country, sector, and whether it was later delisted.

- A listing is the group's claim. It does not confirm a breach.
- Groups repost, exaggerate and sometimes list the same victim twice under rebrands.
- Delisting does not prove payment. Posts also come down after a negotiation, a mistaken listing or the site going offline.

A group page on ThreatCluster: listings per month and by sector. Captured 2 December 2026.

## Query the API

Filter by group, sector, country or window. Free keys get 100 credits a day.

```
# Who did Akira list in the last 7 days?
curl -s "https://threatcluster.io/api/public/v1/darkweb/ransomware/victims?group=akira&days=7" \
  -H "X-API-Key: tc_live_..."
```

 

| Plan | Window | Delay |
| --- | --- | --- |
| Free | Last 7 days, 10 rows per request | 24 hours |
| Starter | 90 days | Real time |
| Growth and Business | Whole archive | Real time |

## Without a key

- [RSS feed](https://threatcluster.io/dark-web/feed.xml) for a feed reader
- [/dark-web](https://threatcluster.io/dark-web), the browsable tracker
- [/dark-web/statistics](https://threatcluster.io/dark-web/statistics): victims by month, group, sector and country, also as a CSV

```
$ curl -s https://threatcluster.io/api/darkweb/ransomware/statistics.csv | head -4
dimension,key,period,victims
month,2026-12,2026-12,44
month,2026-11,2026-11,1410
month,2026-10,2026-10,1190
```

 The first rows of the public statistics CSV. December was one day old when this ran. Run on 1 December 2026.

## The open dataset

20,000+ historical listings on [Hugging Face](https://huggingface.co/datasets/threatcluster/ransomware-leak-site-victims), free for research and non-commercial use with attribution. Commercial use needs a [license](https://threatcluster.io/terms#data-licensing).

```
from datasets import load_dataset
ds = load_dataset("threatcluster/ransomware-leak-site-victims")
```

 Hugging Face's dataset viewer counted 20,627 rows on 1 December 2026. Fields include group, sector, country, timing and per-group victim sequence numbers.

About 0.5% of rows are post headlines, not organization names. Filter on `is_headline_style` before publishing anything.

## For AI agents

The same data is in the MCP tools `leak_site_victims`, `ransomware_group`, `ransomware_trends` and `watch_hits`, which checks your suppliers' names against every listing. Run `npx -y threatcluster-mcp`, or add it in one click from the [Claude directory](https://threatcluster.io/integrations/claude).

## Ethics

Leak-site data names real victim organizations. ThreatCluster collects the listings only, never negotiation chats or stolen data.

The dataset leaves out victim descriptions (extortion copy), post URLs and screenshots. Keep that line in anything you build on it.

## Next steps

[Check a supplier](https://threatcluster.io/guides/check-supplier-ransomware-leak-site) · [Ransomware monitoring](https://threatcluster.io/guides/ransomware-monitoring) · [CISA #StopRansomware](https://www.cisa.gov/stopransomware)

## FAQ

How can I track ransomware leak sites with an API?
Call ThreatCluster's leak-site endpoint with a free key and filter by group, sector, country or time window. An RSS feed and a browsable tracker carry the same listings.

Is a leak-site listing proof of a breach?
No. It is the group's claim, and groups exaggerate, repost and relist under rebrands.

What does it mean when a listing is delisted?
The post was taken down from the leak site. That can follow a payment, a negotiation, a mistaken listing or the site going offline.

What does a free key see?
Free keys get the last 7 days of listings, 10 rows per request, 24 hours behind. Starter goes back 90 days in real time, and Growth and Business reach the whole archive.

How far back do the listings go?
ThreatCluster has shown leak-site listings since January 2026, and its records go back to January 2024: 23,992 listings in all on 1 December 2026.

---
Canonical: https://threatcluster.io/guides/track-ransomware-leak-sites  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
