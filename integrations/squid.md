# Block malicious domains with Squid

> Deny confirmed malicious domains in a Squid proxy with the ThreatCluster domain feed: a list file, two lines of config and a test. No API key needed.

Point a Squid access rule at the public ThreatCluster domain feed and the proxy answers 403, with no API key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

Start the setup · [Open the domain feed](https://threatcluster.io/api/iocs/public/domains.txt) · [Squid docs](https://www.squid-cache.org/Doc/config/acl/)

## What do I need?

| Key needed | None. The domain feed is a public text file. |
| --- | --- |
| Feed | https://threatcluster.io/api/iocs/public/domains.txt |
| Refresh | A daily cron job downloads the file and reloads Squid |
| Tested on | Squid 6.13 in Docker, 29 September 2026 |

A Squid proxy whose `squid.conf` you can edit.

## How do I set it up?

### 1. Download the feed

Save it to a file, without its comment lines.

```
curl -s https://threatcluster.io/api/iocs/public/domains.txt \
  | grep -v '^#' | grep . | sort -u > /etc/squid/threatcluster-domains.txt
```

 387 domains, one per line.

### 2. Add the access rule

Add two lines to `/etc/squid/squid.conf`, above your first `http_access allow` line. Squid stops at the first rule that matches.

```
acl threatcluster dstdomain "/etc/squid/threatcluster-domains.txt"
http_access deny threatcluster
```

 Then reload:

```
squid -k reconfigure
```

### 3. Test through the proxy

Request one domain from the feed and one that is not on it.

```
curl -s -o /dev/null -x http://proxy.example:3128 -w "%{http_code}\n" http://fonts.tarotfree101.top/
curl -s -o /dev/null -x http://proxy.example:3128 -w "%{http_code}\n" http://example.org/
```

 403 for the feed domain, 200 for the other.

### 4. Read the access log

The refusal is logged as `TCP_DENIED/403`.

The same two requests, from the proxy's side.

## Keeping it current

Save the download and the reload as a script and run it daily. Run `crontab -e` and add:

```
30 4 * * * /usr/local/bin/tc-squid-update.sh
```

## Worth knowing

### Subdomains

`dstdomain` matches the exact name. To cover every subdomain of an entry, put a dot in front of it in the file.

### HTTPS

Squid sees the host name of an HTTPS request in the CONNECT line, so the rule applies without decryption.

### If a block is wrong

Tell us at [/corrections](https://threatcluster.io/corrections) so it comes off the feed for everyone.

## Vendor documentation

Where a menu name or version here differs from theirs, theirs is current.

- [Squid configuration: acl](https://www.squid-cache.org/Doc/config/acl/)
- [Squid configuration: http_access](https://www.squid-cache.org/Doc/config/http_access/)

## FAQ

Does the Squid rule work for HTTPS?
Yes. Squid sees the host name in the CONNECT line of an HTTPS request, so the rule applies without decrypting anything.

Does it block subdomains?
dstdomain matches the exact name. Put a dot in front of an entry in the file to cover every subdomain of it.

Where do the two lines go?
Above your first http_access allow line. Squid reads access rules top to bottom and stops at the first match.

What if an entry on the feed is wrong?
Tell us at threatcluster.io/corrections. A confirmed false positive comes off the feed for everyone, and you can allow-list it locally in the meantime.

## Related

[IOC blocklist export script · →](https://threatcluster.io/build/ioc-blocklist-export) · [Free malicious domain blocklist for DNS · →](https://threatcluster.io/guides/free-malicious-domain-blocklist-dns)

---
Canonical: https://threatcluster.io/integrations/squid  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
