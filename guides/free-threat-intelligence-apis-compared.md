# Free threat intelligence APIs compared

> OTX, AbuseIPDB, GreyNoise, Pulsedive, VirusTotal and ThreatCluster free tiers side by side, as of December 2026: quotas, history, coverage and keys.

AbuseIPDB and VirusTotal have the biggest free quotas; ThreatCluster's 100 credits a day cover incidents, exploited CVEs and ransomware victims.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [ThreatCluster API](https://threatcluster.io/api)

## Comparison

Free tiers as of December 2026. They change, so check each provider's page before you commit.

| Provider | Free quota | History | What it covers | Key needed |
| --- | --- | --- | --- | --- |
| AbuseIPDB | 1,000 IP checks a day; 5 blacklist downloads a day (up to 10,000 IPs) | Reports up to 365 days back (default 30) | Crowd-sourced abuse reports on IP addresses | Yes, free account |
| VirusTotal (Public API) | 500 requests a day, 4 a minute; not for commercial products or services | Not stated on the plan page | File hashes, URLs, domains and IP addresses | Yes, free community account |
| AlienVault OTX | No quota published in the API docs; free for non-commercial use | Not stated | Community pulses; lookups for IPs, domains, hostnames, URLs, file hashes and CVEs, including passive DNS | Yes, free account |
| GreyNoise (Community) | Up to 50 lookups a week on a free account; a small daily allowance without one | Up to 10 days (listed as Recall) | Whether an IP is internet background noise or a known benign service | Optional; API key access needs a business email |
| Pulsedive | Limited per second, day and month; your exact figures are on your account page | Not stated | Risk-scored IPs, domains and URLs, plus threats and feeds | Optional; much stricter limits without one |
| ThreatCluster | 100 credits a day, every read endpoint, no card | Last 7 days (90 days on Starter, full archive on Growth) | Incidents clustered from 30,000+ sources, CVE exploitation status, ransomware leak-site victims, threat actors and validated indicators | Yes for the API; public IOC blocklists need no key |

## Sources

Every competitor figure was checked on 1 December 2026 against the provider's own page.

| Provider | Fact | Source |
| --- | --- | --- |
| AbuseIPDB | 1,000 IP checks, 100 block checks and 5 blacklist downloads of up to 10,000 IPs a day | AbuseIPDB pricing |
| AbuseIPDB | API key required; maxAgeInDays default 30, maximum 365 | AbuseIPDB API docs |
| VirusTotal | 500 requests a day, 4 a minute, account required, no commercial products or services | Public vs Premium API |
| VirusTotal | Lookup types | API v3 overview |
| AlienVault OTX | Endpoints, indicator types and API key; no rate limit published | OTX DirectConnect API docs |
| AlienVault OTX | "Free to end users for non-commercial use" | OTX end user agreement |
| GreyNoise | "Up to 50 / week" searches and "up to 10 days" of Recall on the free plan | GreyNoise pricing |
| GreyNoise | Unauthenticated daily allowance, fields returned, business email for API keys | Using the GreyNoise Community API |
| Pulsedive | Per-second, per-day and per-month limits for free accounts; figures not published, so none quoted | Pulsedive rate limits |
| Pulsedive | Keyless requests and their stricter limits | Pulsedive authentication |

## Which one should I use?

### AbuseIPDB: should I block this IP?

One call returns a confidence score and the reports behind it, up to a year back. It covers IP addresses only, and the reports are crowd-sourced.

### VirusTotal: a report on a hash, URL or domain

500 lookups a day, more than our free tier. It is non-commercial only, so it suits personal research and community work.

### AlienVault OTX: community breadth

Pulses shared by other defenders, and lookups that include passive DNS. Pulse quality depends on the author, so curating your subscriptions is your job.

### GreyNoise: targeted or mass scanning?

Nothing else here answers "is this just internet noise?" as directly. At up to 50 lookups a week, it suits triage of a few alerts.

### Pulsedive: one indicator in context

A risk score, linked threats and the feeds that list it. It works without a key at stricter limits.

### ThreatCluster: questions about events

Is this CVE exploited now, which ransomware group listed a retailer this week, who is this actor? Answers come from incidents clustered across 30,000+ sources, with source links. Agents can also query it through an MCP server.

Worked examples: [is this CVE actively exploited?](https://threatcluster.io/guides/is-this-cve-exploited) and [check if an IP, domain or hash is malicious](https://threatcluster.io/guides/check-ip-domain-hash-malicious).

## When not to use ThreatCluster

For deep per-indicator history, passive DNS or long whois records, OTX and VirusTotal go further. For IP reputation at firewall speed and in bulk, AbuseIPDB is simpler with a larger free quota.

Our free tier keeps 7 days of history, against a year of reports on AbuseIPDB. We cover incidents and do not keep long per-indicator history.

## Can I use them together?

One free stack for triaging an alert, in order. Each fits in a SOAR playbook's HTTP step.

| Step | Tool | Question |
| --- | --- | --- |
| 1 | GreyNoise | Is this IP just internet scanning? If so, drop it. |
| 2 | AbuseIPDB | What have others reported about this IP? |
| 3 | ThreatCluster | Which incidents is it in, and is the CVE being exploited? |
| 4 | OTX or VirusTotal | Wider lookups, where your use is non-commercial |

### Blocking with no key

ThreatCluster's public lists are plain text, such as `https://threatcluster.io/api/iocs/public/domains.txt` (663 domains on 1 December 2026). Use them free in your own environment; commercial redistribution needs a licence.

## ThreatCluster plans

| Plan | Price | Credits a day | History |
| --- | --- | --- | --- |
| Free | $0, no card | 100 | 7 days |
| Starter | $19 a month | 1,000 | 90 days |
| Growth | $59 a month | 5,000 | Full archive |

Business starts at $199 a month. [Pricing](https://threatcluster.io/pricing).

## FAQ

Which free threat intelligence API has the biggest free quota?
As of December 2026, AbuseIPDB (1,000 IP checks a day) and VirusTotal's Public API (500 requests a day, 4 a minute). AlienVault OTX publishes no quota in its API docs.

Can I use free threat intelligence APIs commercially?
Not always: OTX is free for non-commercial use, and VirusTotal's Public API bars commercial products and services. ThreatCluster's public feeds are free in your own environment; commercial redistribution needs a licence.

Which free API should I use to check if an IP is malicious?
AbuseIPDB for crowd-sourced abuse reports, GreyNoise to see if the IP is mass-scanning the internet, and ThreatCluster for the incidents it appeared in. Many teams use two or three.

What do you get on ThreatCluster's free plan?
100 credits a day, the last 7 days of data and every read endpoint, with no card. The public IOC blocklists need no key at all.

---
Canonical: https://threatcluster.io/guides/free-threat-intelligence-apis-compared  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
