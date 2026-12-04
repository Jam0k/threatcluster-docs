# Block malicious IPs with OPNsense

> Block confirmed malicious IPs on an OPNsense firewall with the ThreatCluster IP feed as a URL table alias. Steps with screenshots, no API key needed.

Load the public ThreatCluster IP feed into a firewall alias and block traffic to it, with no API key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

Start the setup · [Open the IP feed](https://threatcluster.io/api/iocs/public/ips.txt) · [OPNsense docs](https://docs.opnsense.org/manual/aliases.html)

## What do I need?

| Key needed | None. The IP feed is a public text file. |
| --- | --- |
| Feed | https://threatcluster.io/api/iocs/public/ips.txt |
| Refresh | The alias refreshes itself every hour |
| Tested on | OPNsense 26.7 as a virtual machine, 29 September 2026 |

An OPNsense firewall you can sign in to, with shell access for the last check.

## How do I set it up?

### 1. Create the alias

Open **Firewall**, then **Aliases**, and select the plus button. Set **Type** to **URL Table (IPs)** and paste the feed address into **Content**.

Set **Refresh Frequency** to 0 days and 1 hour. Select **Save**, then **Apply**.

Alias names cannot contain spaces or hyphens; use `_` instead.

### 2. Check the alias

The alias list shows how many addresses loaded.

97 addresses loaded.

### 3. Add a block rule

Open **Firewall**, then **Rules**, and add a rule: action **Block**, interface **LAN**, direction **in**, source **any**, destination the alias. Turn on logging.

Select **Save**, move the rule to the top, then select **Apply**. At the bottom it sits below the default allow rule and never matches.

To move it, tick the rule, then select the arrow on the top row.

### 4. Check the table

From the firewall's shell, count the addresses in the live table.

```
pfctl -t ThreatCluster_IPs -T show | wc -l
```

 The table the rule reads from.

Then test whether an address is in it.

```
pfctl -t ThreatCluster_IPs -T test 103.101.85.123
```

 An address from the feed matches. One that is not on it does not.

## Worth knowing

### pfSense

pfSense has a URL Table (IPs) alias under **Firewall**, then **Aliases**, then **URLs**. We have not tested it.

### Domains

This alias takes addresses only. For domains, use the [Pi-hole](https://threatcluster.io/integrations/pihole) or [AdGuard Home](https://threatcluster.io/integrations/adguard-home) guide.

### If a block is wrong

Tell us at [/corrections](https://threatcluster.io/corrections) so it comes off the feed for everyone.

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [OPNsense docs: aliases](https://docs.opnsense.org/manual/aliases.html)
- [OPNsense docs: firewall rules](https://docs.opnsense.org/manual/firewall.html)

## FAQ

Does this work on pfSense?
pfSense has the same URL Table (IPs) alias type, but we have not tested it.

Can the alias block domains?
No. This alias type takes addresses only. Use the Pi-hole or AdGuard Home guide for domains.

Could the rule block something legitimate?
An address can host many sites. Keep logging on for the first week and check what the rule stops.

What if an entry on the feed is wrong?
Tell us at threatcluster.io/corrections. A confirmed false positive comes off the feed for everyone, and you can allow-list it locally in the meantime.

## Related

[IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export) · [Suricata guide · →](https://threatcluster.io/integrations/suricata)

---
Canonical: https://threatcluster.io/integrations/opnsense  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
