# Block malicious domains with AdGuard Home

> Block confirmed malicious domains in AdGuard Home by adding the ThreatCluster domain feed as a blocklist. Four steps with screenshots, no API key needed.

Add the public ThreatCluster domain feed as a custom blocklist in four steps, with no API key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

Start the setup · [Open the domain feed](https://threatcluster.io/api/iocs/public/domains.txt) · [AdGuard Home wiki](https://github.com/AdguardTeam/AdGuardHome/wiki)

## What do I need?

| Key needed | None. The domain feed is a public text file. |
| --- | --- |
| Feed | https://threatcluster.io/api/iocs/public/domains.txt |
| Refresh | Set the filters update interval to 24 hours or less |
| Tested on | AdGuard Home 0.107.79 in Docker, 29 September 2026 |

An AdGuard Home you can sign in to. It reads the same plain domain list as Pi-hole.

## How do I set it up?

### 1. Add the feed

Open **Filters**, then **DNS blocklists**, and select **Add blocklist**, then **Add a custom list**. Name it, paste the feed address and select **Save**.

The name appears in the query log beside every lookup the list blocks.

### 2. Check the list

AdGuard Home downloads the list when you save. There is no separate update step.

387 rules read from the feed.

### 3. Test a lookup

Ask AdGuard Home for a domain from the feed and one that is not on it. Use your own address and port.

```
dig +short -p 53 @192.168.1.2 fonts.tarotfree101.top
dig +short -p 53 @192.168.1.2 example.org
```

 The blocked domain returns 0.0.0.0. The test AdGuard Home listened on port 8054.

### 4. Read the query log

Open **Query Log**. A blocked lookup is shown in red with the name of the list that blocked it.

Lookups from before the list was added are marked Processed.

## Keeping it current

Under **Settings**, then **General settings**, set **Filters update interval** to 24 hours or less. The feed changes daily.

## Worth knowing

### What is in the feed

Domains confirmed as attacker infrastructure in the last 30 days. Every one has passed validation.

### If a block is wrong

Tell us at [/corrections](https://threatcluster.io/corrections) so it comes off the feed for everyone. [Pi-hole](https://threatcluster.io/integrations/pihole) uses the same address.

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [AdGuard Home wiki: configuration](https://github.com/AdguardTeam/AdGuardHome/wiki/Configuration)
- [AdGuard Home wiki: hosts blocklists](https://github.com/AdguardTeam/AdGuardHome/wiki/Hosts-Blocklists)
- [AdGuard DNS filtering syntax](https://adguard-dns.io/kb/general/dns-filtering-syntax/)

## FAQ

Is the AdGuard Home feed the same as the Pi-hole one?
Yes. Both read the same plain list of domains at the same address.

Do I need to update the list after adding it?
No. AdGuard Home downloads the list when you save it. After that, the filters update interval decides how often it refreshes.

Which port does the test use?
Port 53, the DNS default. The screenshot was taken against a test AdGuard Home that listened on port 8054, so its command added -p 8054.

What if an entry on the feed is wrong?
Tell us at threatcluster.io/corrections. A confirmed false positive comes off the feed for everyone, and you can allow-list it locally in the meantime.

## Related

[IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export) · [Free malicious domain blocklist for DNS · →](https://threatcluster.io/guides/free-malicious-domain-blocklist-dns)

---
Canonical: https://threatcluster.io/integrations/adguard-home  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
