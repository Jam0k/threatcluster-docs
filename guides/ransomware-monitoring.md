# Get alerts when a supplier is on a ransomware leak site

> Watch your own domain, your suppliers and your clients. When one is listed on a ransomware leak site, you get an alert in the app, by email or by webhook.

Watch your own domain, your suppliers and your clients, and get an alert when one is named on a ransomware leak site.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 27 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Add a watch](https://threatcluster.io/settings/ransomware) · [Leak-site statistics](https://threatcluster.io/dark-web/statistics) · [API reference](https://threatcluster.io/about/api-reference/darkweb#ransomware-watch)

## Add a watch

Open [Settings → Ransomware monitoring](https://threatcluster.io/settings/ransomware) and type a domain (`acme.com`) or a company name (`Acme Holdings`). ThreatCluster says which it will watch it as; change **Match on** if it guessed wrong.

A domain is detected from its shape. Pick Domain or Company name yourself if you need to.

Choose in the app, email, a webhook, or any mix, then **Add watch**. Webhooks are set up under [Settings → Webhooks](https://threatcluster.io/settings/webhooks) (Slack, Microsoft Teams, Discord or plain JSON).

### What to watch first

Your own domain, then the suppliers you could not work without: your MSP, payroll, accountants, logistics and the SaaS you run on. For a one-off check, see [check if a supplier has been listed](https://threatcluster.io/guides/check-supplier-ransomware-leak-site).

### Other ways to follow listings

For a rule across all listings, such as every UK healthcare listing, use a [dark web alert rule](https://threatcluster.io/guides/alerts). For who is being listed by group, sector and country, see the [dark web pages](https://threatcluster.io/dark-web) or [track leak sites from the API](https://threatcluster.io/guides/track-ransomware-leak-sites).

## How does matching work?

- Domains match the website on the listing and the domains extracted from the post. They are the most reliable match.
- Company names match with legal forms such as Ltd, Inc or GmbH removed, so "Northwind Logistics Ltd" also finds "Northwind Logistics".
- Each listing alerts once, however many of your watches it matches.

Pick a company name distinctive enough that it is not part of other companies' names.

### Confidence

Every match is scored from 1 to 10, and only 6 or more alerts. The score shows under Recent matches and in the webhook payload.

| Confidence | What matched |
| --- | --- |
| 10 | The domain on the listing is your watched domain |
| 9 | The domain on the listing is a subdomain of your watched domain |
| 8 | The company name is the same once legal forms (Ltd, Inc, GmbH) and punctuation are removed |
| 6 | One name contains the other as a whole phrase of at least two words |
| Below 6 | Similar names only. Recorded, never alerted |
| 0 | Anonymised postings ("Paid Victim …"), which never match anything |

Domains win because most listings carry one. Of 2,852 listings from the 90 days to 13 September 2026, 86% had a website and 20% gave a domain as the victim's name.

## Your watches

Each watch shows what it matches on and where its alerts go.

**Remove** stops a watch. **Recent matches** keeps each match with the group, when it was listed, which watch it matched and the confidence.

## What happens when one is listed?

ThreatCluster recorded 1,438 leak-site listings in the 30 days to 1 December 2026, about 48 a day ([live figures](https://threatcluster.io/dark-web/statistics)). New ones are checked against your watches every 15 minutes.

A match arrives in the bell and [alert inbox](https://threatcluster.io/settings/alerts), by email or as a webhook post. Each links to the listing: the group, when it was posted and what was claimed.

### Check before you act

A listing is the group's claim, not a confirmed breach. Some claims are exaggerated and some are about a different company with a similar name.

Read the listing, then contact the company through a channel you already trust.

### Response guidance

- Your own company: follow your incident response plan and the checklist in the [CISA #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide).
- In the UK: the [NCSC's ransomware guidance](https://www.ncsc.gov.uk/ransomware/home) covers what to do and who to report to.
- A supplier: the [NCSC's supply chain security guidance](https://www.ncsc.gov.uk/collection/supply-chain-security) covers what to agree about incidents in advance.

## Webhook payload

A plain JSON webhook gets the full match, shown here with example values. Slack, Teams and Discord get one line and the link.

```
{
  "event": "ransomware.watch.matched",
  "version": 1,
  "id": "rwm_be3023a5c3bbbb3d2e13b51b",
  "timestamp": "2026-12-01T09:52:00+00:00",
  "message": "example-supplier.com matched a leak-site listing by akira: Example Supplier Ltd",
  "watch": { "id": 42, "kind": "domain", "value": "example-supplier.com", "mssp_customer_id": null },
  "match": { "confidence": 10, "reason": "domain example-supplier.com", "matched_on": "domain", "domain": "example-supplier.com" },
  "victim": {
    "id": 123456, "name": "Example Supplier Ltd", "group": "akira",
    "discovered": "2026-12-01T09:40:00+00:00", "country": "GB", "sector": "Logistics",
    "website": "example-supplier.com", "domains": ["example-supplier.com"],
    "url": "https://threatcluster.io/dark-web/victim/example-supplier-ltd-123456"
  },
  "group": { "name": "akira", "url": "https://threatcluster.io/dark-web/group/akira" }
}
```

 The `id` is the same every time for one watch and one listing, so a receiver can drop repeats. Fields are only ever added, never renamed.

## Limits and customers

| Plan | Watches | Company monitoring over the API |
| --- | --- | --- |
| Free | None | No |
| Starter, $19 a month | 10 domains or company names | No |
| Growth, $59 a month | 100 | Yes |
| Business, from $199 a month | 250 for your own account, plus 250 for each managed customer | Yes |

On Business, switch to a customer first (see [Customer feeds](https://threatcluster.io/guides/customer-feeds)) and the watches you add belong to that customer.

## FAQ

How many companies can I watch?
Starter watches 10 domains or company names, Growth 100 and Business 250, plus 250 for each managed customer.

How quickly will I hear about a listing?
ThreatCluster collects leak-site listings around the clock and checks new ones against your watches every 15 minutes. Each listing alerts once, however many of your watches it matches.

Should I watch a domain or a company name?
A domain when you have one: it matches the website on the listing and the domains found in the post. Company names match with legal forms such as Ltd or GmbH removed.

Does a listing mean the company was breached?
No. A listing is the group's claim, so check it and contact the company through a channel you already trust before you act.

---
Canonical: https://threatcluster.io/guides/ransomware-monitoring  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
