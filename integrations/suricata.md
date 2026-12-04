# Alert on malicious IPs with Suricata

> Alert on traffic to confirmed malicious IPs in Suricata with the ThreatCluster IP feed as a reputation list. Rules and a test, no API key needed.

Load the public ThreatCluster IP feed as a Suricata reputation list and alert on traffic to it, with no API key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

Start the setup · [Open the IP feed](https://threatcluster.io/api/iocs/public/ips.txt) · [Suricata docs](https://docs.suricata.io/en/latest/reputation/ipreputation/ip-reputation-format.html)

## What do I need?

| Key needed | None. The IP feed is a public text file. |
| --- | --- |
| Feed | https://threatcluster.io/api/iocs/public/ips.txt |
| Refresh | Download daily, then restart Suricata |
| Tested on | Suricata 8.0.7 in Docker, 29 September 2026 |

Suricata with a rules directory you can write to.

## How do I set it up?

### 1. Create a category file

The number is the category id. Rules refer to the short name.

```
echo "1,ThreatCluster,Confirmed malicious address from the ThreatCluster feed" \
  > /etc/suricata/iprep/categories.txt
```

### 2. Build the reputation list

Download the feed and write each address as address, category id, score.

```
curl -s https://threatcluster.io/api/iocs/public/ips.txt \
  | grep -E '^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$' | sort -u \
  | awk '{print $1",1,100"}' > /etc/suricata/iprep/threatcluster.list
```

 97 addresses, each in category 1 with a score of 100.

### 3. Point Suricata at both files

Add these lines to `suricata.yaml`:

```
reputation-categories-file: /etc/suricata/iprep/categories.txt
default-reputation-path: /etc/suricata/iprep
reputation-files:
  - threatcluster.list
```

### 4. Add two rules

Put them in, for example, `/etc/suricata/rules/threatcluster.rules` and list that file under `rule-files`. Then restart Suricata.

```
alert ip any any -> any any (msg:"ThreatCluster: traffic to a confirmed malicious address"; iprep:dst,ThreatCluster,>,50; classtype:trojan-activity; sid:9100001; rev:1;)
alert ip any any -> any any (msg:"ThreatCluster: traffic from a confirmed malicious address"; iprep:src,ThreatCluster,>,50; classtype:trojan-activity; sid:9100002; rev:1;)
```

### 5. Check the alert log

We replayed a test capture with one connection to a feed address and one to an address not on it.

One alert, for the feed address. The other connection raised nothing.

## Keeping it current

Run the download from step 2 daily, then restart Suricata so it reads the new list.

## Worth knowing

### Alert or drop

These rules alert. In inline mode, change `alert` to `drop` to block.

### Shared addresses

An address can host many sites. Start with alerts and check what fires before you drop.

### If a block is wrong

Tell us at [/corrections](https://threatcluster.io/corrections) so it comes off the feed for everyone.

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Suricata docs: IP reputation format](https://docs.suricata.io/en/latest/reputation/ipreputation/ip-reputation-format.html)
- [Suricata docs: IP reputation keyword](https://docs.suricata.io/en/latest/rules/ip-reputation-rules.html)

## FAQ

Do these Suricata rules block traffic?
No, they alert. In inline mode, change alert to drop to block instead.

Should I drop straight away?
Start with alerts. An address can host many sites, so look at what fires before you drop.

How was it tested?
By replaying a small capture made for the purpose: one connection to an address on the feed and one to an address that is not.

What if an entry on the feed is wrong?
Tell us at threatcluster.io/corrections. A confirmed false positive comes off the feed for everyone, and you can allow-list it locally in the meantime.

## Related

[IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export) · [OPNsense guide · →](https://threatcluster.io/integrations/opnsense)

---
Canonical: https://threatcluster.io/integrations/suricata  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
