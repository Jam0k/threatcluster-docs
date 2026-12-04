# Microsoft Sentinel threat intelligence feed

> Push ThreatCluster indicators into Microsoft Sentinel every hour with a Logic App and the STIX upload API. Start with a free API key.

Push ThreatCluster indicators into Sentinel every hour with a Logic App and the STIX upload API.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Upload API docs](https://learn.microsoft.com/en-us/azure/sentinel/stix-objects-api) · [TAXII instead](https://threatcluster.io/integrations/taxii)

## What do I need?

| Key needed | Any plan. A free key gets a 10-indicator sample per pull; the full feed is Starter and up. |
| --- | --- |
| Cost | Each pull costs 3 credits. Hourly polling is 72 credits a day, inside the free 100. |
| Route | Logic App every hour, then the Sentinel upload API (preview) |
| Simpler on paid plans | The TAXII connector, with no app registration |

### ThreatCluster

An API key from **Settings → API**. Requests go to `https://threatcluster.io/api/public/v1` with the key in an `X-API-Key` header.

### Azure

- Permission to register a Microsoft Entra application
- The **Microsoft Sentinel Contributor** role for that app on the workspace
- Your Log Analytics workspace ID

The upload API is in preview, version `2024-02-01-preview`.

## How do I set it up?

### 1. Register an Entra app

Note the application (client) ID on its **Overview** tab and create a client secret.

### 2. Assign the role

Open your workspace under **Log Analytics workspaces**, then **Access control (IAM)** > **Add role assignment**. Pick **Microsoft Sentinel Contributor** and search for your app by name, as Entra apps are not listed by default.

### 3. Create a Logic App

Give it a **Recurrence** trigger set to every 1 hour.

### 4. Pull the feed as STIX

```
GET https://threatcluster.io/api/public/v1/iocs/feed?format=stix&hours=24
X-API-Key: YOUR_KEY
```

 The response is a STIX 2.1 bundle with one `indicator` per IOC. Each has `pattern`, `pattern_type`, `valid_from`, `confidence` and a `description` giving the reason.

### 5. Upload the objects

Use only the action **Threat Intelligence - Upload STIX Objects (Preview)**. Microsoft says the other 2 threat intelligence actions fail with this endpoint.

```
POST https://api.ti.sentinel.azure.com/workspaces/{workspaceId}/threat-intelligence-stix-objects:upload?api-version=2024-02-01-preview
Authorization: Bearer <Entra access token>
Content-Type: application/json

{
  "sourcesystem": "ThreatCluster",
  "stixobjects": [ ...the objects array from the feed response... ]
}
```

 The API takes at most 100 objects per request and 100 requests per minute, so chunk large pulls.

### 6. Check it arrived

Within a few minutes the indicators show on Sentinel's **Threat intelligence** page and in the `ThreatIntelIndicators` table. Sentinel leaves the Azure portal for the Defender portal after 31 March 2027; the API stays the same.

### 7. Match it against sign-ins

```
ThreatIntelIndicators
| where SourceSystem == "ThreatCluster" and IsActive == true
| where ObservableKey == "ipv4-addr:value"
| summarize by IPAddress = ObservableValue
| join kind=inner (SigninLogs | where TimeGenerated > ago(1d)) on IPAddress
| project TimeGenerated, UserPrincipalName, IPAddress, AppDisplayName
```

 Lists the last day's sign-ins from any IP on the ThreatCluster feed.

## Worked example

Test your key with the JSON feed before you build the Logic App.

```
GET https://threatcluster.io/api/public/v1/iocs/feed?format=json
X-API-Key: YOUR_KEY

{
  "iocs": [
    {
      "type": "domain",
      "value": "acrobatreaderonline.com",
      "confidence": "high",
      "reason": "Used as a malicious site impersonating Adobe Acrobat Reader."
    },
    {
      "type": "domain",
      "value": "bookcheckarrival-gueststayhotel.com",
      "confidence": "high",
      "reason": "Indicates attacker-controlled phishing domain targeting hotel reservations."
    }
  ],
  "count": 629,
  "confidence_filter": "confirmed",
  "hours": 720
}
```

 A real response from a paid key, trimmed. A free key returns at most 10 indicators and clamps `hours` to 168.

Every feed parameter is on the [formats page](https://threatcluster.io/formats). One incident exports as a STIX 2.1 bundle via `GET /threats/{id}/stix`.

## What does it cost?

| Each pull | 3 credits for /iocs/feed, /iocs/export or /threats/{id}/stix. Empty pulls are refunded. |
| --- | --- |
| Hourly polling | 24 pulls a day, 72 credits |
| Free key | 100 credits a day, 30 requests a minute, 7 days of lookback (hours above 168 is clamped) |
| Free feed | The 10 newest high-confidence indicators from the last 7 days per pull |
| Full feed | Starter and up, see pricing |

Endpoint reference: [API reference](https://threatcluster.io/about/api-reference) and the [OpenAPI document](https://threatcluster.io/api/public/v1/docs).

## Upload API or TAXII connector

|  | Upload API (this guide) | TAXII connector |
| --- | --- | --- |
| Plan | Any plan; a free key gets a 10-indicator sample per pull | Starter, Growth or Business; free keys get a 403 |
| Setup | An Entra app registration and a Logic App | The TAXII data connector, with no app registration |
| Control | You choose the filters and the schedule in the Logic App | Sentinel polls the collection you pick |

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Microsoft Learn: import threat intelligence with the upload API](https://learn.microsoft.com/en-us/azure/sentinel/stix-objects-api)
- [Microsoft Learn: threat intelligence in Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/understand-threat-intelligence)
- [Microsoft Learn: register an Entra application](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app)
- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)

## FAQ

Does a free key work with Sentinel?
Yes, but each pull returns a sample: the 10 newest high-confidence indicators from the last 7 days. The full feed is Starter and up.

Should I use this or the TAXII connector?
On a paid plan the TAXII connector is simpler: no app registration and no script. Use the upload API when you want to control what gets uploaded.

How many indicators can one upload carry?
The upload API accepts at most 100 objects per request and 100 requests per minute, so split a large pull into chunks.

What does hourly polling cost?
24 pulls at 3 credits, 72 credits a day. Pulls that return nothing are refunded.

## Related

[SIEM IOC enrichment script · →](https://threatcluster.io/build/siem-ioc-enrichment) · [TAXII 2.1 guide · →](https://threatcluster.io/integrations/taxii)

---
Canonical: https://threatcluster.io/integrations/sentinel  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
