# What you can build with the API

> Python scripts for the ThreatCluster threat intelligence API: alerts, CVE triage, IOC enrichment, reports and agent tools. Each runs on a free key.

7 runnable scripts, 95 to 156 lines of Python each. A free key runs every one.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last verified against the live API 29 September 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [Integrations](https://threatcluster.io/integrations)

## Alerting

- ### [Brand and domain dark-web monitor](https://threatcluster.io/build/brand-domain-monitor)

Are my brands or domains showing up on the dark web?

`/darkweb/keyword-hits` · 3 credits per run · 106 lines · free key

- ### [Sector ransomware watch for Slack](https://threatcluster.io/build/sector-ransomware-watch)

New dark-web ransomware victims for a sector/country, as a Slack message.

`/darkweb/ransomware/victims` `/darkweb/ransomware/victims/facets` · 2 credits per run · 134 lines · free key

## Triage

- ### [CVE triage: KEV and EPSS filter](https://threatcluster.io/build/cve-triage)

From a list of CVE ids, keep only the ones that matter right now.

`/vulnerabilities/{cve_id}` · 10 credits per run · 156 lines · free key

- ### [Exploited this week](https://threatcluster.io/build/exploited-this-week)

CVEs from the last 7 days that are in KEV or have a public exploit.

`/vulnerabilities` · 2 credits per run · 95 lines · free key

## Enrichment

- ### [IOC blocklist export](https://threatcluster.io/build/ioc-blocklist-export)

Validated malicious domains and IPs as plain blocklists.

`/iocs/export` · 3 credits per run · 116 lines · free key

- ### [SIEM indicator enrichment](https://threatcluster.io/build/siem-ioc-enrichment)

What does ThreatCluster know about this indicator?

`/entities/search` `/entities/{type}/{value}` `/threats/{slug}/iocs` · 6 credits per run · 148 lines · free key

## Agents

- ### [A lookup tool for LLM agents](https://threatcluster.io/build/agent-tool)

A tool-calling function `threatcluster_lookup(query)` for LLM agents.

`/search` · 5 credits per run · 132 lines · free key

## FAQ

Do these scripts need a paid plan?
No. Every script here runs on a free key, which has 100 credits a day and the last 7 days of data.

What do I need installed?
Python 3 and the requests package. Most scripts also come as a shell version that needs curl and jq.

How were the scripts tested?
Each one was run against the live API, and its page shows the output of that run with the date. Your output will differ as the corpus moves.

Are leak-site listings confirmed breaches?
No. The scripts that read ransomware leak sites report what a group claims. A listing is a claim, not a confirmed breach.

Is there a Markdown copy?
Yes. Append .md or .json to any script URL. This index is at /build.md.

---
Canonical: https://threatcluster.io/build  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
