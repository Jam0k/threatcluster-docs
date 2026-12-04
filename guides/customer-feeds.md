# How to set up threat feeds for each MSSP client

> On Business, each client gets its own workspace. Add the customer, switch to it, and set up its feeds, watches, asset alerts and ransomware monitoring.

On Business, each client gets its own feeds, alerts, asset list and ransomware watches, kept apart from your own.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 27 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Add a customer](https://threatcluster.io/settings/mssp) · [Business pricing](https://threatcluster.io/pricing)

## Customer or extra feed?

| You want | Use |
| --- | --- |
| Threat intelligence for a client's own estate, with its own alerts, asset list, digests or API key | A managed customer |
| Another topic to follow for yourself, such as one product line or one region | An extra feed in your Personal workspace |

Managed customers are part of the [Business plan](https://threatcluster.io/pricing): from $199 a month for the platform, plus $59 a month for each customer.

## Add the customer

Open [Settings → Customers](https://threatcluster.io/settings/mssp) and choose **Add Customer**. Only the name is required; add their domain so ransomware monitoring and digests know who they are.

A new customer needs only a name.

Each saved customer has an **ID for API**, the `customer_id` you pass to work on it over the [API](https://threatcluster.io/api). The row icons edit the details, upload a logo for branded digests, and delete the customer.

Each customer has its own ID for the API.

## Switch to the customer

In the menu under your avatar, **Viewing as** lists Personal, All customers and each of your customers. Pick the customer.

The context switcher in the account menu.

The header now shows the customer's name. Everything you add belongs to that customer until you switch back to Personal.

The badge is your reminder of whose workspace you are in.

## Set what it watches

In [Settings → My Feeds](https://threatcluster.io/settings/feeds), **What you watch** is now the customer's default feed. Pick a category, then search or choose from the popular entries.

Good starting points are the customer's sector and country, the products they run, their suppliers and the ransomware groups that hit firms like them.

This customer watches its sector and its country.

## Add more feeds

Under **More feeds**, give the customer extra views: one per site, team or topic. Name a feed and choose **Create Feed**, or describe it and let **AI-Assisted Feed Creation** fill in the keywords.

Describe the customer in a sentence; the AI drafts the feed.

Open the new feed under **Your Feeds**. Remove anything too broad and add the customer's own products or suppliers.

The generated feed is a starting point. Trim it before you alert on it.

Each feed has an RSS URL and a bell for alerts.

The RSS URL works in any reader or tool that reads [RSS 2.0](https://www.rssboard.org/rss-specification).

## Alerts, digests and keys

Set these up while switched to the customer.

| What | How |
| --- | --- |
| Alerts | The bell on a feed turns it into a rule that follows the feed. Rules built under Alerts are the customer's. See Alerts. |
| Asset list | Import the customer's RMM export under My Assets. See My Assets. |
| Ransomware monitoring | Watch the customer's domain and key suppliers, 250 per customer. See Ransomware monitoring. |
| Branded digests | Feed Digest Subscriptions on the Customers page sends a daily digest from a customer's feed to their people, with their logo. |
| API keys | Mint a key bound to one customer from its row on the Customers page. It only ever sees that customer's feeds and alerts. |

### How bound keys work

The binding is stored with the key on ThreatCluster's side, not sent by the caller. A request for feeds, alerts or customer settings that names any other customer, or none, is refused with a 403.

Shared data such as stories, indicators, CVEs and leak-site listings is the same for every key.

## What are the limits?

- All customers is read-only. Switch to one customer to change anything.
- Credits are pooled: 10,000 a day for the platform plus 10,000 for each managed customer, at 600 requests a minute.
- Ransomware monitoring allows 250 watches per customer, on top of 250 for your own account.

To work on your own account again, switch back to **Personal** in the avatar menu.

## FAQ

How much does a managed customer cost?
Business is from $199 a month for the platform, plus $59 a month for each customer. Each customer adds 10,000 API credits a day to a pooled daily budget, on top of the platform's 10,000.

Can I give a customer an API key that only sees its own data?
Yes. Mint a key bound to one customer from its row on the Customers page; it only ever sees that customer's feeds and alerts.

Can I send a customer a branded digest?
Yes. Under Feed Digest Subscriptions on the Customers page, send a daily digest from a customer's feed to their people, with their logo.

How many companies can I watch for ransomware for each customer?
250 domains or company names for each managed customer, on top of the 250 for your own account on Business.

---
Canonical: https://threatcluster.io/guides/customer-feeds  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
