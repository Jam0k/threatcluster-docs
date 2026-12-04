# Threat intelligence integrations

> Setup guides for the ThreatCluster threat intelligence API in SIEMs, TIPs, firewalls, DNS and AI agents. Each guide is tested against the live API.

Step-by-step guides for SIEMs, firewalls, threat intel platforms and AI agents.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last reviewed 1 December 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [Run in Postman](https://app.getpostman.com/run-collection/57999126-cb27a859-ce4c-4003-8fc2-c1365fae1c1d?entityId=57999126-cb27a859-ce4c-4003-8fc2-c1365fae1c1d&entityType=collection&workspaceId=8f0015e6-098c-4279-83df-ff5428c53693)

## SIEM and threat intel platforms

[Free key Microsoft Sentinel STIX objects through the upload API.](https://threatcluster.io/integrations/sentinel) · [Free key Splunk Scripted input or a CSV lookup blocklist.](https://threatcluster.io/integrations/splunk) · [Free key Elastic The Custom Threat Intelligence integration.](https://threatcluster.io/integrations/elastic) · [Starter MISP A MISP feed, or a public CSV feed.](https://threatcluster.io/integrations/misp) · [Free key OpenCTI STIX 2.1 bundles on a schedule with pycti.](https://threatcluster.io/integrations/opencti) · [Starter TAXII Any TAXII 2.1 client, with a URL and your key.](https://threatcluster.io/integrations/taxii)

## Network and DNS

[No key Pi-hole Block malicious domains at DNS.](https://threatcluster.io/integrations/pihole) · [No key AdGuard Home The domain feed as a custom blocklist.](https://threatcluster.io/integrations/adguard-home) · [No key OPNsense The IP feed as a firewall alias.](https://threatcluster.io/integrations/opnsense) · [No key Squid Deny the feed's domains at the proxy.](https://threatcluster.io/integrations/squid) · [No key Suricata The IP feed as a reputation list.](https://threatcluster.io/integrations/suricata)

## AI agents

[Free account Claude The directory connector, plus Claude Code.](https://threatcluster.io/integrations/claude) · [Free account OpenAI ChatGPT connector, function calling and Actions.](https://threatcluster.io/integrations/openai) · [Free key MCP server Cursor, VS Code, Zed and any MCP client.](https://threatcluster.io/integrations/mcp)

## Automation and terminal

[Free key n8n A community node and polling trigger. Works in Tines too.](https://threatcluster.io/integrations/n8n) · [Free key curl Plain HTTP for any shell script or client.](https://threatcluster.io/integrations/curl) · [Cyproxy account Cyproxy ThreatCluster data inside Cyproxy.](https://www.cyproxy.io/integrations/threatcluster)

## FAQ

Which integrations need no API key?
Pi-hole, AdGuard Home, OPNsense, Squid and Suricata read the public feed files. The MISP CSV feed needs no key either.

Which need a paid plan?
TAXII and the full MISP feed need Starter. Sentinel, Splunk and Elastic work on a free key with a 10-indicator sample; the full feed is Starter.

Were the guides tested?
Yes. The guides with screenshots were run against the live API, and each caption names the product version.

Is there a Markdown copy?
Add .md to any guide URL.

---
Canonical: https://threatcluster.io/integrations  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
