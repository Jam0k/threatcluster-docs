# Splunk threat intelligence feed

> Pull the ThreatCluster IOC feed into Splunk with a scripted input, or load it as a CSV lookup and match your logs with inputlookup. Get a free key.

Index ThreatCluster indicators with a scripted input, or match your logs against a CSV lookup.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Splunk scripted inputs](https://help.splunk.com/en/splunk-enterprise/developing-views-and-apps-for-splunk-web/10.6/build-scripted-inputs/setting-up-a-scripted-input)

## What do I need?

| Key needed | Any plan. A free key gets a 10-indicator sample per pull; the full feed is Starter and up. |
| --- | --- |
| Cost | Each pull costs 3 credits. Hourly polling is 72 credits a day, inside the free 100. |
| Routes | A scripted input that indexes JSON, or a CSV lookup |
| Restart | Enabling a scripted input needs a Splunk restart |

| Both routes | An API key from Settings → API, sent in an X-API-Key header to https://threatcluster.io/api/public/v1 |
| --- | --- |
| Scripted input | Filesystem access to Splunk Enterprise or a deployable app. The script lives in $SPLUNK_HOME/etc/apps/<app>/bin/. |
| CSV lookup | A role with the upload_lookup_files capability, if you upload through Splunk Web |

## Setup: scripted input

### 1. Write the script

$SPLUNK_HOME/etc/apps/<app>/bin/threatcluster_feed.sh

```
#!/bin/sh
curl -s -H "X-API-Key: YOUR_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/feed?format=json&hours=1"
```

 Make it executable with `chmod +x`. `hours=1` matches the hourly interval; `hours=24` would index each indicator about 24 times.

### 2. Add the input

$SPLUNK_HOME/etc/apps/<app>/local/inputs.conf (interval in seconds)

```
[script://$SPLUNK_HOME/etc/apps/<app>/bin/threatcluster_feed.sh]
disabled = false
interval = 3600
index = threat_intel
sourcetype = threatcluster:iocs
```

### 3. Restart Splunk

Splunk Web can also manage scripted inputs, but the page differs by version. The config file route is stable.

### 4. Search the events

Each event is one JSON response; `spath` pulls out the IOC array.

```
index=threat_intel sourcetype=threatcluster:iocs
| spath path=iocs{} output=ioc
| mvexpand ioc
| spath input=ioc
```

## Setup: CSV lookup blocklist

### 1. Pull the feed as CSV

```
curl -s -H "X-API-Key: YOUR_KEY" \
  "https://threatcluster.io/api/public/v1/iocs/feed?format=csv" \
  -o threatcluster_iocs.csv
```

 The columns are `type,value,confidence,reason`.

### 2. Load it into Splunk

Once: **Settings > Lookups > Lookup table files > Add new**, then create a lookup definition from it. To keep it fresh, run the curl from cron into your app's `lookups` directory.

### 3. Match your logs

Proxy traffic to known bad domains

```
index=proxy
  [ | inputlookup threatcluster_iocs.csv
    | search type=domain
    | rename value AS dest_host
    | fields dest_host ]
```

## Worked example

```
GET https://threatcluster.io/api/public/v1/iocs/feed?format=csv
X-API-Key: YOUR_KEY

type,value,confidence,reason
domain,acrobatreaderonline.com,high,Used as a malicious site impersonating Adobe Acrobat Reader.
domain,bookcheckarrival-gueststayhotel.com,high,Indicates attacker-controlled phishing domain targeting hotel reservations.
domain,browser-app.com,high,Domain used in a malicious browser extension campaign
domain,case-apple.com,high,Used in phishing scams impersonating Apple
domain,ccleanerwind.top,high,Identified as attacker-controlled domain for malware distribution
```

 A real response from the CSV endpoint, trimmed.

Every feed parameter is on the [formats page](https://threatcluster.io/formats). `format=txt` gives a plain one-per-line blocklist.

## What does it cost?

| Each pull | 3 credits for /iocs/feed or /iocs/export. Empty pulls are refunded. |
| --- | --- |
| Hourly input | 24 pulls a day, 72 credits |
| Free key | 100 credits a day, 30 requests a minute, 7 days of lookback (hours above 168 is clamped) |
| Free feed | The 10 newest high-confidence indicators from the last 7 days per pull |
| Full feed | Starter and up, see pricing |

Endpoint reference: [API reference](https://threatcluster.io/about/api-reference) and the [OpenAPI document](https://threatcluster.io/api/public/v1/docs).

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Splunk docs: setting up a scripted input](https://help.splunk.com/en/splunk-enterprise/developing-views-and-apps-for-splunk-web/10.6/build-scripted-inputs/setting-up-a-scripted-input)
- [Splunk docs: inputs.conf](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.6/configuration-file-reference/10.6.0-configuration-file-reference/inputs.conf)
- [Splunk docs: define a CSV lookup](https://help.splunk.com/en/splunk-enterprise/manage-knowledge-objects/knowledge-management-manual/10.6/use-lookups-in-splunk-web/define-a-csv-lookup-in-splunk-web)

## FAQ

Scripted input or CSV lookup: which should I use?
Use the scripted input to keep a history of indicators as events. Use the CSV lookup when you only want the current list to match logs against with inputlookup.

Does a free key work with Splunk?
Yes, but each pull returns the 10 newest high-confidence indicators from the last 7 days. The full feed is Starter and up.

Why does nothing arrive after I add the input?
Scripted inputs need a Splunk restart, and the script must be executable and live in the app's bin directory.

What does hourly polling cost?
24 pulls at 3 credits, 72 credits a day. Pulls that return nothing are refunded.

## Related

[SIEM IOC enrichment script · →](https://threatcluster.io/build/siem-ioc-enrichment) · [TAXII 2.1 guide · →](https://threatcluster.io/integrations/taxii)

---
Canonical: https://threatcluster.io/integrations/splunk  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
