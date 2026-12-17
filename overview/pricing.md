# Pricing

> A free API key on every account with 100 credits a day. Starter is $19 a month, Growth $59, Business from $199. Annual plans get two months free.

One plan covers the web platform and the API. Start free, no card.

Prices in US dollars, as of 1 December 2026.
[Create a free account](https://threatcluster.io/auth/login?signup=1) · [Talk to us](https://threatcluster.io/contact?plan=business)

## Plans

Show what each plan includes in [Platform](?#plans) · [API](?view=api#plans)

What you get in the web app. Switch to API for the API limits.

### Free

$0

Reading, evaluation and personal use.

- **Every story and entity page**, open to read
- **3 watched keywords** and a personalized daily digest
- **Threat scoring**, first 3 timeline events
- **1 collection** of 10 items

[Start free](https://threatcluster.io/auth/login?signup=1)

### Starter 7-day free trial

$19 / month

or $190 a year, two months free

Internal business use.

- **Full analyst platform**: smart analysis, full timelines, attack flows, threat graph
- **Ransomware leak-site tracking**: groups, victims and history
- **10 ransomware watches**, alerts in-app, by email or webhook
- **Unlimited keywords**, 5 saved feeds, 5 alert rules, 3 webhooks
- **IOC exports** (TXT, CSV, JSON, STIX 2.1), 5 collections

[Start the 7-day trial](https://threatcluster.io/auth/login?signup=1&returnTo=%2Ftrial%2Fstarter%3Fsrc%3Dpricing)

### Growth

$59 / month

or $590 a year, two months free

The full archive and higher limits.

- **Everything in Starter**, plus:
- **100 ransomware watches**
- **Bulk export of ransomware victims**: CSV or JSONL, the full archive
- **25 alert rules**, 10 webhooks

[Choose Growth](https://threatcluster.io/auth/login?signup=1&returnTo=%2Fupgrade%2Fgrowth)

### Business

$199 / month

platform access, + $59 / month per [managed customer](https://threatcluster.io/mssp)

Teams, service providers, redistribution.

- **Everything in Growth**, plus:
- **Team seats**: shared feeds, alert rules, webhooks and collections with roles
- **Managed customers**: each a tenant with its own feeds, alerts and branded digest
- **250 ransomware watches** for your org and 250 per customer, plus company and domain monitoring
- **50 alert rules**, 25 webhooks

[Talk to us](https://threatcluster.io/contact?plan=business)

The Starter trial is free for 7 days, then $19 a month. Cancel before then and you pay nothing.

## Every feature, by plan

Starter adds the analyst platform, Growth the full archive, Business teams and managed customers.

In the web platform

| Capability | Free | Starter | Growth | Business |
| --- | --- | --- | --- | --- |
| Intelligence |  |  |  |  |
| Smart analysis and timeline | Short summary, 3 events | ✓ | ✓ | ✓ |
| Threat scoring (0 to 100, with four sub-scores) | ✓ | ✓ | ✓ | ✓ |
| Full analyst platform (attack flows, threat graph, D3FEND, CWE, exploit tracking, link enrichment, Explore over 30 days) | Not included | ✓ | ✓ | ✓ |
| Dark web |  |  |  |  |
| Ransomware leak-site tracking (victims, groups, sectors, countries) | API: last 7 days, 10 rows | ✓ | ✓ | ✓ |
| Ransomware watch alerts (domains or company names; in-app, email, webhook) | Not included | Not included | 100 watched | 250 per customer |
| Feeds and alerts |  |  |  |  |
| Alerting keywords (push to digest, webhooks, alerts) | 3 | Unlimited | Unlimited | Unlimited |
| Saved feeds (named views, RSS exports) | Not included | 5 | 25 | 100 |
| Entities per saved feed | Not included | 75 | 100 | 100 |
| Org-shared saved feeds | Not included | Not included | Not included | ✓ |
| AI-assisted feed creation | Not included | ✓ | ✓ | ✓ |
| Alert rules | Not included | 5 (up to 50 conditions each) | 25 (up to 50 conditions each) | 50 (50 conditions each) |
| Alert on a whole feed (one rule tracks every entity in the feed, no condition cap) | Not included | ✓ | ✓ | ✓ |
| Org-shared alert rules | Not included | Not included | Not included | ✓ |
| Webhooks | Not included | 3 | 10 | 25 |
| Org-shared webhooks | Not included | Not included | Not included | ✓ |
| Personalized threat digest | ✓ · (3 keywords) | ✓ | ✓ | ✓ · (plus one per managed customer) |
| AI assistant |  |  |  |  |
| Ask AI per cluster / day | Not included | 3 | 10 | 10 |
| Cluster AI global search / day | Not included | 10 | 50 | 100 |
| Inline source citations | Not included | ✓ | ✓ | ✓ |
| Collections |  |  |  |  |
| Collections | 1 | 5 | 5 | 25 |
| Items per collection | 10 | 100 | 100 | 100 |
| Team sharing with roles | Not included | Not included | Not included | ✓ |
| Managed customers |  |  |  |  |
| Multi-customer scoping ($59 / month per customer: records, per-client feeds, rules, webhook routing, +10k credits/day each) | Not included | Not included | Not included | ✓ |
| Branded scheduled digests per customer | Not included | Not included | Not included | ✓ |

Over the API and integrations

| Capability | Free | Starter | Growth | Business |
| --- | --- | --- | --- | --- |
| API access |  |  |  |  |
| REST API | 100 credits/day, 7-day window, 10-row lists | 1,000 credits/day, 120 req/min, 90 days of history, 50-row lists | 5,000 credits/day, 240 req/min, full history, 100-row lists | 600 req/min, 10k credits/day + 10k per managed customer |
| API scopes | Read-only, trimmed rows (threats, IOCs, entities, CVEs, dark web) | Full rows + feeds/alerts (10 scopes) | Full rows + feeds/alerts (10 scopes) | Full (all scopes) |
| Org-level API keys (custom scopes) | Not included | Not included | Not included | ✓ |
| tc CLI | ✓ | ✓ | ✓ | ✓ |
| Agent tools (MCP, tc CLI and agent bearer tokens; scopes follow the plan) | ✓ | ✓ | ✓ | ✓ |
| Data and exports |  |  |  |  |
| IOC exports (TXT / CSV / JSON, STIX 2.1 bundles, bulk filters; the public 30-day blocklists need no account at all) | 7-day window | ✓ | ✓ | ✓ |
| Bulk export of ransomware victims (CSV or JSONL, full archive) | Not included | Not included | ✓ | ✓ |
| RSS feed | 50 items | 50 items | 50 items | 50 items |
| MISP feed | 10 events | 50 events | 50 events | 50 events |
| Integrations |  |  |  |  |
| Feeds, rules and webhooks over the API (create, list, update, delete, test) | Not included | ✓ | ✓ | ✓ |
| SIEM ingestion (feed polling on any key; TAXII 2.1 from Starter) | Polling | ✓ | ✓ | ✓ |
| SOAR / ticketing (webhook routing) | Not included | ✓ | ✓ | ✓ |

✓ included · Blank: not on this tier · "Unlimited" rows means no row cap; [how Business is metered](https://threatcluster.io/pricing#fair-use).

## Which plan fits

A lookup costs 1 credit and a search 5. Enter a normal day.

Lookups a day Searches a day
**100 credits a day** fits **Free**. Searches that find nothing are free.

## Credit packs

For days you go past your allowance. They never expire.

| Pack | Price | Credits | Roughly |
| --- | --- | --- | --- |
| Starter | $10 | 2,000 | 2,000 record lookups, 400 searches or 200 dark-web enrichments |
| Bulk | $50 | 12,000 | 12,000 record lookups, 2,400 searches or 1,200 dark-web enrichments |

### What a request costs

| Credits | Request |
| --- | --- |
| 1 | A record or a list: incidents, entities, CVEs, victims |
| 3 | IOC feed, STIX bundle |
| 5 | Search |
| 10 | Victim enrichment: screenshots and extracted data |
| 0 | Anything that finds nothing |

## Free for education, non-profits and press

Universities, registered non-profits, CERTs, ISACs and [journalists](https://threatcluster.io/press) get Starter free. [Ask from your work address](https://threatcluster.io/contact?type=Free+access+%E2%80%94+Education+%2F+Non-profit+%2F+Foundation).

## FAQ

Is the web platform priced separately?
No. One plan sets your limits in the web platform and the API.

Can I try Starter first?
Yes, free for 7 days. You add a card to start, and it becomes $19 a month on day 7. Cancel before then and you pay nothing.

How is Business metered?
600 requests a minute and a shared daily budget of 10,000 credits, plus 10,000 per managed customer. Credit packs cover overage.

Is there annual billing?
Yes. Starter is $190 a year and Growth $590, two months free. Business is an annual contract.

Can I redistribute the data?
Use it in your own tools. Reselling it or passing it to customers needs a license, available on Business. See [formats](https://threatcluster.io/formats).

Can I cancel?
Any time from settings. Your key works until the end of the period you paid for. The free key never expires.

---
Canonical: https://threatcluster.io/pricing  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
