# Get started: watch your stack or call the API

> What happens after you sign up to ThreatCluster: watch your stack, suppliers and sector, or make your first API call. Both are free and take two minutes.

Choose to watch your stack or build with the API; both are free and take a couple of minutes.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 27 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Sign up free](https://threatcluster.io/auth/login?signup=1) · [API overview](https://threatcluster.io/api)

## Watch or build?

What are you here for? You can take the other path at any time.

The two doors.

| Path | Pick it if you want |
| --- | --- |
| Watch your stack, suppliers and sector | A feed of the security news that touches you, a daily digest and alerts |
| Build with the API | The data in your own tools: a SIEM, a script, an AI agent or an automation |

## Watch your stack

### Suggested watches

If we can read your company's website from your email domain, the first screen suggests your company, products, sector and country. Untick anything wrong, or use another website.

Suggestions come from the home page (and the about page when the home page says little). A product or supplier is only suggested when its name appears there.

### Pick your own

The picker lists the most active products, suppliers, sectors, countries and ransomware groups. Search covers over 150,000 more, including threat actors, malware, campaigns and CVEs.

Four picks: a product, a sector, a country and a ransomware group.

### Start watching

My Feed shows the matching stories and the daily digest emails them each morning. Free keeps three watches active; extras are saved, paused, until you upgrade.

Change watches under [Settings → My Feeds](https://threatcluster.io/settings/feeds).

## Build with the API

Five short steps, shown along the top of the page.

### 1. Your key

A free key is made for you and shown once, so copy it somewhere safe. If you lose it, make a new one under [Settings → API](https://threatcluster.io/settings/api).

The key is shown once, in full, when it is made.

### 2. Your first call

Pick a request, such as the threat feed, an indicator lookup, a blocklist or exploited CVEs. Run it, then copy it as curl or Python.

The threat feed: 1 credit, the latest stories with their sources

```
curl -s "https://threatcluster.io/api/public/v1/threats" \
  -H "X-API-Key: tc_live_..."
```

 The call costs one credit and returns real data.

### 3. Your feed

Pick a few things to watch and see the request that returns only the stories about them.

Your feed over the API: every story that mentions what you watch.

### 4. Use it from your tools

Connect Claude or ChatGPT in one click, add Cursor or VS Code with their own key, or copy code for Python, curl, Postman or n8n.

Editors and agents connect over the [Model Context Protocol](https://modelcontextprotocol.io/). See [the AI agent guide](https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence) and Anthropic's [guide to connectors in Claude](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp).

Claude and ChatGPT connect with a sign-in; editors get their own key.

### 5. What Starter adds

On a free account, the last step works out what Starter would add from your own usage. On a paid plan it suggests what to build next.

The case for Starter, from your account's own numbers.

## Free and Starter

|  | Free, $0 | Starter, $19 a month |
| --- | --- | --- |
| API credits | 100 a day | 1,000 a day |
| Requests a minute | 30 | 120 |
| History | Last 7 days | 90 days |
| Rows per request | 10 | 50 |
| Records | Trimmed: short summary, 3 timeline events | Full records and analysis |
| Watches in your feed | 3 active | Unlimited |
| Alert rules | — | 5 |

Growth and Business are on the pricing page.

## What if something goes wrong?

| Problem | Fix |
| --- | --- |
| No suggestions | Your email is on a free provider, or your website cannot be read. Pick watches from the picker or search. |
| Lost key | Make a new one under Settings → API and delete the old one. |
| More than three watches on Free | The extras are saved and paused, and come back if you upgrade. |
| Out of credits | The free 100 reset daily. Empty results are refunded. |

## Afterwards

- Take the other path in [onboarding](https://threatcluster.io/onboarding) at any time.
- Get told when something happens: [alerts](https://threatcluster.io/guides/alerts), [your asset list](https://threatcluster.io/guides/my-assets), [ransomware monitoring](https://threatcluster.io/guides/ransomware-monitoring).
- Security for clients: [customer feeds](https://threatcluster.io/guides/customer-feeds).
- Every endpoint: the [API reference](https://threatcluster.io/about/api-reference), with code for your stack in [get started](https://threatcluster.io/get-started).

## FAQ

Is ThreatCluster free to start?
Yes. The free plan gives 100 API credits a day and 7 days of history, with no card, and keeps three watches active.

Can I take the other path later?
Yes. Come back to onboarding at any time to take the other path, or to start your watches again from scratch.

What if I lose my API key?
The key is shown once, when it is made. Create a new one under Settings → API.

What does Starter add?
Starter costs $19 a month and adds 1,000 credits a day, more rows per request, 90 days of history and 120 requests a minute.

---
Canonical: https://threatcluster.io/guides/getting-started  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
