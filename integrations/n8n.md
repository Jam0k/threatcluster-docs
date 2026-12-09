# n8n threat intelligence node

> A community node for n8n with incidents, CVEs, IOCs and ransomware leak-site victims, plus a polling trigger for new ones. Works with a free key.

A community node and polling trigger that bring ThreatCluster incidents, CVEs, IOCs and leak-site victims into n8n.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [npm package](https://www.npmjs.com/package/n8n-nodes-threatcluster) · [Source on GitHub](https://github.com/Jam0k/n8n-nodes-threatcluster)

## What do I need?

| Key needed | Any plan, including Free |
| --- | --- |
| Package | n8n-nodes-threatcluster, MIT license |
| Cost | Most calls 1 credit, Search 5, STIX and the IOC feed 3; the credential test is free |
| Tested on | n8n 2.41.3, five workflows run on 29 September 2026 |

- A ThreatCluster API key from **Settings → API**
- n8n Cloud, or self-hosted n8n with community nodes enabled (the default)
- The n8n owner account, to install the node

## How do I set it up?

### 1. Install the node

In n8n, open **Settings → Community Nodes → Install** and enter `n8n-nodes-threatcluster`. Self-hosted without the UI:

```
cd ~/.n8n/nodes
npm install n8n-nodes-threatcluster
```

 Restart n8n after a manual install.

### 2. Add the credential

**Credentials → New → ThreatCluster API**, paste the key and select **Test**. The test calls `GET /me`, which costs 0 credits.

### 3. Use it

Drop a **ThreatCluster** node or a **ThreatCluster Trigger** into a workflow and pick the credential.

## The action node

Lists come back one item per row. Each item has a _meta object with the call's cost and the credits left today.

| Resource | Operations |
| --- | --- |
| Threat Incident | Get Many, Get, Get IOCs, Get STIX, Search |
| Vulnerability | Get Many (KEV, public-exploit and severity filters), Get |
| Dark Web | Get Victims, Get Groups |
| Entity | Search, Get |
| IOC | Get Feed |
| Ask AI | Ask the Corpus, Ask About an Incident (paid plans) |
| Account | Get Credits (free) |

## A first workflow

A manual trigger, a ThreatCluster node on **Vulnerability → Get Many** with **KEV Only** on, and a Filter that keeps rows where `has_exploit` is true.

Run on 29 September 2026 in n8n 2.41.3 with version 0.1.2 of the node. 24 CVEs in CISA KEV came back and 10 of them have a public exploit.

The node's settings beside its rows. Each row is one item, so the next node needs no splitting step.

## Five workflows, run end to end

Each was built and run on 29 September 2026 in n8n 2.41.3 against the live API. Point the last node at your own tool.

Exploited CVE triage to a ticket 5 nodes, 1 credit a run
Every morning the ThreatCluster node lists CVEs that are in CISA KEV and have a public exploit. A Filter keeps the criticals, an Edit Fields node writes a ticket for each, and the last node creates it.

10 CVEs came back, 8 were critical, 8 tickets went out.

KEV Only and Has Public Exploit are both on, so the API does the first cut.

The ticket text is built from the item fields. The link at the end of each description goes to the CVE's ThreatCluster page.

Import it: [`cve-triage.json`](https://github.com/Jam0k/n8n-nodes-threatcluster/blob/main/examples/workflows/cve-triage.json)

Morning threat briefing 5 nodes, 1 credit a run
On weekdays at 07:30 the node fetches the incidents trending over the last 24 hours. A Limit node keeps the top 5 and a Code node turns them into one message.

The node returned 50 incidents, the filter kept 5 and the workflow sent 1 message.

Threat Incident, Get Many, last 24 hours, sorted by trending.

A few lines of JavaScript. Each line of the briefing carries the threat score, the number of articles behind the incident and its link.

Import it: [`morning-briefing.json`](https://github.com/Jam0k/n8n-nodes-threatcluster/blob/main/examples/workflows/morning-briefing.json)

Enrich a SIEM alert 4 nodes, 1 credit a call
The SIEM posts an alert that names a CVE. The workflow looks the CVE up, works out a priority and replies in the same request, so the SIEM can write the verdict straight onto the alert.

One alert in, one reply out.

The priority rule is one expression: P1 if the CVE is in KEV, P2 if its EPSS score is 0.1 or more, otherwise P3.

What the SIEM gets back, formatted with jq. This is the call n8n's test URL received during the run above.

Import it: [`alert-enrichment.json`](https://github.com/Jam0k/n8n-nodes-threatcluster/blob/main/examples/workflows/alert-enrichment.json)

Malware hash watchlist for EDR 5 nodes, 3 credits a run
Every 4 hours the node pulls the last day's hashes from the feed, and a Filter and Code node make a one-per-line SHA-256 list. It needs Starter or above: a free key gets a 10-indicator sample.

6 hashes in the feed that day, 3 of them SHA-256.

Each row carries the type, the value, a confidence level and the reason it was flagged.

One line of JavaScript makes the list. The count travels with it so the receiving end can check nothing was dropped.

Import it: [`hash-watchlist.json`](https://github.com/Jam0k/n8n-nodes-threatcluster/blob/main/examples/workflows/hash-watchlist.json)

Alert on each new exploited CVE 3 nodes, 1 credit a poll
The trigger node polls every 30 minutes and emits one item for each CVE that entered KEV or gained a public exploit since the last poll.

A test run emits a single sample so the workflow is not flooded with history.

Fetch Test Event pulled a critical Apache Roller CVE, rated 9.8.

The alert is two lines: what it is, and where to read about it.

Import it: [`trigger-alert.json`](https://github.com/Jam0k/n8n-nodes-threatcluster/blob/main/examples/workflows/trigger-alert.json)

## The trigger

| Event | Example filter |
| --- | --- |
| New Threat Incident | The filters /threats accepts |
| New Leak-Site Victim | Sector |
| New Exploited CVE | Severity |

On a free key, leak-site data is 24 hours behind; Starter is real time.

The trigger polls with `since` and keeps a set of seen ids. It primes itself on the first run and treats a `429` as "try again next interval".

## Worked example: ransomware watch for your sector

### 1. Trigger

**ThreatCluster Trigger**, event New Leak-Site Victim, sector Healthcare, poll every 30 minutes.

### 2. Slack message

```
New leak-site listing: {{ $json.name }}
Group: {{ $json.group }}  ·  Sector: {{ $json.sector }}  ·  {{ $json.country }}
Posted {{ $json.discovered_at }}
{{ $json.url }}
```

 Word it as a listing or a claim. A group naming an organization is not a confirmed breach.

## What does it cost?

| Call | Credits |
| --- | --- |
| Most calls | 1 |
| STIX, IOC feed | 3 |
| Search | 5 |
| Ask AI (paid plans) | 25 to 50 |
| Get Credits, credential test | 0 |

A free key's 100 credits a day cover a trigger polling every 30 minutes plus a few lookups.

| Error | What the node says |
| --- | --- |
| 401 | The key was rejected |
| 403 | Your plan does not allow it |
| 429 | The daily budget is spent; it refills at 00:00 UTC |

## The same flows in Tines

Every workflow here works in Tines with HTTP Request, Event Transform and Trigger actions, with nothing paid. Send your key in `X-API-Key` and match the time window to the schedule.

The [curl guide](https://threatcluster.io/integrations/curl) lists every endpoint, header and status code. An "IOC feed to Slack" template for a plain n8n HTTP Request node is in the [repository](https://github.com/Jam0k/n8n-nodes-threatcluster).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [n8n docs: install community nodes](https://docs.n8n.io/integrations/community-nodes/installation/)
- [Tines docs: HTTP Request action](https://www.tines.com/docs/actions/types/http-request/)

## FAQ

Does the n8n node work on n8n Cloud?
Yes. It works on n8n Cloud and on self-hosted n8n where community nodes are enabled.

Will the trigger flood my workflow on the first run?
No. It primes itself on the first run, keeps a set of seen ids, and treats a 429 as try again next interval.

Can I build the same flows in Tines?
Yes, with HTTP Request, Event Transform and Trigger actions against the same endpoints.

Is a leak-site listing a confirmed breach?
No. A listing means a ransomware group says it attacked the organization. It is a claim, not a confirmed breach, so word alerts as a listing or a claim.

## Related

[Sector ransomware watch script · →](https://threatcluster.io/build/sector-ransomware-watch) · [Alerts guide · →](https://threatcluster.io/guides/alerts)

---
Canonical: https://threatcluster.io/integrations/n8n  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
