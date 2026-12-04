# Explore data as CSV and JSON

> Download what threat reporting covers this week as CSV or JSON, no key needed. Entities on the move, countries named, ransomware victims by country and…

Download what threat reporting covers this week as CSV or JSON, no key needed.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 4 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [API reference](https://threatcluster.io/about/api-reference)

Everything on [/explore](https://threatcluster.io/explore) is available as a file. No key, no sign-in.

## Which files are there?

| File | What it holds | Options |
| --- | --- | --- |
| /explore.json | The whole page in one object | none |
| /explore/data/moving.csv | Entities on the move, last 7 days | type, view |
| /explore/data/countries.csv | Countries named in reporting, last 30 days | geo=victims for ransomware victims by country |
| /explore/data/activity.csv | Clusters and articles per day, last 30 days | type |

Swap `.csv` for `.json` on any `/explore/data/` file.

- **`type`**: `apt_group`, `ransomware_group`, `malware`, `vulnerability`, `tool`, `company`, `industry`, `country` or `attack_type`. Leave it out for all types.
- **`view`**: `top` (default), `rising` or `new`.

## How do I fetch one?

```
curl -s "https://threatcluster.io/explore/data/moving.csv?type=ransomware_group&view=rising"
```

```
rank,name,type,mentions_7d,change,url
1,Incransom,Ransomware group,12,+999%,https://threatcluster.io/entities/ransomware-group/Incransom
```

The whole page as JSON:

```
curl -s https://threatcluster.io/explore.json | jq '.countries.ransomware_victims[:3]'
```

## What do the countries mean?

**Mentioned** counts every country named in reporting, so attacker origins such as Russia or China rank high. **Ransomware victims** counts organisations that leak sites list as victims, by country. Those are the gangs' claims, not confirmed breaches.

## Is there a history?

Every day at 06:15 UTC the files are committed to [Jam0k/cyber-threat-intelligence-data](https://github.com/Jam0k/cyber-threat-intelligence-data) on GitHub: one folder per day, plus `latest/`. Clone it to compare weeks.

## Can I get what I watch?

Yes. **For you** on /explore shows each name you watch or have on your asset list, with stories this week and last, 14 daily counts, the week's top stories and what it most appears with, plus each alert rule's matches. Signed in, download it from the page, or call the API with your key:

```
curl -s -H "X-API-Key: $TC_KEY" https://threatcluster.io/api/public/v1/me/for-you
```

It needs a key with the `feeds:read` scope. A key made for one managed customer answers for that customer.

## Can I get more than 7 days?

The 30-day window, longer history and per-story detail come with the [API](https://threatcluster.io/about/api-reference) on a Starter plan or above.

## FAQ

Do I need an API key?
No. These files are public and need no key or sign-in. They follow the 7-day view anyone sees on /explore.

How fresh is the data?
Each file is cached for an hour, so it is never more than an hour behind the page.

Can I use it in a report?
Yes, with a link back to threatcluster.io/explore. Commercial redistribution needs a licence; see the terms.

Is there a history?
Yes. A dated snapshot is committed every day at 06:15 UTC to github.com/Jam0k/cyber-threat-intelligence-data, one folder per day plus latest/.

Can I download what I watch?
Yes, signed in, from For you on /explore as CSV or JSON, or with GET /api/public/v1/me/for-you and an API key.

## Related

[CLI (tc) · →](https://threatcluster.io/docs/cli) · [Agent keys & scopes · →](https://threatcluster.io/docs/agent-keys) · [API reference · Every endpoint, parameter and response · →](https://threatcluster.io/about/api-reference)

---
Canonical: https://threatcluster.io/docs/explore-data  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
