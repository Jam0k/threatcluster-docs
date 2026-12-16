# How to get alerts when a CVE affects your stack

> Build an alert rule for CVEs, stories or ransomware leak-site listings, check it on the last 30 days, and get matches in the app, by email or by webhook.

Build a rule for stories, CVEs or leak-site listings, check it on the last 30 days, and get matches in the app, by email or by webhook.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 26 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Build a rule](https://threatcluster.io/settings/alerts?tab=builder) · [Alerts API reference](https://threatcluster.io/about/api-reference/alerts) · [Pricing](https://threatcluster.io/pricing)

## Build a rule

Open [Settings → Alerts & notifications → Rules](https://threatcluster.io/settings/alerts?tab=builder) and choose **New rule**. A rule watches one of three things.

| Rule type | What it watches | You can filter on |
| --- | --- | --- |
| Stories | ThreatCluster's clustered news, with the companies, products, threat actors, CVEs and indicators found in each | Any of those names, words in the title or summary, the threat score (0 to 100), the number of reports |
| CVEs | New and rescored vulnerabilities | Vendor, product, CVSS, severity, EPSS (a daily probability of exploitation in the next 30 days), CISA KEV (CVEs CISA has confirmed are exploited), a public exploit, use by ransomware, whether a story has reported it |
| Dark web | Ransomware leak-site listings | Group, victim country, industry, name or domain |

[Is this CVE exploited?](https://threatcluster.io/guides/is-this-cve-exploited) explains what KEV and EPSS each tell you. To watch named companies, use [ransomware monitoring](https://threatcluster.io/guides/ransomware-monitoring).

### Conditions and the preview

Conditions combine with all of, any of or none of, and groups can sit inside groups. Switch the **and** between two conditions to **or** to accept either one, such as a product that is on CISA KEV or has a public exploit. As you edit, the rule is read back in plain English and run against the last 30 days.

The preview counts each match once: stories by when first seen, CVEs by publication date and listings by when they were discovered. Delisted listings are left out.

A CVE rule: Fortinet or Ivanti, and on CISA KEV or with a public exploit. The preview shows 6 CVEs in the last 30 days, about one a week.

### How names match

Names match however they are written: "Palo Alto Networks" is the same as paloaltonetworks. A product name matches as whole words inside a longer one, so "Connect Secure" finds "Ivanti Connect Secure".

## Your rules

Saved rules are listed with their description and where they deliver. Pause a rule to stop it without losing it.

The two rules labeled from your asset list are kept up to date by your asset import.

### Feed alerts

The bell on a feed (the default feed, a custom feed or an organization feed) turns it into a rule that follows the feed. Feed alerts are managed from the bell, below the rules.

## Alerts from your asset list

Upload a CSV of hosts and software under [Settings → My Feeds → My Assets](https://threatcluster.io/settings/feeds#myAssetsSection): an RMM, scanner or SIEM export, or the [CSV template](https://threatcluster.io/templates/asset-list-template.csv). ThreatCluster matches the vendors and products and keeps two rules for you.

| Rule | Fires on |
| --- | --- |
| My assets: vulnerabilities | CVEs in your products that are on CISA KEV, have a public exploit, or are in the top 5% by EPSS |
| My assets: news | Stories scoring 60 or more about one of your products. Platforms in the news all the time, such as Windows or Linux, are left to the vulnerabilities rule. |

Uncertain matches carry confirm and change. Whatever you correct here, the two rules follow.

Both rules alert in the app until you choose otherwise. An import rewrites only their vendors and products, never a threshold, filter, pause or delivery you set, and never your default feed.

The same import runs over the API: `PUT /api/public/v1/assets`, for your account or per managed customer. The [My Assets guide](https://threatcluster.io/guides/my-assets) walks through it.

## Where alerts arrive

Matches are gathered every 15 minutes. A rule sends one message per run, however many items matched.

| Channel | What arrives | Set up |
| --- | --- | --- |
| In the app | Every alert, newest first, in the bell and the inbox | On by default |
| Email | One email per run: up to three matches with why each matched, and a link to the rest | Tick email on the rule |
| Webhook | Each match as it fires: one line for Slack, Teams and Discord, the full JSON for a plain webhook | Add a webhook under Settings → Webhooks, then pick it on the rule (one webhook per rule) |

### In the app

The bell in the header and [Settings → Alerts & notifications → Inbox](https://threatcluster.io/settings/alerts) list every alert, newest first.

The inbox keeps every alert a rule sent, with links to each match.

### By email

The subject always reads `[ThreatCluster] <rule name>: <count> new stories` (or CVEs, or leak-site listings), so a mail rule can sort alerts. Up to three matches are shown, each with its score or CVE facts and why it matched.

The rest are in the inbox. "Edit the rule" in each email opens that rule in the builder.

An alert email for the CVE rule above.

### By webhook

Add a webhook under [Settings → Webhooks](https://threatcluster.io/settings/webhooks) and tick it on the rule. Slack's [incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks/) and Microsoft's [incoming webhook for Teams](https://learn.microsoft.com/en-us/microsoftteams/platform/webhooks-and-connectors/how-to/add-incoming-webhook) explain how to get the URL.

Each match is posted with `rule_uuid`, `trigger_id` and `entity_ref`. They are the same identifiers `GET /api/public/v1/alerts` returns, so a workflow can match the two.

## How do I cut the noise?

| Do this | Why |
| --- | --- |
| Name products, not vendors | A rule on Microsoft as a company fires on most security news. A rule on Exchange Server does not. |
| Add a floor | A threat score of 60 or more for stories, or CISA KEV, a public exploit or EPSS for CVEs. A KEV listing is one factor behind US federal patch deadlines under CISA's BOD 26-04 (details). |
| Use none of | Leave out a word, a vendor or an industry you never want. |
| Read the preview | If the 30-day count is in the hundreds, the rule will be ignored. Tighten it before you save. |

For scale, a dark web rule with no conditions would have matched all 1,438 leak-site listings ThreatCluster recorded in the 30 days to 1 December 2026, about 48 a day.

## What are the limits?

| Plan | Alert rules |
| --- | --- |
| Starter, $19 a month | 5 |
| Growth, $59 a month | 25 |
| Business | 50 |

The two rules kept from your asset list do not count.

- Matches are sent in 15-minute batches, not the instant an item appears.
- An email shows three matches and links to the rest in the inbox.
- A rule posts to one webhook.
- Feed alerts are switched on from the feed's bell, not from the Rules tab.

## From the API

Rules are the same objects over the [ThreatCluster API](https://threatcluster.io/api). Paths start `/api/public/v1` and need a key with the `alerts:write` scope.

| Endpoint | Does |
| --- | --- |
| POST /rules | Creates a rule |
| POST /rules/preview | Returns the 30-day count for {"rule": …} |
| GET /rules/fields | Lists the fields and values a rule can use |
| GET /alerts | Lists what fired |

The older /alert-rules and /cve-alerts endpoints still work and create the same rules.

This creates the Fortinet and Ivanti rule from the screenshot above, delivered in the app and by email.

```
curl -s -X POST "https://threatcluster.io/api/public/v1/rules" \
  -H "X-API-Key: tc_live_..." -H "Content-Type: application/json" \
  -d '{
  "name": "Exploited Fortinet and Ivanti flaws",
  "rule": {
    "source": "cves",
    "match": { "mode": "all", "items": [
      { "field": "vendor", "op": "is", "value": ["Fortinet", "Ivanti"] },
      { "mode": "any", "items": [
        { "field": "kev", "op": "yes" },
        { "field": "exploit", "op": "yes" }
      ] }
    ] }
  },
  "notify_inapp": true,
  "notify_email": true
}'
```

 It reads back as "vendor is Fortinet or Ivanti and (on CISA KEV: yes or public exploit: yes)". See the [alerts API reference](https://threatcluster.io/about/api-reference/alerts).

## FAQ

Which plans include alert rules?
Every paid plan: Starter ($19 a month) has 5 rules, Growth ($59) 25 and Business 50. The two rules kept from your asset list do not count.

How often are alerts sent?
Matches are gathered every 15 minutes, and a rule sends one message per run however many items matched.

Can I alert only on CVEs that are being exploited?
Yes. Build a CVE rule with a condition on CISA KEV, a public exploit or EPSS, and the builder shows what it would have caught in the last 30 days.

Can alerts go to Slack or Microsoft Teams?
Yes. Add a webhook under Settings → Webhooks (Slack, Microsoft Teams, Discord or plain JSON) and tick it on the rule.

---
Canonical: https://threatcluster.io/guides/alerts  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
