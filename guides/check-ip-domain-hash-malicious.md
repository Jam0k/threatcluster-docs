# Check if an IP, domain or hash is malicious

> Check if an IP address, domain, URL or file hash is malicious with one free API call: seen-in-the-wild status and the incidents it appeared in.

One free search call says whether an indicator was seen in validated incident reporting, and where.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Published 18 November 2026 ·Updated 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [Public IOC feeds](https://threatcluster.io/iocs)

## One call

A search costs 5 credits, so a free key (100 a day) covers 20 lookups. Empty searches are refunded.

```
curl -s "https://threatcluster.io/api/public/v1/search?q=45.153.229.109" \
  -H "X-API-Key: tc_live_..."
```

 

```
{
  "indicator": { "value": "45.153.229.109", "seen": true, "confidence": "high", ... },
  "clusters": [ the incidents it appeared in, with sources and dates ]
}
```

 It works the same for domains, URLs and MD5, SHA-1 or SHA-256 hashes ([NIST FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)). The clusters name the campaigns the indicator was reported in.

### What validated means

Values ever marked as false positives are barred. Every export re-checks each value against government and academic suffixes, e-government portals and free email providers ([the checks](https://threatcluster.io/iocs)).

A domain on ThreatCluster: why it is an IOC, a live check and one-click pivots. Captured 2 December 2026.

## What if it's not found?

"seen": false means no public evidence, not proof that it is safe.

Cross-check [AbuseIPDB](https://docs.abuseipdb.com/) for IPs, the [VirusTotal API](https://docs.virustotal.com/reference/overview) for hashes and the [GreyNoise Community API](https://docs.greynoise.io/docs/using-the-greynoise-community-api) to see if an IP is just scanning the internet.

An IP with abuse reports but no incidents is probably opportunistic. One in a named campaign deserves a closer look at your logs.

[Free threat intelligence APIs compared](https://threatcluster.io/guides/free-threat-intelligence-apis-compared) sets the free tiers side by side.

## Edge cases

### Shared infrastructure

A CDN or shared-hosting IP serves many innocent sites. The public lists leave shared services out, but a lookup can still return incidents, so read them before you block.

### Reallocated IPs

Addresses change hands, so indicators age out of the feed 30 days after their last sighting. For blocking, prefer domains and hashes.

### Defanged values

Paste `example[.]com` or `hxxp://` as they are. The search turns them back into real values.

### In a SOAR playbook

| Result | Action |
| --- | --- |
| Seen, high confidence | Block and open a case |
| Seen, shared infrastructure | Enrich and send to an analyst |
| Not seen | Cross-check a reputation database |

## How do I check in bulk?

The public IOC feeds need no key: text, CSV, JSON, hosts, AdGuard, Suricata and MISP.

The keyless files list values only. Reasons, sources, tags and categories come with Starter (90 days); a free key returns the 10 newest with that detail.

On 1 December 2026 the keyless files held 180 IP addresses, 663 domains and 910 file hashes.

```
$ curl -s https://threatcluster.io/api/iocs/public/ips.txt | head -7 | grep -v reports
# ThreatCluster public IOC feed
# Generated: 2026-12-01T22:03:59Z UTC
# High-confidence malicious IPs (IPv4, IPv6) from the last 30 days.
# Values only. Reasons, sources, tags and categories for each indicator: Starter, https://threatcluster.io/pricing
# Source: https://threatcluster.io/iocs
# Count: 180
```

 The header of the live IP list, without the line for false-positive reports. Run on 1 December 2026.

For a DNS filter, see the [domain blocklist guide](https://threatcluster.io/guides/free-malicious-domain-blocklist-dns). For a SIEM or TIP, use the [TAXII 2.1 server](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed).

## For AI agents

The same check is the MCP tool lookup_ioc, which takes up to 25 indicators at once, so an agent can cite the incidents.

```
npx -y threatcluster-mcp
```

 [Claude connector](https://threatcluster.io/integrations/claude) · [AI agent guide](https://threatcluster.io/guides/give-your-ai-agent-threat-intelligence)

## FAQ

How do I check if an IP address is malicious with an API?
Send it to ThreatCluster's search endpoint with a free key. The indicator block says whether it appears in validated incident reporting, with confidence and the incidents.

What does it mean if an indicator is not found?
There is no public evidence of it in validated incident reporting, which is not proof that it is safe. Cross-check AbuseIPDB or VirusTotal.

Is the lookup free?
Yes. A free API key gives 100 credits a day with no card, and the public IOC feeds need no key at all.

---
Canonical: https://threatcluster.io/guides/check-ip-domain-hash-malicious  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
