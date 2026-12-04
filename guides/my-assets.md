# Import an asset list and alert on exploited CVEs

> Upload a CSV of hosts and software from your RMM, scanner or SIEM, confirm the vendor and product matches, and get alerts on exploited CVEs and news.

Upload a CSV from your RMM, scanner or SIEM and get alerts on exploited CVEs and news about the software in it.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 27 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Import your list](https://threatcluster.io/settings/feeds#myAssetsSection) · [CSV template](https://threatcluster.io/templates/asset-list-template.csv) · [Assets API reference](https://threatcluster.io/about/api-reference/assets)

## Upload your list

Open [Settings → My Feeds](https://threatcluster.io/settings/feeds#myAssetsSection), find **My Assets** and choose **Import asset list**. A file can be up to 2 MB and 500 assets.

The card before anything has been imported.

Columns named like `hostname`, `publisher` (or vendor), `application` (or product) and `version` are recognised. Other columns are ignored, so most exports work as they are.

```
Hostname,Publisher,Application,Version
KA-FW01,Fortinet,FortiGate FortiOS,7.2.8
KA-VPN01,Ivanti,Ivanti Connect Secure,22.7R2
KA-SRV02,Veeam Software,Veeam Backup & Replication,12.1.2
KA-SRV02,ConnectWise,ScreenConnect,23.9.8
```

 The software column is what alerts: hostnames alone give nothing to match. Runtimes, redistributables, drivers, hotfixes and language packs are skipped.

## Check the matches

As soon as the file is read, the card says how many names matched, which it could not place, and the two rules it made.

A 14-line list from 8 hosts: 22 vendor and product names, 4 of them to confirm.

Under the rules is every name the list matched, with its type. Hover over one to see the line in your file it came from.

| Match | What it means |
| --- | --- |
| Exact | The name in your file is the name ThreatCluster tracks, or one you corrected on an earlier import. |
| Best guess | Amber, with confirm. A tracked name starts with or contains yours as whole words, or is spelled similarly and shares an identifying word. Inc, Ltd and Corporation do not count. |
| Not matched | Nothing close enough. The card lists these so you can search for them yourself. |

Amber chips are best guesses. Here "FortiGate FortiOS" became Fortigate, which is right, and "Zoom Video Communications" became Cox Communications, which is not.

### Fix a guess

| Action | What it does |
| --- | --- |
| Confirm | Turns a right guess into an ordinary match. |
| Change | Search for the right product or company, or keep the text as a custom keyword. Future imports learn the correction. |
| Remove (×) | Drops a match you do not want alerts for. |

Change opens a search across every product and company ThreatCluster tracks.

The rules follow your corrections straight away.

## Which alerts does it set?

| Rule | Fires on |
| --- | --- |
| My assets: vulnerabilities | New or rescored CVEs in your vendors and products that are on CISA KEV, have a public exploit, or are in the top 5% by EPSS. This is the one that tells you to patch. |
| My assets: news | Stories scoring 60 or more about one of your products. Platforms in the news every day, such as Windows, are left to the vulnerabilities rule. |

For scale, CISA added 44 CVEs to KEV in November 2026, across every vendor (counted from [CISA's KEV JSON](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) on 1 December 2026). The rule fires only for those in your products.

**Edit rule** opens either rule in the [rule builder](https://threatcluster.io/guides/alerts) with its 30-day preview. [Is this CVE exploited?](https://threatcluster.io/guides/is-this-cve-exploited) explains each signal.

The first group is your list. Everything after it is yours to change.

Both rules alert in the app to begin with. Add email or a webhook, raise the score, add a filter or pause one; neither counts towards your plan's rule limit.

## How do I keep it current?

Each import replaces the list and rewrites only the vendors and products in each rule. Delivery, thresholds, extra conditions and pauses stay, and your default feed never changes.

**Clear imported** removes the list, its matches and both rules. For a client, switch to the customer first ([Customer feeds](https://threatcluster.io/guides/customer-feeds)) and all of it belongs to that customer.

## From the API

The same import runs over the API, so an RMM job can keep the list fresh.

| Call | Does |
| --- | --- |
| PUT /api/public/v1/assets | Replaces the list |
| GET /api/public/v1/assets | Reads it back |
| DELETE /api/public/v1/assets | Clears it |

Add `customer_id` to work on a managed customer. See the [assets API reference](https://threatcluster.io/about/api-reference/assets).

## FAQ

What file does My Assets need?
A CSV of up to 2 MB and 500 assets. Columns named like hostname, publisher, application and version are recognised, so most RMM, scanner and SIEM exports work as they are.

What triggers an alert?
The vulnerabilities rule fires on new or rescored CVEs in your products that are on CISA KEV, have a public exploit, or are in the top 5% by EPSS. The news rule fires on stories scoring 60 or more about one of your products.

Do the asset rules count towards my plan's rule limit?
No. Both alert in the app to begin with, and in the rule builder you can add email or a webhook, raise the score, add a filter or pause either one.

Are alerts matched to the versions in my list?
No. A CVE in a product you run alerts whatever version you have.

Should I import a list or build a rule?
For a handful of named products, a hand-built alert rule is quicker. For tens or hundreds, import the list.

Can I keep the list up to date automatically?
Yes. PUT /api/public/v1/assets replaces the list over the API, so an RMM job can keep it fresh; add customer_id for a managed customer.

---
Canonical: https://threatcluster.io/guides/my-assets  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
