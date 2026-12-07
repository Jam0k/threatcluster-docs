# Check if a supplier is on a ransomware leak site

> Check if a supplier, client or your own company is named on a ransomware leak site: a free one-off search, an API call, or an alert when one is listed.

Search the free victim tracker once, call the API from a script, or add a watch and get told when a supplier is listed.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 30 November 2026 ·Public steps last verified 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Search the victim tracker](https://threatcluster.io/dark-web/victims) · [Ransomware monitoring](https://threatcluster.io/guides/ransomware-monitoring) · [Get a free API key](https://threatcluster.io/api)

## Check once, for free

Search the supplier's name on the [ransomware victim tracker](https://threatcluster.io/dark-web/victims); no account is needed. It covers the last year by default (10,557 listings on 1 December 2026), and a wider time range goes further back.

```
https://threatcluster.io/dark-web/victims?search=Example+Supplier
```

- Search the distinctive part of the name, without Ltd, Inc or GmbH.
- Try the domain too (`example-supplier.com`): many groups list a victim by its website.
- Open a match to see the group, when it was posted, the country, the sector and what was claimed.

## Can I check from a script?

One search call covers leak-site victims and incident reporting. Free keys search the last 7 days, Starter 90 days, Growth and Business the whole archive ([get a key](https://threatcluster.io/api)).

```
curl -s "https://threatcluster.io/api/public/v1/search?q=example-supplier" \
  -H "X-API-Key: tc_live_..."
```

 Leak-site hits come back in the `darkweb` bucket with the type `victim`. Incident reporting comes back under `clusters`.

Each search costs 5 credits and an empty one is refunded. A free key's 100 credits a day cover 20 suppliers, and Starter's 1,000 cover 200.

To list what one group posted recently, use `GET /darkweb/ransomware/victims?group=akira&days=7` (see [track leak sites programmatically](https://threatcluster.io/guides/track-ransomware-leak-sites)).

## Get told when a supplier is listed

Checking by hand does not scale: ThreatCluster recorded 1,438 leak-site listings in the 30 days to 1 December 2026, about 48 a day ([live figures](https://threatcluster.io/dark-web/statistics)).

Add each supplier's domain or name under [Settings → Ransomware monitoring](https://threatcluster.io/settings/ransomware). New listings are checked every 15 minutes, and a match arrives in the app, by email or on a webhook.

Domains match most reliably. Names match with legal forms removed, so pick distinctive ones ([matching rules and confidence levels](https://threatcluster.io/guides/ransomware-monitoring#match)).

On Growth and above, `PUT /monitoring/company` and then `GET /monitoring/company/threats` return listings that name your company or domains.

## What each plan covers

| Plan | Search history over the API | Ransomware watches | Company monitoring over the API |
| --- | --- | --- | --- |
| No account | The victim tracker on the website, last year by default | None | No |
| Free key | Last 7 days | None | No |
| Starter, $19 a month | 90 days | None | No |
| Growth, $59 a month | Whole archive | 100 | Yes |
| Business, from $199 a month | Whole archive | 250, plus 250 per managed customer | Yes |

## What if a supplier is listed?

A listing is the group's claim, not a confirmed breach. Some are exaggerated, and a few name a different company.

1. Read the listing: which group, when, and what data it claims to hold.
2. Contact the supplier through a channel you already trust, not one from the listing. Ask whether your data is affected.
3. Review what the supplier can reach: accounts, API keys and network access you have given them.
4. Check what your contract says about incident notification, and hold the supplier to it.

The [CISA #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) has a checklist for ransomware and data extortion. The [NCSC's supply chain security guidance](https://www.ncsc.gov.uk/collection/supply-chain-security) covers agreeing incident reporting with suppliers in advance.

## FAQ

How can I check if a company is on a ransomware leak site?
Search its name or domain on ThreatCluster's victim tracker at threatcluster.io/dark-web/victims, which covers the last year of leak-site listings by default. For ongoing checks, add the company's domain as a ransomware watch.

Does a leak-site listing mean the supplier was breached?
Not on its own: a listing is the ransomware group's claim. Some are exaggerated or name a different company with a similar name, so confirm with the supplier through a contact you already trust.

Can I monitor suppliers automatically?
Yes. Ransomware watches (from the Growth plan) check new listings against your domains and company names every 15 minutes, and Growth adds company and domain monitoring over the API.

---
Canonical: https://threatcluster.io/guides/check-supplier-ransomware-leak-site  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
