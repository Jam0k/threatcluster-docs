# Free malicious domain blocklist for DNS filtering

> A free blocklist of malicious domains for Pi-hole, AdGuard Home, dnsmasq and other DNS filters. Hosts, AdGuard and plain formats, updated daily, no key.

Add domains.txt to Pi-hole, AdGuard Home or any DNS filter and refresh it daily, with no account or key.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 30 November 2026 ·Public steps last verified 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get domains.txt](https://threatcluster.io/api/iocs/public/domains.txt) · [Pi-hole steps](https://threatcluster.io/integrations/pihole) · [AdGuard Home steps](https://threatcluster.io/integrations/adguard-home)

## Pick a format

```
# One domain per line (Pi-hole, AdGuard Home, most DNS filters)
https://threatcluster.io/api/iocs/public/domains.txt

# Hosts file: 0.0.0.0 domain (dnsmasq, /etc/hosts-style blockers)
https://threatcluster.io/api/iocs/public/hosts.txt

# AdGuard filter syntax: ||domain^ (also blocks subdomains)
https://threatcluster.io/api/iocs/public/adguard.txt
```

 Each file starts with a comment header, then lists the domains alphabetically.

```
$ curl -s https://threatcluster.io/api/iocs/public/domains.txt | head -7 | grep -v reports
# ThreatCluster public IOC feed
# Generated: 2026-12-01T22:03:46Z UTC
# High-confidence malicious domains from the last 30 days.
# Values only. Reasons, sources, tags and categories for each indicator: Starter, https://threatcluster.io/pricing
# Source: https://threatcluster.io/iocs
# Count: 663
```

 The header of the live domains.txt, without the line for false-positive reports. On 1 December 2026 the list held 663 domains; the phishing-only list held 269. Run on 1 December 2026.

## What is in the list?

Attacker domains named in security reporting in the last 30 days, at high confidence.

- Every domain passes validation before it ships.
- Anything ever marked as a false positive is barred from every export.
- Each export re-checks values against government and academic suffixes, e-government portals and free email providers.
- Shared services that innocent users rely on, and reported sites that serve no malware, are left out.
- A domain drops off 30 days after its last sighting.

More on [how the feed is built](https://threatcluster.io/iocs).

### By category

Each category has its own list, for example phishing only. The categories and their live counts are at [/iocs](https://threatcluster.io/iocs).

```
https://threatcluster.io/api/iocs/public/category/phishing/domains.txt
```

## Load it into your DNS filter

| Filter | File to use | Where to add it | Official docs |
| --- | --- | --- | --- |
| Pi-hole | domains.txt | Lists → add the URL → Tools → Update Gravity. Tested step by step on the Pi-hole page. | Gravity database |
| AdGuard Home | adguard.txt (also blocks subdomains) or domains.txt | Filters → DNS blocklists → Add blocklist → Add a custom list. See the AdGuard Home page. | DNS filtering syntax |
| dnsmasq | hosts.txt | Download it on a schedule and add it with addn-hosts= | dnsmasq man page |
| pfBlockerNG (pfSense) | domains.txt | Firewall → pfBlockerNG → DNSBL → DNSBL Groups → Add, with the format set to Auto, then Update → Force Reload → DNSBL | Netgate pfBlockerNG docs |
| Unbound | domains.txt, converted | Convert with the script below and include it from unbound.conf | unbound.conf reference |

### Unbound

There is no RPZ file yet, so convert the plain list. Include the result from `unbound.conf` and reload Unbound; listed domains then answer NXDOMAIN.

```
( echo "server:"; curl -s https://threatcluster.io/api/iocs/public/domains.txt \
  | grep -v '^#' \
  | awk 'NF {print "local-zone: \""$1"\" always_nxdomain"}' ) > threatcluster.conf

# in unbound.conf
include: "/etc/unbound/threatcluster.conf"
```

 Every list on the IOC page, last 30 days or full history. Captured 2 December 2026.

## Keep it current

The list behind the files is rebuilt at most once an hour, and the domains change daily. Most DNS filters refresh weekly by default; set yours to daily.

| Filter | Set a daily refresh with |
| --- | --- |
| Pi-hole | A cron line running pihole -g (pihole command reference) |
| AdGuard Home | The filters update interval |
| pfBlockerNG | The update frequency on the DNSBL group |
| dnsmasq and Unbound | The cron job that downloads the file, followed by a reload |

## What if a block is wrong?

Allow the domain locally, then report it at [/corrections](https://threatcluster.io/corrections). It comes off the list for everyone.

## More than domains

- `ips.txt` and `hashes.txt` for firewalls and endpoint tools, and `suricata.rules` for Suricata ([formats](https://threatcluster.io/formats))
- One domain, IP or hash: [check if an indicator is malicious](https://threatcluster.io/guides/check-ip-domain-hash-malicious)
- A SIEM: the same indicators over [STIX and TAXII](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed)

The free files carry values only. The reason each domain was kept, its sources and categories come with an [API key](https://threatcluster.io/api) on Starter.

## Licence

Free to use in your own environment and in non-commercial community defence, with attribution. Redistributing in a commercial product needs a [licence](https://threatcluster.io/terms#data-licensing).

## FAQ

Is there a free malicious domain blocklist for DNS filtering?
Yes. ThreatCluster publishes high-confidence malicious domains from the last 30 days as free text files in plain, hosts-file and AdGuard formats, with no API key.

How often is it updated?
The list behind the files is rebuilt at most once an hour, and the contents change daily. Refresh your DNS filter's lists at least once a day.

Will it block legitimate sites?
Every domain has passed validation, and shared services that innocent users rely on are left out. If a block is wrong, report it at threatcluster.io/corrections and it is removed for everyone.

---
Canonical: https://threatcluster.io/guides/free-malicious-domain-blocklist-dns  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
