# Threat intelligence feed over STIX 2.1 and TAXII 2.1

> A read-only TAXII 2.1 server of validated STIX 2.1 indicators: discovery URL, collection ids, auth, filters and curl examples, plus STIX per incident.

Point any TAXII 2.1 client at the discovery URL below and use an API key on Starter or above as the password.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 30 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[See plans](https://threatcluster.io/pricing) · [TAXII integration](https://threatcluster.io/integrations/taxii) · [Sentinel guide](https://threatcluster.io/guides/threat-intelligence-microsoft-sentinel)

## STIX and TAXII

[STIX](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html) is the format for threat intelligence and [TAXII](https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html) is the protocol for fetching it, both open standards from OASIS.

TAXII 2.1 has been an OASIS Standard since 10 June 2021, and STIX 2.1 was approved the same year. Both replaced the older 1.x and 2.0 versions.

## Connection details

```
Discovery URL:  https://threatcluster.io/api/public/v1/taxii2/
API root URL:   https://threatcluster.io/api/public/v1/taxii2/v1/
Username:       anything, for example taxii
Password:       your ThreatCluster API key
```

 The key can also go in an `X-API-Key` header. The server is read-only and speaks `application/taxii+json;version=2.1`.

It needs a key on the Starter plan or above ([pricing](https://threatcluster.io/pricing)); free keys get a 403.

## Collections

| Collection | ID | Contents | Use it for |
| --- | --- | --- | --- |
| High confidence (start here) | 4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23 | Indicators with confidence 85 | Detection, alerting and blocking |
| All validated | a17c5d90-82ef-4b36-b1d4-29e6f3a07c58 | High plus medium confidence (60) | Enrichment, not blocking |

### By category

One high-confidence collection per category. The ids never change.

```
Command and control   4a8c4260-df49-55ac-9ed3-f89013342173
Malware               9b038be6-fb06-5467-bbd4-54a00369ae74
Data exfiltration     2fa4cd1c-36a2-50ff-8b6f-4289d8766308
Botnets               df325737-9c8e-50d0-955b-af3ef23f2bf7
Exploit delivery      cf50e650-f268-530c-8065-0ecb1e77b654
Supply chain          46e5e6cc-cfaf-5fe1-b0c7-5ac85cd2cbdf
Phishing              c86edca1-21e9-5a34-8ed7-e63d47ac266d
Scams and fraud       b0123883-cf4b-5a2d-a1de-efab6a20e1c9
Crypto theft          4cc3c393-4ced-5bfd-a45c-3fa80ab3d40f
Malvertising          97add678-7251-5846-bb6e-b87aaaa0e5a4
Fake software         97274060-5f28-5d25-9417-d9bad3ad79b3
Traffic distribution  f1a72e50-6ddd-5d24-b52b-5ce9b22fe17e
Ransomware            b0adc372-91a8-5a6b-a8db-18d3e8491ad0
Cryptomining          db39cc29-5ba4-5f77-ba0d-d26b0b5c4620
Cybercrime forums     a5eaea44-88a1-5bd6-a592-d893acba6e7e
Illicit services      6dea7ccd-2619-51e8-b94e-80f1239f06a0
Spyware               8f726a46-2f37-5c9d-bc8e-f8ec63f106b6
Abused services       287c944e-f507-55b9-8f2a-4147fcee88ab
Dynamic DNS           33546e27-04ab-5a7a-87cf-f56bb6813d9d
Proxies and tunnels   1142b3e8-7933-510b-86c6-d10bfffda352
Bulletproof hosting   223b4cf1-bebe-5c9e-a980-13780b2dfd18
Scanners              bef9646f-676b-59f9-95df-c883cb1b4c0d
Callback testing      b447ccf8-4628-569b-883e-65c81f40303d
Influence operations  8830cbe2-8863-575f-ac2c-1c0dc852acd2
Other                 8fff8468-532d-5b66-b06e-3648a630d29e
```

 Low-confidence indicators are shown on the website only and are never exported.

## Try it with curl

Discovery and the collection list are free. Each page of objects costs 3 credits.

```
# Discovery, then the collections
curl -u "taxii:$TC_KEY" -H "Accept: application/taxii+json;version=2.1" \
  https://threatcluster.io/api/public/v1/taxii2/
curl -u "taxii:$TC_KEY" -H "Accept: application/taxii+json;version=2.1" \
  https://threatcluster.io/api/public/v1/taxii2/v1/collections/

# Objects added since a time, 100 per page
ROOT=https://threatcluster.io/api/public/v1/taxii2/v1
ID=4f8e2a61-3c7b-4d19-9a52-6b0e1f7c8d23
curl -u "taxii:$TC_KEY" -H "Accept: application/taxii+json;version=2.1" \
  "$ROOT/collections/$ID/objects/?added_after=2026-11-29T00:00:00.000Z&limit=100"
```

### Filters

| Filter | What it does |
| --- | --- |
| added_after | Only objects added after this time (RFC 3339, UTC) |
| limit | Objects per page, up to 1,000 |
| next | The paging token from the previous response |
| match[id] | One or more object ids |
| match[type] | Object type, such as indicator |
| match[version] | Which versions of each object to return |
| match[spec_version] | STIX specification version |

The `manifest` and single-object endpoints work as the specification describes.

### Without a key

```
$ curl -s -i -H "Accept: application/taxii+json;version=2.1" \
  https://threatcluster.io/api/public/v1/taxii2/ | grep -i '^HTTP\|^content-type\|^www-auth\|^{'
HTTP/2 401
content-type: application/taxii+json;version=2.1
www-authenticate: Basic realm="ThreatCluster TAXII"
{"title":"Authentication required","http_status":"401","description":"Send your ThreatCluster API key as the Basic auth password."}
```

 The live discovery endpoint with no key. The other requests need a key on Starter or above, so only this one was captured. Run on 1 December 2026.

## How many indicators are there?

On 1 December 2026 the keyless public files listed 663 domains, 180 IP addresses and 910 file hashes. They hold high-confidence indicators from the last 30 days, with shared services left out.

The TAXII collections reach back 90 days. Today's counts are on [/iocs](https://threatcluster.io/iocs).

## What does an indicator look like?

```
{
  "type": "indicator",
  "spec_version": "2.1",
  "id": "indicator--…",
  "created_by_ref": "identity--2d6b1f0e-7c44-5a1b-9e3d-8f1a6c2b7d90",
  "name": "domain: login-example.invalid",
  "indicator_types": ["malicious-activity"],
  "pattern": "[domain-name:value = 'login-example.invalid']",
  "pattern_type": "stix",
  "valid_from": "2026-11-20T09:14:00.000Z",
  "valid_until": "2027-02-27T16:02:00.000Z",
  "confidence": 85,
  "labels": ["threatcluster", "domain", "phishing"],
  "object_marking_refs": ["marking-definition--94868c89-83c2-464b-929b-a1a8aa3c8487"],
  "description": "Why the indicator was kept"
}
```

- IPv4 and IPv6 addresses, domains, and MD5, SHA-1 and SHA-256 hashes from reporting in the last 90 days.
- Ids are stable: a re-sighted indicator comes through as a new version of the same object.
- Crypto wallets are left out because STIX 2.1 has no standard object for them.

## Clients with set-up steps

| Client | How it connects | Steps |
| --- | --- | --- |
| Microsoft Sentinel | The built-in Threat Intelligence - TAXII connector | Sentinel guide |
| Elastic | The Custom Threat Intelligence integration's TAXII input | TAXII page |
| OpenCTI | Data ingestion → TAXII feeds, with basic authentication | TAXII page |
| MISP and Splunk | The feeds and API, not TAXII | MISP, Splunk |
| DNS filters and firewalls | The keyless plain-text files | Free domain blocklist |

## STIX without TAXII

Two API endpoints return STIX 2.1 bundles directly.

| Endpoint | Returns |
| --- | --- |
| GET /iocs/feed?format=stix | The indicator feed as one bundle. Free keys get a 10-indicator sample. |
| GET /threats/{id}/stix | One incident: a Report, its Indicators, and the Threat Actor, Malware, Vulnerability and Identity objects it names, with relationships |

Both are in the [API reference](https://threatcluster.io/about/api-reference). Keys come from the [API page](https://threatcluster.io/api).

## FAQ

Does ThreatCluster support TAXII 2.1?
Yes. A read-only TAXII 2.1 server at https://threatcluster.io/api/public/v1/taxii2/ serves high-confidence, all-validated and per-category collections, with your API key as the Basic auth password.

What STIX objects does it serve?
STIX 2.1 indicators for IP addresses, domains and file hashes (MD5, SHA-1, SHA-256), plus the ThreatCluster identity. Full incident bundles with reports, threat actors, malware and vulnerabilities come from the API's STIX export.

Which tools can read it?
Any TAXII 2.1 client. Set-up steps exist for Microsoft Sentinel's TAXII connector, Elastic's Custom Threat Intelligence integration and OpenCTI's TAXII feeds.

---
Canonical: https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
