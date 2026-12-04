# Block malicious domains with Pi-hole

> Block confirmed malicious domains on a Pi-hole by subscribing it to the ThreatCluster domain feed. Five steps with screenshots, no API key needed.

Subscribe Pi-hole to the public ThreatCluster domain feed in five steps, with no API key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

Start the setup · [Open the domain feed](https://threatcluster.io/api/iocs/public/domains.txt) · [Pi-hole docs](https://docs.pi-hole.net/)

## What do I need?

| Key needed | None. The domain feed is a public text file. |
| --- | --- |
| Feed | https://threatcluster.io/api/iocs/public/domains.txt, domains confirmed in the last 30 days |
| Refresh | Pi-hole updates lists weekly by default; a daily cron job is shown below |
| Tested on | Pi-hole 6.4 in Docker, 29 September 2026 |

A Pi-hole you can sign in to. The feed has one domain per line, and lines starting with `#` are comments.

## How do I set it up?

### 1. Add the feed

In the Pi-hole admin page, open **Lists**. Paste the feed address into **Address**, add a comment, and select **Add blocklist**.

Pi-hole does not use a new list until the next step.

### 2. Update gravity

Open **Tools**, then **Update Gravity**, and select **Update**. From a shell, `pihole -g` does the same.

387 domains read from the feed, none rejected.

### 3. Check the list

Go back to **Lists**. A green tick beside the feed means the last download worked.

The feed sits beside Pi-hole's default list.

### 4. Test a lookup

Ask the Pi-hole for a domain from the feed and one that is not on it. Use your Pi-hole's address and port.

```
dig +short -p 53 @192.168.1.2 fonts.tarotfree101.top
dig +short -p 53 @192.168.1.2 example.org
```

 The blocked domain returns 0.0.0.0. The test Pi-hole listened on port 8053.

### 5. Read the query log

Open **Query Log**. Blocked lookups are shown in red.

Both test lookups, one blocked and one allowed.

## Keeping it current

Pi-hole refreshes lists weekly by default and the feed changes daily. Add a daily cron job.

On the Pi-hole machine, run `crontab -e` and add:

```
15 4 * * * /usr/local/bin/pihole -g > /dev/null
```

 In Docker, run it from the host:

```
15 4 * * * docker exec pihole pihole -g > /dev/null
```

## Worth knowing

### What is in the feed

Domains confirmed as attacker infrastructure in the last 30 days, all validated. Government, education and well-known service domains are excluded.

### If a block is wrong

Select **Allow** beside the lookup in the query log. Then tell us at [/corrections](https://threatcluster.io/corrections) so it comes off the feed for everyone.

### Other files and tools

IPs and hashes are in `/api/iocs/public/ips.txt` and `/api/iocs/public/hashes.txt`; Pi-hole only uses domains. [AdGuard Home](https://threatcluster.io/integrations/adguard-home) reads the same feed, and [OPNsense](https://threatcluster.io/integrations/opnsense) blocks the IPs.

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Pi-hole docs: the gravity database](https://docs.pi-hole.net/database/gravity/)
- [Pi-hole docs: the pihole command (pihole -g)](https://docs.pi-hole.net/core/pihole-command/)

## FAQ

Do I need a ThreatCluster account for the Pi-hole feed?
No. The domain feed is a public text file, so Pi-hole can subscribe to it without an account or an API key.

How often should Pi-hole refresh the feed?
Daily. Pi-hole refreshes lists once a week by default and the feed changes daily, so run pihole -g from cron each day.

Which port does the test use?
Port 53, the DNS default. The screenshot was taken against a test Pi-hole that listened on port 8053, so its command added -p 8053.

What if an entry on the feed is wrong?
Tell us at threatcluster.io/corrections. A confirmed false positive comes off the feed for everyone, and you can allow-list it locally in the meantime.

## Related

[IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export) · [Free malicious domain blocklist for DNS · →](https://threatcluster.io/guides/free-malicious-domain-blocklist-dns)

---
Canonical: https://threatcluster.io/integrations/pihole  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
