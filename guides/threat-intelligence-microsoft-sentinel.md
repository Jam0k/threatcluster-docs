# Add threat intelligence to Microsoft Sentinel

> Feed validated malicious IPs, domains and file hashes into Microsoft Sentinel with its built-in TAXII connector. No platform, no script, from $19 a month.

Point Sentinel's built-in TAXII connector at ThreatCluster with a Starter key ($19 a month) and it polls validated IPs, domains and file hashes on a schedule.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 30 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[See plans](https://threatcluster.io/pricing) · [Microsoft's connector docs](https://learn.microsoft.com/en-us/azure/sentinel/connect-threat-intelligence-taxii) · [STIX and TAXII guide](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed)

## What you need

A Microsoft Sentinel workspace and permission to add data connectors.

A ThreatCluster API key on the Starter plan or above ($19 a month, [pricing](https://threatcluster.io/pricing)). Create it under [Settings → API](https://threatcluster.io/settings/api).

The connector reads STIX indicators from any [TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html) server, using the connector Sentinel already has.

## Connect the TAXII feed

1. In Sentinel, open **Content hub** and install the **Threat Intelligence** solution.
2. Open **Data connectors**, then **Threat Intelligence - TAXII**, and add a new collection.
3. Fill it in with the values below.
4. Set polling to once an hour.

```
Friendly name:  ThreatCluster high confidence
API root URL:   https://threatcluster.io/api/public/v1/taxii2/v1/
Collection ID:  4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23
Username:       taxii
Password:       your ThreatCluster API key
```

 The collection refreshes every 15 minutes at most, and most hours add few indicators. Polling more often only spends credits.

### Check the URL first

Without a key the server answers 401 and asks for the key as a Basic auth password, as the connector sends it.

```
$ curl -s -i -H "Accept: application/taxii+json;version=2.1" \
  https://threatcluster.io/api/public/v1/taxii2/ | grep -i '^HTTP\|^content-type\|^www-auth\|^{'
HTTP/2 401
content-type: application/taxii+json;version=2.1
www-authenticate: Basic realm="ThreatCluster TAXII"
{"title":"Authentication required","http_status":"401","description":"Send your ThreatCluster API key as the Basic auth password."}
```

 The live discovery endpoint with no key. With a key on Starter or above, the same request returns the discovery resource, which names the API root. Run on 1 December 2026.

### Where the indicators land

On Sentinel's **Threat intelligence** page and in the [`ThreatIntelIndicators`](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/threatintelindicators) table (`ThreatIntelligenceIndicator` on workspaces still on the older schema).

Analytics rules can then match them against your sign-in, firewall, DNS and endpoint logs.

### Match them against sign-ins

```
let tc = ThreatIntelIndicators
    | where SourceSystem startswith "ThreatCluster" and IsActive
    | where ObservableKey == "ipv4-addr:value"
    | distinct IPAddress = ObservableValue;
SigninLogs
| where TimeGenerated > ago(1d)
| join kind=inner tc on IPAddress
| project TimeGenerated, UserPrincipalName, IPAddress, AppDisplayName, ResultType
```

 Sign-ins from a ThreatCluster IP in the last day. Swap `SigninLogs` for `CommonSecurityLog` and `DestinationIP` to check firewall traffic.

| TimeGenerated | UserPrincipalName | IPAddress | AppDisplayName | ResultType |
| --- | --- | --- | --- | --- |
| 2026-12-01 09:14 | j.smith@example.com | 203.0.113.45 | Office 365 Exchange Online | 50126 |

An example row with made-up values. ResultType 50126 is a failed password.

## Which collection should I use?

| Collection | ID | Use it for |
| --- | --- | --- |
| High confidence | 4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23 | Alerting and blocking. Start here. |
| All validated | a17c5d90-82ef-4b36-b1d4-29e6f3a07c58 | Enrichment: adds medium-confidence indicators |
| Phishing | c86edca1-21e9-5a34-8ed7-e63d47ac266d | Phishing infrastructure only |
| Command and control | 4a8c4260-df49-55ac-9ed3-f89013342173 | C2 servers only |
| Ransomware | b0adc372-91a8-5a6b-a8db-18d3e8491ad0 | Ransomware infrastructure only |
| Malware | 9b038be6-fb06-5467-bbd4-54a00369ae74 | Malware infrastructure only |

The category collections are high confidence only. Every category is listed on the [STIX and TAXII guide](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed).

## What arrives

- One [STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html) `indicator` per IP address, domain or file hash, with a confidence score (85 for high, 60 for medium) and the reason it was kept.
- Indicators from reporting in the last 90 days. Each expires (`valid_until`) 90 days after its latest sighting, so stale infrastructure ages out on its own.
- Stable ids: a re-sighted indicator updates the existing one instead of creating a duplicate.
- A TLP:CLEAR marking on every object.

On 1 December 2026 the keyless public files listed 663 domains, 180 IP addresses and 910 file hashes. They hold high-confidence indicators from the last 30 days, with shared services left out.

The TAXII collections reach back 90 days. Today's counts are on [/iocs](https://threatcluster.io/iocs).

## What does it cost?

Discovery and the collection list are free, and each page of objects costs 3 credits. Every poll reads at least one page, plus one more per 1,000 new indicators.

| Polling interval | Credits a day, before new-indicator pages | Share of Starter's 1,000 |
| --- | --- | --- |
| Once a day | 3 | Under 1% |
| Every 6 hours | 12 | 1% |
| Every hour (recommended) | 72 | 7% |
| Every 15 minutes | 288 | 29% |

Each extra collection costs the same again.

## On the free plan

Free keys get a 403 from the TAXII server. To try the pipeline, a Logic App can pull the IOC feed as a STIX bundle and push it through Sentinel's [threat intelligence upload API](https://learn.microsoft.com/en-us/azure/sentinel/upload-indicators-api).

A free key gets a 10-indicator sample on each pull. The steps are on the [Sentinel integration page](https://threatcluster.io/integrations/sentinel).

## Beyond indicators

TAXII carries indicators only. For incident reporting, ransomware leak-site victims and exploited CVEs, use the [API](https://threatcluster.io/api).

To look up a single indicator from a playbook, see [check if an IP, domain or hash is malicious](https://threatcluster.io/guides/check-ip-domain-hash-malicious).

## FAQ

Can I get threat intelligence into Microsoft Sentinel without a threat intelligence platform?
Yes. Sentinel's built-in TAXII data connector reads STIX 2.1 indicators straight from ThreatCluster's TAXII 2.1 server.

How much does it cost?
The TAXII server needs the Starter plan ($19 a month), and hourly polling uses about 72 of its 1,000 daily credits. A free key can push a 10-indicator sample through Sentinel's upload API instead.

Which collection should Sentinel use?
The high-confidence collection for detection and alerting. The all-validated collection adds medium-confidence indicators for enrichment.

---
Canonical: https://threatcluster.io/guides/threat-intelligence-microsoft-sentinel  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
