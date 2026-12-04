# Import threat intelligence into OpenCTI

> Import ThreatCluster incidents into OpenCTI as STIX 2.1 bundles with reports, indicators, actors and relationships. Run it on a schedule with pycti.

Pull each new incident as a STIX 2.1 bundle and import it into OpenCTI with pycti.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [pycti on GitHub](https://github.com/OpenCTI-Platform/client-python) · [TAXII instead](https://threatcluster.io/integrations/taxii)

## What do I need?

| Key needed | Any plan; hourly runs fit Starter, daily runs fit the free key |
| --- | --- |
| Cost | GET /threats 1 credit, each STIX bundle 3 credits |
| Client | pycti, with a Connector or Administrator token |
| Format | STIX 2.1 bundles with relationships |

- A ThreatCluster API key from **Settings → API**, sent in an `X-API-Key` header
- An OpenCTI API token with the Connector or Administrator role
- The pycti client: `pip install pycti`

## Setup: scheduled import

### 1. List new incidents

```
curl -H "X-API-Key: YOUR_KEY" \
  "https://threatcluster.io/api/public/v1/threats?time_filter=24h&limit=10"
```

### 2. Fetch each as STIX

```
curl -H "X-API-Key: YOUR_KEY" \
  "https://threatcluster.io/api/public/v1/threats/CLUSTER_ID/stix" -o bundle.json
```

 The bundle is TLP-marked. The report's `external_references` link to the cluster page and the source articles.

### 3. Import with pycti

```
from pycti import OpenCTIApiClient
import json, os, requests

octi = OpenCTIApiClient(os.environ["OPENCTI_URL"], os.environ["OPENCTI_TOKEN"])
tc = requests.Session(); tc.headers["X-API-Key"] = os.environ["TC_KEY"]
base = "https://threatcluster.io/api/public/v1"

for t in tc.get(f"{base}/threats", params={"time_filter": "24h", "limit": 10}).json()["threats"]:
    bundle = tc.get(f"{base}/threats/{t['cluster_id']}/stix").json()
    octi.stix2.import_bundle_from_json(json.dumps(bundle), update=True)
    print("imported", t["ai_title"])
```

 Object ids are deterministic, so a re-import updates a cluster in place.

### 4. Schedule it

Run it hourly from cron or as a custom external-import connector. Clusters with new reporting come back in the list and re-import cleanly.

## Setup: one-off import

Download one bundle with the curl above, then use **Data → Import** in OpenCTI. It accepts a STIX 2.1 JSON file.

## What arrives

| STIX object | Content |
| --- | --- |
| report | One per incident, with the summary as its description |
| indicator | A pattern for each validated domain, IP, URL and hash |
| threat-actor, malware, vulnerability, identity | The named entities |
| relationship | Links such as uses, targets and indicates, inferred from the reporting |
| marking-definition | The TLP on every object |

## What does it cost?

| GET /threats | 1 credit |
| --- | --- |
| Each /stix bundle | 3 credits |
| Free key | 100 credits a day, last 7 days. Run it daily. |
| Starter | Fits an hourly run over 25 incidents |

Endpoint reference: [threats endpoints](https://threatcluster.io/about/api-reference/threats). Format matrix: [formats](https://threatcluster.io/formats). Plans: [pricing](https://threatcluster.io/pricing).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [OpenCTI docs](https://docs.opencti.io/latest/)
- [OpenCTI docs: import from files](https://docs.opencti.io/latest/usage/import-files/)
- [pycti client on GitHub](https://github.com/OpenCTI-Platform/client-python)
- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)

## FAQ

Will re-importing duplicate objects in OpenCTI?
No. Object ids are deterministic, so re-importing a cluster updates it.

How often should the import run?
Hourly is enough on Starter. On a free key, with 100 credits a day, run it daily.

Can I import a single incident by hand?
Yes. Download its bundle and use Data, Import in OpenCTI, which accepts a STIX 2.1 JSON file.

## Related

[TAXII 2.1 guide · →](https://threatcluster.io/integrations/taxii) · [SIEM IOC enrichment script · →](https://threatcluster.io/build/siem-ioc-enrichment)

---
Canonical: https://threatcluster.io/integrations/opencti  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
