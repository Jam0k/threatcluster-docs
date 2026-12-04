# TAXII 2.1 threat intelligence server

> Connect Microsoft Sentinel, Elastic, OpenCTI or any TAXII 2.1 client to ThreatCluster with a URL, a collection id and your API key. No package to install.

Point any TAXII 2.1 client at ThreatCluster and pull validated indicators as STIX 2.1, with nothing to install.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[See plans](https://threatcluster.io/pricing) · [TAXII 2.1 spec](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html)

## What do I need?

| Key needed | Starter, Growth or Business. Free keys get a 403. |
| --- | --- |
| Cost | Each objects or manifest page 3 credits; discovery and collection lists free |
| Collections | High confidence (for detection) and all validated (for enrichment) |
| Window | Indicators seen in reports in the last 90 days |

An API key on Starter, Growth or Business, from **Settings → API**.

## Connection details

```
Discovery URL:  https://threatcluster.io/api/public/v1/taxii2/
API root URL:   https://threatcluster.io/api/public/v1/taxii2/v1/
Username:       anything, for example taxii
Password:       your ThreatCluster API key
```

 The key can also go in an `X-API-Key` header if your client takes custom headers.

## Collections

| Collection | Use | ID |
| --- | --- | --- |
| High confidence | Detection and blocking. Start here. | 4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23 |
| All validated | Enrichment. Adds medium confidence. | a17c5d90-82ef-4b36-b1d4-29e6f3a07c58 |

Low-confidence indicators stay on the website and are never exported.

## Setup: Microsoft Sentinel

### 1. Install the connector

In **Content hub**, install the Threat Intelligence solution. Then open **Data connectors** and pick the TAXII connector.

### 2. Enter the details

Add a friendly name, the API root URL, a collection id, the username and the password.

### 3. Poll hourly

The collection refreshes every 15 minutes at most and most hours add few indicators.

## Setup: Elastic

### 1. Add the integration

In Kibana, add **Custom Threat Intelligence** to an agent policy and choose the TAXII input.

### 2. Turn on TAXII 2.1

Select **Enable TAXII 2.1** and enter the basic auth username and password.

### 3. Set the URL

```
{api root}collections/{collection id}/objects/
```

## Setup: OpenCTI

Under data ingestion, open **TAXII feeds** and add a feed. Use the API root URL as the server, pick a collection id and set basic auth with the details above.

The Sentinel, Elastic and OpenCTI steps follow each vendor's docs and have not been run end to end. If a menu differs, tell us at [corrections](https://threatcluster.io/corrections).

## Try it with curl

```
ROOT=https://threatcluster.io/api/public/v1/taxii2/v1
ID=4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23

curl -u "taxii:$TC_KEY" \
  -H "Accept: application/taxii+json;version=2.1" \
  "$ROOT/collections/$ID/objects/?limit=2"
```

## What arrives

One STIX 2.1 indicator per IP, domain or file hash, with its confidence, the reason and a TLP:CLEAR marking.

| IDs | Stable for life, so a client updates an indicator in place |
| --- | --- |
| Re-sightings | modified and the date added move to the latest report, so it arrives as a new version |
| Window | Indicators seen in the last 90 days, each with valid_until 90 days after its latest sighting |
| Filters | added_after, limit (up to 1,000), next, match[id], match[type], match[version], match[spec_version] |
| Not included | Crypto wallets (no STIX 2.1 object; see the IOC endpoints), incidents, leak-site victims and CVEs (see the API) |

## What does it cost?

| Objects or manifest page | 3 credits |
| --- | --- |
| Discovery, API root, collection list | Free |
| Hourly polling | About 72 credits a day, plus one page per 1,000 new indicators |
| Free keys | 403 |

Format details: [formats](https://threatcluster.io/formats). Plans: [pricing](https://threatcluster.io/pricing).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [TAXII 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html)
- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)
- [Microsoft Learn: Sentinel TAXII connector](https://learn.microsoft.com/en-us/azure/sentinel/connect-threat-intelligence-taxii)
- [Elastic docs: Custom Threat Intelligence integration](https://www.elastic.co/docs/reference/integrations/ti_custom)

## FAQ

Which collection should I use?
High confidence for detection and blocking. All validated adds medium confidence and suits enrichment.

Which TAXII clients have you tested?
The Sentinel, Elastic and OpenCTI steps follow each vendor's documentation; they have not been run end to end in each product. If a step differs from what you see, tell us at threatcluster.io/corrections.

Does a free key work?
No. Free keys get a 403 from the TAXII server. Use the REST IOC feed instead.

What does hourly polling cost?
About 72 credits a day, plus one page for every 1,000 new indicators.

## Related

[Sentinel guide · →](https://threatcluster.io/integrations/sentinel) · [IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export)

---
Canonical: https://threatcluster.io/integrations/taxii  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
