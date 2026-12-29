# Threats endpoints

> Deduplicated, scored threat incidents with articles, entities, IOCs and STIX 2.1 export. 11 endpoints with parameters, response fields and credit costs.

Incident clusters: one deduplicated, scored record per story, with its articles, entities, IOCs and STIX export.

Maintained by [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Generated from the live OpenAPI spec on 12 December 2026 · [Report an error](https://threatcluster.io/corrections)

[OpenAPI reference](https://threatcluster.io/api/public/v1/docs) · [API reference index](https://threatcluster.io/about/api-reference)

## Endpoints

Paths are under https://threatcluster.io/api/public/v1. Cost is credits per call.

| Method | Path | Cost | Scope |
| --- | --- | --- | --- |
| GET | /breaking | 1 | threats:read |
| GET | /early-warning | 1 | threats:read |
| GET | /search | 5 | threats:read |
| GET | /threats | 1 | threats:read |
| GET | /d3fend/{d3fend_id} | 1 | threats:read |
| GET | /threats/{identifier} | 1 | threats:read |
| GET | /threats/{identifier}/attack-flow | 3 | threats:read |
| GET | /threats/{identifier}/graph | 1 | threats:read |
| GET | /threats/{identifier}/hunt-queries | 5 | threats:read |
| GET | /threats/{identifier}/iocs | 1 | iocs:read |
| GET | /threats/{identifier}/stix | 3 | threats:read |

## GET · /breaking

Breaking: stories independent sources piled onto within hours

1 credit per call · scope `threats:read`

Breaking clusters: stories that five or more independent sources picked up within three hours of the first report (ten within six), carrying a threat entity and passing an event check. Stamped once, at detection, a median of six hours after the earliest article; `breaking_at` is that moment and `breaking_reason` says why. Newest stamp first. Same shape and cost as a /threats call.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/breaking"
```

### Response fields

Same fields as GET /threats.

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "threats": [
    {
      "cluster_id": "0146c3e6-8c5f-4949-97dd-b0bb6827ee04",
      "title": "FBI Warns Hackers Are Using Autonomous AI to Attack Government and Critical Infrastructure",
      "ai_title": "FBI and CISA warn of AI agentic offensive frameworks like ARTEX automating attacks on government and critical infrastructure",
      "ai_summary": "On 5 December 2026 the FBI issued PSA I-120526-PSA warning that threat actors use autonomous AI frameworks, which it calls Super Intelligence (SI)-enabled tools, to automate intrusion phases from reconnaissance to data exfiltration against government, law enforcement and criti...",
      "timeline": [
        {
          "date": "2026-07",
          "event": "ARTEX open-source framework released",
          "detail": "Developer Autumn-27 published ARTEX on GitHub for authorised security testing; attackers adopted it within weeks.",
          "source": "cybersecuritynews.com",
          "source_url": "https://cybersecuritynews.com/fbi-warns-artex-automated-cyberattacks/"
        },
        {
          "date": "2026-10-08",
          "event": "ARTEX repository removed from GitHub",
          "detail": "The original repository was pulled after reports of abuse; copies and forks kept spreading.",
          "source": "The Hacker News",
          "source_url": "https://thehackernews.com/2026/12/fbi-warns-hackers-are-using-autonomous.html"
        }
      ],
      "article_count": 10,
      "threat_score": 80.592065,
      "recency_score": 0,
      "coverage_score": 69.6,
      "severity_score": 82.7872,
      "sentiment_score": 81.52950000000001,
      "geopolitical_score": 73.5152,
      "actionability_score": 75.59200000000001,
      "severity_reason": "Agencies report numerous real incidents against government and critical infrastructure, with state-linked actors, but no new techniques or confirmed CVEs are involved.",
      "early_signal": false,
      "breaking_at": "2026-12-05T20:15:04.895288Z",
      "breaking_reason": "VELOCITY: 5 independent sources inside 0.0 hours (a typical story takes a day). Early; be exact about what is confirmed.",
      "keywords": [
        "government",
        "using"
      ],
      "sources": [
        "Superpowerdaily",
        "Thehackernews"
      ],
      "severity_indicators": [
        "critical",
        "critical infrastructure"
      ],
      "date_range_earliest": "2026-12-05T17:09:05+00:00",
      "date_range_latest": "2026-12-05T19:36:55.407409+00:00",
      "created_at": "2026-12-05T19:59:18.053838+00:00",
      "updated_at": "2026-12-06T16:17:11.009246+00:00",
      "recent_article_count_12h": 7,
      "recent_article_count_6h": 5,
      "insights_count": 0,
      "articles": [
        {
          "uuid": "b84738ca-ea88-5718-97f2-a76419deb625",
          "title": "What is ARTEX and why is the AI-powered hacking tool such a threat?",
          "content": "For most people, artificial intelligence is part of their daily lives. Some use it directly, while others see it when they or use a device. But some AI tools are more than the AI model that powers them. They use something called a harness that enhances the AI's ability to a...",
          "source": "Abcnews",
          "pub_date": "2026-12-04T10:12:31+00:00",
          "url": "https://abcnews.com/US/artex-ai-powered-hacking-tool-threat/story?id=138653403",
          "author": "",
          "og_image_url": "https://i.abcnewsfe.com/a/0dd0d910-ed4b-4042-a250-3e3f865ef105/hands-on-keyboard-rf-gty-jc-200324_hpMain_13_16x9.jpg?w=1600",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0.711530327796936,
          "is_primary": false
        },
        {
          "uuid": "9b0f88d7-079d-2eaa-a870-9fc0df00a654",
          "title": "AI Agent Attacks Are Now Open Source",
          "content": "Open source is changing the economics of cybercrime. Telcos are facing an adversary that can scale its operations much faster than traditional security organizations can respond. On November 13, 2026, the FBI issued a security warning ARTEX, an open-source platform...",
          "source": "Sebastianbarros.Substack",
          "pub_date": "2026-12-04T18:14:24+00:00",
          "url": "https://sebastianbarros.substack.com/p/ai-agent-attacks-are-now-open-source",
          "author": "",
          "og_image_url": "https://substackcdn.com/image/fetch/$s_!y-nB!,w_1200,h_675,c_fill,f_jpg,q_auto:good,fl_progressive:steep,g_auto/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F949b90a7-cbe3-44d3-9a81-7d75fc7c4ed1_736x613.jpeg",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0.7120068669319153,
          "is_primary": false
        }
      ],
      "entities": {
        "apt_group": [
          "Storm-0940",
          "Vapor Panda"
        ],
        "attack_type": [
          "Brute Force",
          "Data Breach"
        ],
        "company": [
          "CISA",
          "ConnectWise"
        ],
        "country": [
          "China",
          "South Korea"
        ],
        "domain": [
          "webhook.site"
        ],
        "industry": [
          "Critical Infrastructure",
          "Financial"
        ],
        "mitre_attack": [
          "T1110.003 - Password Spraying"
        ],
        "platform": [
          "Cloud",
          "GitHub"
        ],
        "tool": [
          "Artex",
          "Cairn"
        ]
      },
      "slug": "fbi-warns-hackers-using-autonomous-ai-frameworks-against-gov-6827ee04",
      "credibility_score": 0,
      "ioc_count": 0,
      "entity_metadata": {
        "domain:webhook.site": {
          "confidence": "false_positive",
          "reason": "MISP warninglist: List of disposable email domains"
        }
      }
    },
    {
      "cluster_id": "f1d56ff1-da47-4e38-a40f-c2eb579d5417",
      "title": "Hackers appear to have stolen sensitive data from Roche and are threatening to release it",
      "ai_title": "Roche investigates alleged data theft claimed by hacking group Inception",
      "ai_summary": "Swiss pharmaceutical group Roche has activated its cybersecurity incident response procedures after reports that hacking group Inception claims to have stolen data relating to patients, employees, medical staff and business partners. Per the attackers' claims on the dark web (...",
      "timeline": [
        {
          "date": "2026-12-02",
          "event": "Inception posts Roche breach claim on dark web",
          "detail": "ThreatForesight recorded the claim against F. Hoffmann-La Roche AG; the group claims over 3.5 million records. Figures are unverified.",
          "source": "Beinsure",
          "source_url": "https://beinsure.com/news/roche-investigates-cyberattack-as-hackers-threaten-data-leak/"
        },
        {
          "date": "2026-12-03",
          "event": "CH Media reports alleged Roche hack",
          "detail": "Swiss outlet CH Media reported hackers claimed data theft affecting patients, employees and healthcare workers, with a release threatened for Friday.",
          "source": "Bluewin.Ch",
          "source_url": "https://www.bluewin.ch/en/news/hackers-appear-to-have-stolen-sensitive-data-from-roche-and-are-threatening-to-release-it-li.3697802"
        }
      ],
      "article_count": 14,
      "threat_score": 69.834645,
      "recency_score": 0,
      "coverage_score": 63.11,
      "severity_score": 82.7872,
      "sentiment_score": 76.1105,
      "geopolitical_score": 20.9175,
      "actionability_score": 44.36,
      "severity_reason": "A claimed theft of millions of sensitive health records from a major pharma company is a high-impact breach, though the claims remain unverified and no exploitation method is reported.",
      "early_signal": false,
      "breaking_at": "2026-12-04T23:30:05.629760Z",
      "breaking_reason": "VELOCITY: 10 independent sources picked this up within six hours of the first report (a typical story gets 2). This is breaking; say what is known and what is not.",
      "keywords": [
        "data",
        "roche"
      ],
      "sources": [
        "Mlq.Ai",
        "Bluewin.Ch"
      ],
      "severity_indicators": [
        "sensitive data",
        "rat"
      ],
      "date_range_earliest": "2026-12-03T21:10:43+00:00",
      "date_range_latest": "2026-12-04T10:47:01.199481+00:00",
      "created_at": "2026-12-04T10:51:10.742318+00:00",
      "updated_at": "2026-12-06T16:48:21.036262+00:00",
      "recent_article_count_12h": 3,
      "recent_article_count_6h": 1,
      "insights_count": 0,
      "articles": [
        {
          "uuid": "8ffede5d-e6f4-1b92-4e13-ea51a12500d8",
          "title": "Hackers appear to have stolen sensitive data from Roche and are threatening to release it",
          "content": "Highly Sensitive Patient Data Targeted by Hackers: Pharmaceutical giant Roche appears to have fallen victim to a cyberattack. The perpetrators are threatening to publish the stolen data on the dark web as early as Friday. Roche has launched an investigation. Here's w...",
          "source": "Bluewin.Ch",
          "pub_date": "2026-12-03T21:10:43+00:00",
          "url": "https://www.bluewin.ch/en/news/hackers-appear-to-have-stolen-sensitive-data-from-roche-and-are-threatening-to-release-it-li.3697802",
          "author": "",
          "og_image_url": "https://bluewin-prod-sc-images.imgix.net/2026/12/03/7afe3717-d11e-4b1d-a0ec-5af342cb0479.jpg?w=1024&auto=format&s=e019a5cd83cac05ac04f71182ba1758a",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0.8913194537162781,
          "is_primary": true
        },
        {
          "uuid": "6603d67b-1dd4-b17f-ff4f-ca34c518f552",
          "title": "Roche activates cyber incident response after hack claims",
          "content": "Investing.com -- Roche (SIX:ROPC) said on Friday that it has activated its incident response procedures following reports of a possible cyberattack on the Swiss pharmaceutical company. \"Roche is aware of reports concerning a potential cybersecurity incident,\" the com...",
          "source": "Finance.Yahoo",
          "pub_date": "2026-12-04T07:46:35+00:00",
          "url": "https://finance.yahoo.com/healthcare/articles/roche-activates-cyber-incident-response-072331362.html",
          "author": "",
          "og_image_url": "https://s.yimg.com/lo/mysterio/api/150afeec82b96c8edfb05d7e98a23e7e5f1e6917dc328e2c1a7c8ecc4d4736fe/lightyear_networkapi/resizefill_w1200%3Bquality_80%3Bformat_webp/https%3A%2F%2Fs.yimg.com%2Fcv%2Fapiv2%2Fsocial%2Fimages%2Fyahoo_default_logo-1200x1200.png",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0.8912983647095709,
          "is_primary": false
        }
      ],
      "entities": {
        "attack_type": [
          "Data Breach"
        ],
        "company": [
          "Amgen",
          "AstraZeneca"
        ],
        "country": [
          "Switzerland"
        ],
        "domain": [
          "ecrime.ch",
          "investing.com"
        ],
        "industry": [
          "Financial",
          "Healthcare"
        ],
        "ransomware_group": [
          "inception"
        ]
      },
      "slug": "hacker-group-inception-claims-169-gb-of-roche-data-incl-3-mi-579d5417",
      "credibility_score": 0,
      "ioc_count": 0,
      "entity_metadata": {
        "domain:ecrime.ch": {
          "confidence": "false_positive",
          "reason": "Swiss cybersecurity firm that collected the data; a reference source, not attacker infrastructure"
        },
        "domain:investing.com": {
          "confidence": "false_positive",
          "reason": "Financial news site cited as a source; not attacker-controlled"
        },
        "domain:mlq.ai": {
          "confidence": "false_positive",
          "reason": "Not found in article text; no evidence of attacker control"
        },
        "domain:roche.com": {
          "confidence": "false_positive",
          "reason": "Breached company domain named as the cyberattack target"
        },
        "domain:swissinfo.ch": {
          "confidence": "false_positive",
          "reason": "News outlet not found in article text; not attacker-controlled"
        }
      }
    }
  ],
  "count": 2,
  "limit": 2,
  "offset": 0,
  "time_filter": "7d",
  "sort_by": "new"
}
```

## GET · /early-warning

Early warning: stories likely to reach the security press, flagged hours before

1 credit per call · scope `threats:read`

Early warnings: stories we expect the security press to cover soon. Each new story is scored about an hour after it reaches ThreatCluster; about three a day are flagged, and `early_signal` is true on them. In testing a flag came a median 13 hours before the first security outlet, and a bit under 40% of flags were covered within three days.

Same shape and parameters as /threats, newest first. Costs the same as a /threats call.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/early-warning"
```

### Response fields

Same fields as GET /threats.

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "threats": [
    {
      "cluster_id": "6cc27c3d-bda9-44f6-9b27-4019129fb342",
      "title": "CVE-2026-136535 - LiteLLM MCP Command Injection Remote Code Execution Vulnerability",
      "ai_title": "CVE-2026-136535: LiteLLM MCP Command Injection Allows Authenticated Remote Code Execution",
      "ai_summary": "Broadcom published a protection bulletin for CVE-2026-136535, a command injection flaw in the LiteLLM MCP component rated CVSS 7.2 (high). The flaw stems from missing validation of a user-supplied string used in a system call when handling Model Context Protocol (MCP) stdio co...",
      "timeline": [
        {
          "date": "2026-11-24",
          "event": "CVE-2026-136535 published",
          "detail": "The LiteLLM MCP command injection vulnerability was published with a CVSS score of 7.2.",
          "source": "Broadcom",
          "source_url": "https://www.broadcom.com/support/security-center/protection-bulletin/cve-2026-136535-litellm-mcp-command-injection-remote-code-execution-vulnerability"
        },
        {
          "date": "2026-12-04",
          "event": "Broadcom protection bulletin issued",
          "detail": "Broadcom published guidance on Symantec Data Center Security behavioural protection against the flaw.",
          "source": "Broadcom",
          "source_url": "https://www.broadcom.com/support/security-center/protection-bulletin/cve-2026-136535-litellm-mcp-command-injection-remote-code-execution-vulnerability"
        }
      ],
      "article_count": 1,
      "threat_score": 55,
      "recency_score": 0,
      "coverage_score": 52,
      "severity_score": 69.366,
      "sentiment_score": 65.27250000000001,
      "geopolitical_score": 0,
      "actionability_score": 63.88,
      "severity_reason": "A high-severity (CVSS 7.2) authenticated RCE in LiteLLM with vendor mitigation guidance but no reported exploitation.",
      "early_signal": true,
      "keywords": [
        "cve-2026-136535",
        "litellm"
      ],
      "sources": [
        "Broadcom"
      ],
      "severity_indicators": [
        "vulnerability",
        "remote code execution"
      ],
      "date_range_earliest": "2026-12-04T05:13:56+00:00",
      "date_range_latest": "2026-12-04T05:13:56+00:00",
      "created_at": "2026-12-04T07:21:18.138629+00:00",
      "updated_at": "2026-12-04T07:22:40.902436+00:00",
      "recent_article_count_12h": 0,
      "recent_article_count_6h": 0,
      "insights_count": 0,
      "articles": [
        {
          "uuid": "dbc2d8e7-b2b4-3a72-0cdd-0356cd7c0d67",
          "title": "CVE-2026-136535 - LiteLLM MCP Command Injection Remote Code Execution Vulnerability",
          "content": "CVE-2026-136535 is a high-severity Remote Code Execution vulnerability in the LiteLLM MCP (CVSS score of 7.2). The flaw comes from missing validation on a user-supplied string used in a system call when handling Model Context Protocol (MCP) stdio configurations. If successf...",
          "source": "Broadcom",
          "pub_date": "2026-12-04T05:13:56+00:00",
          "url": "https://www.broadcom.com/support/security-center/protection-bulletin/cve-2026-136535-litellm-mcp-command-injection-remote-code-execution-vulnerability",
          "author": "",
          "og_image_url": "https://www.broadcom.com/media/blt4ac44e0e6c6d8341/bltc5b68e1455ec0786/6954499867fae30d2f04a43e/redacted@example.com",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0,
          "is_primary": true
        }
      ],
      "entities": {
        "attack_type": [
          "Command Injection",
          "Remote Code Execution"
        ],
        "cve": [
          "CVE-2026-136535"
        ],
        "cwe": [
          "CWE-20 - Improper Input Validation",
          "CWE-78 - OS Command Injection"
        ],
        "mitre_attack": [
          "T1059 - Command And Scripting Interpreter"
        ],
        "platform": [
          "Linux",
          "LiteLLM"
        ]
      },
      "slug": "cve-2026-136535-litellm-mcp-command-injection-allows-authent-129fb342",
      "credibility_score": 0,
      "ioc_count": 0,
      "entity_metadata": {}
    },
    {
      "cluster_id": "295bb202-ce01-469d-8c60-db817a240aea",
      "title": "InvoiceShelf through 2.4.8 contains a remote code execution vulnerability that allows ...",
      "ai_title": "InvoiceShelf up to 2.4.8 update flaw allows malicious update install via disabled TLS verification",
      "ai_summary": "Rapid7 reports that InvoiceShelf through version 2.4.8 contains a remote code execution vulnerability. The SiteApi::getRemote() function disables TLS certificate verification, so a network-positioned attacker can intercept update traffic, present any certificate, and serve a c...",
      "timeline": [
        {
          "date": "2026-12-02",
          "event": "Rapid7 publishes advisory on InvoiceShelf update RCE flaw",
          "detail": "Rapid7 describes RCE via disabled TLS verification in SiteApi::getRemote() in InvoiceShelf through 2.4.8, rated CVSS 4.0 7.7.",
          "source": "Rapid7",
          "source_url": "https://www.rapid7.com/db/vulnerabilities/cve-2026-142253/"
        }
      ],
      "article_count": 1,
      "threat_score": 55,
      "recency_score": 0,
      "coverage_score": 52,
      "severity_score": 69.366,
      "sentiment_score": 62.563,
      "geopolitical_score": 0,
      "actionability_score": 63.88,
      "severity_reason": "A high-severity network-positioned RCE via unverified updates in a niche self-hosted application, with no reported exploitation.",
      "early_signal": true,
      "keywords": [
        "invoiceshelf",
        "through"
      ],
      "sources": [
        "Rapid7"
      ],
      "severity_indicators": [
        "vulnerability",
        "remote code execution"
      ],
      "date_range_earliest": "2026-12-02T19:36:11+00:00",
      "date_range_latest": "2026-12-02T19:36:11+00:00",
      "created_at": "2026-12-02T20:23:29.166044+00:00",
      "updated_at": "2026-12-02T20:24:52.174077+00:00",
      "recent_article_count_12h": 0,
      "recent_article_count_6h": 0,
      "insights_count": 0,
      "articles": [
        {
          "uuid": "f701f5fe-10de-bd10-a9ad-091a94345e99",
          "title": "InvoiceShelf through 2.4.8 contains a remote code execution vulnerability that allows ...",
          "content": "InvoiceShelf through 2.4.8 contains a remote code execution vulnerability that allows network-positioned attackers to install malicious updates because SiteApi::getRemote() disables TLS certificate verification. Attackers can intercept update traffic, present any certificat...",
          "source": "Rapid7",
          "pub_date": "2026-12-02T19:36:11+00:00",
          "url": "https://www.rapid7.com/db/vulnerabilities/cve-2026-142253/",
          "author": "",
          "og_image_url": "https://www.rapid7.com/rapid7-social-card.jpg",
          "is_reference_only": false,
          "link_source_article_uuid": null,
          "link_source_title": null,
          "link_source_name": null,
          "similarity_score": 0,
          "is_primary": true
        }
      ],
      "entities": {
        "attack_type": [
          "Man-in-the-Middle",
          "Remote Code Execution"
        ],
        "cwe": [
          "CWE-295 - Improper Certificate Validation",
          "CWE-494 - Download of Code Without Integrity Check"
        ],
        "platform": [
          "InvoiceShelf"
        ]
      },
      "slug": "invoiceshelf-up-to-248-update-flaw-allows-malicious-update-i-7a240aea",
      "credibility_score": 0,
      "ioc_count": 0,
      "entity_metadata": {}
    }
  ],
  "count": 2,
  "limit": 2,
  "offset": 0,
  "time_filter": "7d",
  "sort_by": "new"
}
```

## GET · /search

Search clusters, entities and the dark web in one call

5 credits per call · scope `threats:read`

One query across the corpus. Case-insensitive substring match on cluster titles and summaries, entity names, and dark-web victims, groups, markets, breaches and underground sites. The same fan-out the site's search box uses.

Returns buckets: clusters (same shape as GET /threats, chain the short_id to /threats/{id}), entities (pass entity_type + entity_value to /entities/{type}/{value}), darkweb (typed hits: victim, group, market, breach, underground, underground_victim) and, on request, articles.

Results are most-recent first within each bucket.

Free keys: the window is fixed at 7 days and clusters are trimmed like /threats.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| q | query | string | no |  | Search term, at least 2 characters. |
| limit | query | integer | no | 10 | Hits per bucket, up to 20. Free keys get 10. |
| days | query | integer | no |  | Only hits dated within the last N days (clusters, articles and dark-web hits). No window by default; free keys are held to 7. |
| include_articles | query | boolean | no | false | Also return single articles whose title matches. Clusters are the main unit; articles are noisier. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/search"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| query | string | The query as searched, after whitespace normalization and trimming to 200 characters. |
| clusters | array | Clusters in the same shape as GET /threats |
| entities | array | Entities whose name contains a searched term, exact and prefix matches ranked first. |
| entities[].entity_type | string | Entity type, such as malware, apt_group or cve. |
| entities[].entity_value | string | Entity name as stored; pass it with entity_type to /entities/{type}/{value}. |
| entities[].cluster_count | integer or null | Clusters that mention it. |
| entities[].article_count | integer or null | Articles that mention it. |
| entities[].last_seen | string or null | Not returned by /search (the stored value is the entity row's creation date, not its latest mention). |
| entities[].is_new | boolean or null | Not returned by /search (it was derived from the entity row's creation date). |
| darkweb | array | Leak-site hits: victims (newest first) and ransomware groups whose name matches. |
| darkweb[].type | string | victim \| group \| market \| breach \| underground \| underground_victim |
| darkweb[].name | string or null | Victim name as the group posted it (type victim) or the group name (type group). |
| darkweb[].id | integer or string or null | 16-char listing id for victim hits; pass it to GET /darkweb/ransomware/victim/{victim_id}. Absent on group hits. |
| darkweb[].date | string or null | Event date where the hit has one (victims, breaches, underground) |
| articles | array or null | Only present when include_articles=true |
| articles[].title | string or null | Headline of the article. |
| articles[].source | string or null | Publisher name. |
| articles[].url | string or null | Link to the article. |
| articles[].pub_date | string or null | Publish time, ISO 8601. |
| include_articles | boolean | Echo of the include_articles parameter. |
| limit | integer | Hits per bucket applied, after plan limits (free keys: at most 10). |
| days | integer or null | Window applied, when one was (free keys: always 7) |
| total | integer | Sum across the returned buckets |
| tier | string or null | Set to free on free-key responses only. |
| lookback_days | integer or null | Window a free key is held to (7); absent for paid keys. |
| terms_searched | array or null | Every term searched: the query plus any aliases, spacing variants, significant words or the near name in corrected_to. |
| indicator | object or null | Set when the query is an indicator (IP, hash, domain, email or URL): {value, type, seen, ...}. seen=false means neither the corpus nor the IOC feed has it. |
| did_you_mean | array or null | Near names (up to 5) offered when nothing matched the query. |
| corrected_to | string or null | Set when nothing matched the query and the results are for this near name instead |
| matched_stage | string or null | 'words' when the phrase matched nothing and the results come from its significant words |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "query": "lazarus",
  "clusters": [],
  "entities": [
    {
      "entity_type": "apt_group",
      "entity_value": "Lazarus Group",
      "cluster_count": 227,
      "article_count": 575
    },
    {
      "entity_type": "apt_group",
      "entity_value": "Lazarus Teams",
      "cluster_count": 2,
      "article_count": 1
    }
  ],
  "darkweb": [],
  "include_articles": false,
  "limit": 2,
  "days": 3650,
  "total": 2,
  "terms_searched": [
    "lazarus",
    "Lazarus Group"
  ]
}
```

## GET · /threats

List threat clusters

1 credit per call · scope `threats:read`

Incident clusters in a time window, trending or newest first, each with its threat score, summary and the entities it names. Free keys get the trimmed record and at most 10 rows.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| limit | query | integer | no | 50 | Rows per page, 1 to 100. Free keys get at most 10. |
| offset | query | integer | no | 0 | Rows to skip, for paging. |
| time_filter | query | string | no | 7d | Window: 1h, 24h, 7d or 30d. Free keys are held to 7d. |
| sort_by | query | string | no | trending | trending (the default ranking) or new (newest first). |
| keyword | query | string | no |  | Only clusters that mention this keyword. |
| ingested_since | query | string | no |  | ISO-8601 timestamp. Only rows that arrived or changed in our store after it, whatever their story date. Use it as a cursor set to your last poll time. |
| since | query | string | no |  | ISO-8601 timestamp. Only clusters with reporting newer than this. For pollers: pass the newest timestamp you saw last run, so one call covers the gap instead of re-reading the window. |
| early_signal | query | integer | no | 0 | 1 to return only early warnings: stories we expect the security press to cover soon, flagged about an hour after they reach ThreatCluster. Same as GET /early-warning. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| threats | array | Clusters matching the filters. Free keys get a trimmed record without the sub-scores and severity reasoning. |
| threats[].cluster_id | string | Cluster UUID. The last 8 characters are the short id the detail endpoints also accept. |
| threats[].title | string or null | Headline of the cluster's primary article. |
| threats[].ai_title | string or null | Headline written for the cluster as a whole from all its articles. |
| threats[].ai_summary | string or null | Summary of the story across its sources, with key points. |
| threats[].image_url | string or null | Lead image from the primary article, when it has one. |
| threats[].timeline | string or array or null | Dated events in the story, each {date, event, detail, source, source_url}, written from the cluster's articles. |
| threats[].article_count | integer or null | Articles in the cluster. |
| threats[].threat_score | number or null | 0 to 100. Weighted blend of four 0-100 assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical 10%, actionability 15%. Until the cluster is summarized it holds a provisional keyword-based score. |
| threats[].recency_score | number or null | Legacy field, no longer computed (0 on clusters scored since it was retired). Use date_range_latest for recency. |
| threats[].coverage_score | number or null | 0 to 100. How widely the story is covered: article count on a log scale (60%) and source diversity (40%). |
| threats[].severity_score | number or null | 0 to 100. How severe the threat is, assessed from the reporting. Carries 60% of threat_score. |
| threats[].sentiment_score | number or null | 0 to 100. How alarmed the reporting is. Carries 15% of threat_score. |
| threats[].geopolitical_score | number or null | 0 to 100. Geopolitical relevance (state actors, conflicts, sanctions). Carries 10% of threat_score. |
| threats[].actionability_score | number or null | 0 to 100. How much a defender can act on it now (patches, IOCs, detections). Carries 15% of threat_score. |
| threats[].severity_reason | string or null | One-line reason for the severity assessment. |
| threats[].early_signal | boolean or null | True when the story is an early warning: we expect the security press to cover it soon. Set about an hour after the story reaches ThreatCluster. |
| threats[].breaking_at | string or null | When the cluster met the breaking bar (5 independent sources within 3 hours of the first report, or 10 within 6). Null if it never did. |
| threats[].breaking_reason | string or null | Why the cluster was marked breaking, in words. |
| threats[].keywords | array or null | Keywords extracted from the cluster's articles. |
| threats[].sources | array or null | Names of the publishers in the cluster. |
| threats[].severity_indicators | array or null | Severity keywords found in the headline and keywords. |
| threats[].date_range_earliest | string or null | Publish time of the earliest article. |
| threats[].date_range_latest | string or null | Publish time of the newest article. |
| threats[].created_at | string or null | When the cluster was first formed. |
| threats[].updated_at | string or null | When the cluster last changed (new article, new summary or new score). |
| threats[].recent_article_count_12h | integer or null | Articles added in the last 12 hours. |
| threats[].recent_article_count_6h | integer or null | Articles added in the last 6 hours. |
| threats[].insights_count | integer or null | Analyst insights posted on the cluster. Paid keys only. |
| threats[].articles | array or null | Articles in the cluster, each {title, source, pub_date, url, is_primary, kind}. Paid keys also get content: an excerpt of up to 300 characters. Sort by pub_date for the article timeline (who reported what, when). |
| threats[].entities | object or null | Entities named in the cluster, keyed by type (cve, malware, apt_group, company, country, industry and so on), each a list of values. |
| count | integer or null | Rows in this response. |
| total | integer or null | Rows matching the filters before paging, when known. |
| limit | integer or null | Page size applied (after plan limits). |
| offset | integer or null | Rows skipped. |

### Example response

Real data as served on 1 December 2026, trimmed for length.

```
{
  "threats": [
    {
      "cluster_id": "136f4be9-5d32-4ffd-831b-82472151987b",
      "title": "Critical Security Vulnerability In React Server Components",
      "ai_title": "React Server Components RCE Vulnerability CVE-2025-55182 Disclosed and Patched",
      "slug": "react-server-components-rce-vulnerability-cve-2025-55182-dis-2151987b",
      "ai_summary": "A critical unauthenticated remote code execution vulnerability, CVE-2025-55182, exists in React Server Components, reported by Lachlan Davidson on November 29 and rated CVSS 10.0. The flaw lies in how React decodes payloads sent to React Server Function endpoints. Vulnerable versions are 19.0, 19.1.0, 19.1.1, and…",
      "timeline": [
        {
          "date": "2025-11-29",
          "event": "Vulnerability reported to React",
          "detail": "Lachlan Davidson reported an unauthenticated RCE flaw in how React decodes Server Function payloads.",
          "source": "uk.react.dev",
          "source_url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components"
        },
        {
          "date": "2025-12-03",
          "event": "CVE-2025-55182 published",
          "detail": "The vulnerability was disclosed with a CVSS score of 10.0 and fixes released in 19.0.1, 19.1.2, and 19.2.1.",
          "source": "uk.react.dev",
          "source_url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components"
        },
        {
          "date": "2026-01-09",
          "event": "First public PoC released",
          "detail": "First public proof-of-concept code for CVE-2025-55182 appeared.",
          "source": "",
          "source_url": ""
        }
      ],
      "article_count": 1,
      "threat_score": 86.95771500000001,
      "early_signal": false,
      "keywords": [
        "vulnerability",
        "critical",
        "security",
        "react",
        "server",
        "components",
        "remote"
      ],
      "sources": [
        "Sploitus"
      ],
      "date_range_earliest": "2026-11-30T00:51:29+00:00",
      "date_range_latest": "2026-12-01T10:00:48.304084+00:00",
      "created_at": "2026-12-01T10:17:56.641260+00:00",
      "updated_at": "2026-12-01T10:20:20.425268+00:00",
      "recent_article_count_12h": 1,
      "recent_article_count_6h": 0,
      "ioc_count": 0,
      "articles": [
        {
          "title": "CVE-2025",
          "source": "Sploitus",
          "pub_date": "2026-11-30T00:51:29+00:00",
          "url": "https://sploitus.com/exploit?id=KITPLOIT:TOOLS-GITHUB-SIMANTCHAUDHARI-CVE-2025-55182&utm_source=rss&utm_medium=rss",
          "is_primary": false,
          "kind": "article"
        },
        {
          "title": "Critical Security Vulnerability In React Server Components",
          "source": "uk.react.dev",
          "pub_date": "2026-12-01T10:00:48.304084+00:00",
          "url": "https://uk.react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components",
          "is_primary": true,
          "kind": "cited"
        }
      ],
      "entities": {
        "attack_type": [
          "Remote Code Execution"
        ],
        "cve": [
          "CVE-2025-55182"
        ],
        "platform": [
          "React",
          "React Server Components",
          "React-server-dom-parcel",
          "React-server-dom-turbopack",
          "React-server-dom-webpack",
          "Rwsdk",
          "Waku"
        ],
        "tool": [
          "React2Shell Ultimate"
        ]
      }
    }
  ],
  "count": 1,
  "limit": 1,
  "offset": 0,
  "tier": "free",
  "lookback_days": 7
}
```

## GET · /d3fend/{d3fend_id}

D3FEND countermeasure detail

1 credit per call · scope `threats:read`

One MITRE D3FEND countermeasure: what it is and which attack techniques it counters.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| d3fend_id | path | string | yes |  | MITRE D3FEND technique id, starting D3- (for example D3-MFA). |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/d3fend/{d3fend_id}"
```

### Response fields

400 if the id does not start with D3-; 404 if the technique is unknown.

| Field | Type | Meaning |
| --- | --- | --- |
| d3fend_id | string | D3FEND technique id |
| label | string | Technique name |
| tactic | string | D3FEND tactic |
| definition | string | MITRE's definition |
| parent_id | string or null | Parent technique id |
| parent_label | string or null | Parent technique name |
| url | string | Technique page on d3fend.mitre.org |
| artifacts | array | Digital artefacts the technique acts on |
| artifacts[].label | string | Artefact name |
| artifacts[].relation | string | How the technique relates to it |
| synonyms | array | Other names |
| kb_article | string | MITRE knowledge-base text; empty if none |
| implementations | array | Implementations MITRE lists |
| references | array | MITRE references |
| weakness_count | integer | Weaknesses MITRE links to the technique |
| cached | boolean | Whether the answer came from our cache |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "d3fend_id": "D3-NTA",
  "label": "Network Traffic Analysis",
  "tactic": "Detect",
  "definition": null,
  "parent_id": null,
  "parent_label": null,
  "url": "https://d3fend.mitre.org/technique/d3f:NetworkTrafficAnalysis/",
  "artifacts": [],
  "synonyms": [],
  "kb_article": "",
  "implementations": [],
  "references": [],
  "weakness_count": 0,
  "cached": true
}
```

## GET · /threats/{identifier}

Threat cluster detail

1 credit per call · scope `threats:read`

One cluster by its UUID, its 8-character short id or its page slug, with its articles and entities. A free key gets 403 lookback_exceeded for a cluster older than 7 days.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| cluster_id | string | Cluster UUID. The last 8 characters are the short id the detail endpoints also accept. |
| title | string or null | Headline of the cluster's primary article. |
| ai_title | string or null | Headline written for the cluster as a whole from all its articles. |
| ai_summary | string or null | Summary of the story across its sources, with key points. |
| image_url | string or null | Lead image from the primary article, when it has one. |
| timeline | string or array or null | Dated events in the story, each {date, event, detail, source, source_url}, written from the cluster's articles. |
| article_count | integer or null | Articles in the cluster. |
| threat_score | number or null | 0 to 100. Weighted blend of four 0-100 assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical 10%, actionability 15%. Until the cluster is summarized it holds a provisional keyword-based score. |
| recency_score | number or null | Legacy field, no longer computed (0 on clusters scored since it was retired). Use date_range_latest for recency. |
| coverage_score | number or null | 0 to 100. How widely the story is covered: article count on a log scale (60%) and source diversity (40%). |
| severity_score | number or null | 0 to 100. How severe the threat is, assessed from the reporting. Carries 60% of threat_score. |
| sentiment_score | number or null | 0 to 100. How alarmed the reporting is. Carries 15% of threat_score. |
| geopolitical_score | number or null | 0 to 100. Geopolitical relevance (state actors, conflicts, sanctions). Carries 10% of threat_score. |
| actionability_score | number or null | 0 to 100. How much a defender can act on it now (patches, IOCs, detections). Carries 15% of threat_score. |
| severity_reason | string or null | One-line reason for the severity assessment. |
| early_signal | boolean or null | True when the story is an early warning: we expect the security press to cover it soon. Set about an hour after the story reaches ThreatCluster. |
| breaking_at | string or null | When the cluster met the breaking bar (5 independent sources within 3 hours of the first report, or 10 within 6). Null if it never did. |
| breaking_reason | string or null | Why the cluster was marked breaking, in words. |
| keywords | array or null | Keywords extracted from the cluster's articles. |
| sources | array or null | Names of the publishers in the cluster. |
| severity_indicators | array or null | Severity keywords found in the headline and keywords. |
| date_range_earliest | string or null | Publish time of the earliest article. |
| date_range_latest | string or null | Publish time of the newest article. |
| created_at | string or null | When the cluster was first formed. |
| updated_at | string or null | When the cluster last changed (new article, new summary or new score). |
| recent_article_count_12h | integer or null | Articles added in the last 12 hours. |
| recent_article_count_6h | integer or null | Articles added in the last 6 hours. |
| insights_count | integer or null | Analyst insights posted on the cluster. Paid keys only. |
| articles | array or null | Articles in the cluster, each {title, source, pub_date, url, is_primary, kind}. Paid keys also get content: an excerpt of up to 300 characters. Sort by pub_date for the article timeline (who reported what, when). |
| entities | object or null | Entities named in the cluster, keyed by type (cve, malware, apt_group, company, country, industry and so on), each a list of values. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "cluster_id": "4a0ddf13-152b-4c5e-82f7-0b604cb63a79",
  "title": "GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth ...",
  "ai_title": "GreedyRat botnet hijacks Android TV boxes to resell their bandwidth",
  "ai_summary": "XLab, the threat research team of QiAnXin, reports that the GreedyRat botnet has run for at least four years, infecting cheap Android TV boxes and selling their owners' internet bandwidth through legitimate bandwidth-sharing platforms such as Pawns.app, Honeygain, and Repocket...",
  "timeline": [
    {
      "date": "2022-11-01",
      "event": "C2 domain iot.pansy[.]pw begins resolving",
      "detail": "XLab's passive DNS data shows the control domain resolving from November 2022, the basis for its estimate of at least four years of activity.",
      "source": "blog.xlab.qianxin.com",
      "source_url": "https://blog.xlab.qianxin.com/greedyrat-large-scale-malicious-resource-monetization-through-the-abuse-of-legitimate-commercial-ecosystems/"
    },
    {
      "date": "2023-08-01",
      "event": "Earliest known GreedyRat samples",
      "detail": "The earliest in-the-wild samples XLab has found date to August 2023.",
      "source": "Cyberinsider",
      "source_url": "https://cyberinsider.com/greedyrat-android-tv-box-botnet/"
    }
  ],
  "article_count": 7,
  "threat_score": 62.784965,
  "recency_score": 0,
  "coverage_score": 63.11,
  "severity_score": 69.366,
  "sentiment_score": 65.27250000000001,
  "geopolitical_score": 9.726500000000001,
  "actionability_score": 69.3456,
  "severity_reason": "A large residential-proxy botnet with DDoS and app-control capability, but the main operator control was temporarily disrupted and no direct data theft or destructive activity is reported.",
  "early_signal": false,
  "keywords": [
    "greedyrat",
    "botnet"
  ],
  "sources": [
    "Thehackernews",
    "Cyberinsider"
  ],
  "severity_indicators": [
    "ot",
    "botnet"
  ],
  "date_range_earliest": "2026-11-30T15:39:17+00:00",
  "date_range_latest": "2026-11-30T16:47:14+00:00",
  "created_at": "2026-11-30T18:24:00.752833+00:00",
  "updated_at": "2026-12-02T08:50:52.576314+00:00",
  "articles": [
    {
      "uuid": "d5dee80b-d2cb-011d-4ed1-0f747be47239",
      "title": "GreedyRat botnet hijacks Android TV boxes to sell home internet bandwidth",
      "content": "A botnet called GreedyRat hijacks Android TV boxes and sells access to their owners’ internet connections without consent. Researchers counted more than 450,000 active nodes in a single bandwidth-sharing account on September 28, with 97.9% using residential IP addres...",
      "source": "Cyberinsider",
      "pub_date": "2026-11-30T15:39:17+00:00",
      "url": "https://cyberinsider.com/greedyrat-android-tv-box-botnet/",
      "author": "",
      "og_image_url": "https://cyberinsider.com/wp-content/uploads/2026/11/GreedyRat-botnet-hijacks-Android-TV-boxes-to-sell-home-internet-bandwidth.jpg",
      "is_reference_only": false,
      "link_source_article_uuid": null,
      "link_source_title": null,
      "link_source_name": null,
      "similarity_score": 0.8830812573432922,
      "is_primary": false,
      "kind": "article"
    },
    {
      "uuid": "24ad1203-c1ce-41b2-3d0b-ec77918474df",
      "title": "GreedyRat Botnet Turns Hijacked Android TV Boxes Into Cash via Legitimate Bandwidth ...",
      "content": "A botnet called GreedyRat has spent years hijacking cheap Android TV boxes and selling their owners' internet bandwidth, XLab, the threat research team of Chinese cybersecurity company QiAnXin, said today. A typical infected box quietly runs 6 to 8 bandwidth-sharing...",
      "source": "Thehackernews",
      "pub_date": "2026-11-30T16:47:14+00:00",
      "url": "https://thehackernews.com/2026/11/greedyrat-botnet-turns-hijacked-android.html",
      "author": "",
      "og_image_url": "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhuA97ApO38qgDS4eWumWTXoYFsY00GsioSdgwVmSmO9FIFfkbp1ttRVeUq18cogESoje8nK7WwlsRUS2aSNXxq8joaDOpeFObaN3YlZBm86aafqN5gPrylT_11tx08mjpVSaOLNzfv2qCItsqXQ9Ri_V2S6hFU2jxkvSezS1dLIsjxQUMcHm6fQnUR2_A/s1700-nu-rw-lo-l85-e365/andr...",
      "is_reference_only": false,
      "link_source_article_uuid": null,
      "link_source_title": null,
      "link_source_name": null,
      "similarity_score": 0.8830812573432922,
      "is_primary": true,
      "kind": "article"
    }
  ],
  "entities": {
    "attack_type": [
      "Botnet",
      "DDoS"
    ],
    "company": [
      "Honeygain",
      "QiAnXin"
    ],
    "tool": [
      "Repocket",
      "Android Debug Bridge"
    ],
    "country": [
      "Brazil"
    ],
    "domain": [
      "aibigdatausa.com",
      "daem12138.com"
    ],
    "ipv4": [
      "38.46.222.130"
    ],
    "malware": [
      "GreedyRat",
      "Kimwolf"
    ],
    "md5": [
      "1db2b8ba7460b55ebea8920d2814b7bf",
      "2069d6ebaf6a251e11051c567a419e04"
    ],
    "mitre_attack": [
      "T1071 - Application Layer Protocol"
    ],
    "platform": [
      "Android"
    ]
  },
  "enhanced_summary": "**Impact**\nGreedyRat has compromised a large population of cheap Android TV boxes, with XLab reporting more than 100,000 daily active nodes and one account showing over 450,000 active nodes worldwide on September 28, 97.9% on residential IP addresses. The operator reportedly e...",
  "slug": "greedyrat-botnet-hijacks-android-tv-boxes-to-resell-home-ban-4cb63a79",
  "credibility_score": 0,
  "exploitation": "active_exploitation",
  "source_confidence": "medium",
  "source_confidence_reason": "Multiple outlets report the same XLab research, but all trace back to a single original report by one firm, with no independent confirmation.",
  "faq": [
    {
      "a": "Models named by XLab include T95MAX, T95N, MXQ PRO, A95X F3, and HK1 RBOX, plus HY320 projectors running TXCZ firmware. A model match alone does not confirm infection; XLab also cites matching MAC prefixes and unexplained freezing as warning signs.",
      "q": "Am I affected if I own a cheap Android TV box?"
    },
    {
      "a": "No. The takeover temporarily disrupted operator control, but XLab warns the operators could regain access by pushing new malware through the firmware update channel.",
      "q": "Did the domain takeover remove the malware?"
    }
  ],
  "ai_prompts": [
    "Extract the IOCs",
    "Check my Android TV box"
  ],
  "summary_generated_at": "2026-12-01T13:52:36.999349Z",
  "entity_metadata": {
    "domain:aibigdatausa.com": {
      "confidence": "high",
      "reason": "Core GreedyRat infrastructure domain (s.aibigdatausa.com serves C2/config manifests), registered by the botnet operators and later taken over by researchers"
    },
    "domain:daem12138.com": {
      "confidence": "medium",
      "reason": "Domain attributed to GreedyRat infrastructure based on naming and DNS co-occurrence, though unconfirmed by samples"
    },
    "domain:dfa.tg56789.com": {
      "confidence": "high",
      "reason": "Duplicate of earlier C2 domain entry for backdoor xmws.apk"
    },
    "domain:iot.pansy.pw": {
      "confidence": "high",
      "reason": "Described as the C2 domain used by GreedyRat with passive DNS history since 2022"
    },
    "domain:nas-lh.com": {
      "confidence": "medium",
      "reason": "Operator-run Android box sales/product site used to pre-install GreedyRat; attacker-operated storefront"
    },
    "domain:oss.aibigdatausa.com": {
      "confidence": "medium",
      "reason": "Listed in GreedyRat botnet IOC list as attacker domain used for C2 infrastructure"
    },
    "domain:pansy.pw": {
      "confidence": "medium",
      "reason": "C2 domain iot.pansy.pw used by GreedyRat botnet; base domain attacker-registered"
    },
    "domain:s.aibigdatausa.com": {
      "confidence": "high",
      "reason": "Subdomain used for proxy service site and config manifest hosting, attacker-created"
    },
    "ipv4:38.46.222.130": {
      "confidence": "high",
      "reason": "Named as the C2 endpoint (38.46.222.130:1884 MQTT) for GreedyRat clients"
    },
    "md5:1db2b8ba7460b55ebea8920d2814b7bf": {
      "confidence": "high",
      "reason": "GreedyRat malware sample hash listed in the IOC list for the botnet"
    },
    "md5:2069d6ebaf6a251e11051c567a419e04": {
      "confidence": "high",
      "reason": "MD5 of the malicious Telegram APK sample that drops xmws.apk"
    },
    "md5:3efc4ac4029f4f97a8ba17ce4f76973f": {
      "confidence": "high",
      "reason": "MD5 of app.apk, a GreedyRat Docker/Redroid component sample"
    },
    "md5:45ee3caf8a79f326e2f5f76c0f5281bb": {
      "confidence": "high",
      "reason": "Downloader malware MD5 listed in the defender IOC list for GreedyRat"
    },
    "md5:b7b548e1abec0784f6b2d480a7db26b4": {
      "confidence": "high",
      "reason": "MD5 of backdoor xmws.apk"
    }
  },
  "insights": []
}
```

## GET · /threats/{identifier}/attack-flow

Stored attack flow (CTID Attack Flow) for a cluster

3 credits per call · scope `threats:read`

The stored attack flow for an incident, in the CTID Attack Flow format: the attacker's steps in order, mapped to MITRE ATT&CK, each with the articles that report it and matching MITRE D3FEND countermeasures. Returns 404 when none has been built.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/attack-flow"
```

### Response fields

Starter and up. Read-only: returns a stored flow, or 404 with error `not_generated` if none has been generated yet. `stix` is null for older flows.

| Field | Type | Meaning |
| --- | --- | --- |
| cluster_id | string | Cluster UUID |
| flow | object | The attack flow |
| flow.nodes | array | Steps in the flow |
| flow.edges | array | Links between steps |
| flow.notes | string or null | Notes on the flow |
| flow.confidence | string or null | Confidence in the flow |
| stix | object or null | The flow as a STIX bundle (CTID Attack Flow), when stored |
| source_article_uuid | string | Article the flow was built from, when stored |
| source_title | string | Title of that article, when stored |
| source_url | string | URL of that article, when stored |
| source_name | string | Publisher of that article, when stored |
| confidence | string | Confidence of the generation, when stored |
| model | string | Model that generated the flow, when stored |
| generated_at | string | When the flow was generated, when stored |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "cluster_id": "b46a1dd7-82a0-4db7-9e73-bf62f7ce0e17",
  "flow": {
    "nodes": [
      {
        "id": "n1",
        "type": "infrastructure",
        "label": "Bronze Sandcastle operators",
        "tactic": null,
        "evidence": "The group is tracked by Sophos as Bronze Sandcastle; Apiiro assesses operators as China-based.",
        "technique": null,
        "entity_ref": "Bronze Sandcastle"
      },
      {
        "id": "n2",
        "type": "malware",
        "label": "GitDoor and GraphDoor implants",
        "tactic": null,
        "evidence": "Infected victims with the GraphDoor and GitDoor backdoors; GitDoor used two GitHub repositories for C&C.",
        "technique": null,
        "entity_ref": "GitDoor"
      }
    ],
    "edges": [
      {
        "to": "n2",
        "from": "n1",
        "label": "deploys"
      },
      {
        "to": "n3",
        "from": "n2",
        "label": "executes via"
      }
    ],
    "notes": "Two separate clusters merged; Russia/Belarus EAGERBEE link to ShadowCloud not established. Logs show requests, not confirmed execution or exfiltration.",
    "confidence": 0.6
  },
  "stix": {
    "id": "bundle--d8233704-b673-49a6-8a10-c7d86e97f4fb",
    "type": "bundle",
    "objects": [
      {
        "id": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d",
        "name": "ThreatCluster",
        "type": "identity",
        "created": "2026-12-04T12:41:31.000Z",
        "modified": "2026-12-04T12:41:31.000Z",
        "spec_version": "2.1",
        "identity_class": "organization"
      },
      {
        "id": "attack-flow--9b80aa56-c56e-5eba-b89c-8e04296a103c",
        "name": "Chinese-speaking espionage operation ShadowCloud targeted Taiwan parties and 23 countries via GitHub",
        "type": "attack-flow",
        "scope": "incident",
        "created": "2026-12-04T12:41:31.000Z",
        "modified": "2026-12-04T12:41:31.000Z",
        "extensions": {
          "extension-definition--fb9c968a-a3ea-42f5-b3bf-fc9a9ebad18f": {
            "extension_type": "new-sdo"
          }
        },
        "start_refs": [
          "attack-action--45566fad-f626-511a-9ed3-2a62789bebf3",
          "attack-action--941c7789-76ec-5012-a8d0-a46d2f488b8e"
        ],
        "description": "Two separate clusters merged; Russia/Belarus EAGERBEE link to ShadowCloud not established. Logs show requests, not confirmed execution or exfiltration.",
        "spec_version": "2.1",
        "created_by_ref": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d"
      }
    ]
  },
  "source_article_uuid": "92a8fa28-8049-ca49-87ca-63aebf6a7791",
  "source_title": "Hackers targeted all major political parties: report",
  "source_url": "https://www.taipeitimes.com/News/front/archives/2026/12/04/2003868848",
  "source_name": "Taipeitimes",
  "confidence": 0.6,
  "model": "claude-haiku-5-5",
  "generated_at": "2026-12-04T12:41:32.004052+00:00"
}
```

## GET · /threats/{identifier}/graph

Threat graph for a cluster

1 credit per call · scope `threats:read`

The cluster's entities as a graph: nodes (actors, malware, tools, CVEs, techniques, indicators, targets) and the edges between them (uses, exploits, targets, indicates, related-to), the same graph the cluster page draws.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/graph"
```

## GET · /threats/{identifier}/hunt-queries

Threat hunting queries (KQL, Splunk, Sigma) for a cluster

5 credits per call · scope `threats:read`

Hunting queries built from this story's own indicators and the behavior its articles describe.

Each query is written once as a Sigma rule, converted to Microsoft KQL and Splunk SPL with pySigma (unknown fields are rejected), then reviewed against the story. Generated on the first request and kept for 30 days. Test before deploying. Starter plan and above.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/hunt-queries"
```

## GET · /threats/{identifier}/iocs

Threat cluster IOCs

1 credit per call · scope `iocs:read`

The indicators named in one cluster's reporting, as JSON, CSV or plain text.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |
| types | query | string | no | all | Comma-separated: ip, domain, url, hash or all. |
| format | query | string | no | json | json, csv or txt. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/iocs"
```

### Response fields

| Field | Type | Meaning |
| --- | --- | --- |
| iocs | array | Each entry: {type, value, confidence, reason, ...} |
| count | integer | IOCs in this response. |
| cluster_id | string | Cluster UUID the IOCs belong to. |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "iocs": [
    {
      "type": "ipv4",
      "value": "38.46.222.130",
      "confidence": "high",
      "reason": "Named as the C2 endpoint (38.46.222.130:1884 MQTT) for GreedyRat clients"
    },
    {
      "type": "domain",
      "value": "aibigdatausa.com",
      "confidence": "high",
      "reason": "Core GreedyRat infrastructure domain (s.aibigdatausa.com serves C2/config manifests), registered by the botnet operators and later taken over by researchers"
    }
  ],
  "count": 14,
  "cluster_id": "4cb63a79"
}
```

## GET · /threats/{identifier}/stix

Threat cluster as STIX 2.1 bundle

3 credits per call · scope `threats:read`

Export threat cluster to STIX 2.1 format.

Returns STIX 2.1 bundle with threat actors, malware, attack patterns, and indicators.

### Parameters

| Name | In | Type | Required | Default | Meaning |
| --- | --- | --- | --- | --- | --- |
| identifier | path | string | yes |  | Cluster id: the full UUID or the 8-character short id. |
| tlp | query | string | no | white | TLP marking on the bundle: white, green, amber or red. |

### Request

```
curl -H "X-API-Key: $TC_KEY" \
  "https://threatcluster.io/api/public/v1/threats/{identifier}/stix"
```

### Response fields

Returns a STIX 2.1 bundle as a file (application/json, Content-Disposition attachment). Only high- and medium-confidence indicators are included. The `tlp` marking is applied through `object_marking_refs`. 501 if STIX export is unavailable on the server.

| Field | Type | Meaning |
| --- | --- | --- |
| type | string | Always "bundle" |
| id | string | Bundle id (bundle--<uuid>) |
| objects | array | STIX objects: identity (ThreatCluster), threat-actor, malware, attack-pattern, vulnerability, tool, campaign, indicator, report (the cluster) and relationship |

### Example response

Real data as served on 6 December 2026, trimmed for length.

```
{
  "type": "bundle",
  "id": "bundle--67de0144-b213-49e2-9954-0a5e084bfdee",
  "objects": [
    {
      "type": "identity",
      "spec_version": "2.1",
      "id": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d",
      "created": "2026-12-06T18:20:52.78562Z",
      "modified": "2026-12-06T18:20:52.78562Z",
      "name": "ThreatCluster",
      "description": "Automated threat intelligence aggregation and clustering platform",
      "identity_class": "organization",
      "sectors": [
        "technology"
      ],
      "contact_information": "https://threatcluster.io"
    },
    {
      "type": "malware",
      "spec_version": "2.1",
      "id": "malware--88078459-be09-5e30-8780-c40b119e663f",
      "created_by_ref": "identity--a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d",
      "created": "2026-12-06T18:20:52.785934Z",
      "modified": "2026-12-06T18:20:52.785934Z",
      "name": "GreedyRat",
      "malware_types": [
        "trojan"
      ],
      "is_family": true,
      "object_marking_refs": [
        "marking-definition--613f2e26-407d-48c7-9eca-b8e91df99dc9"
      ]
    }
  ]
}
```

## Errors

Errors are JSON with an error code and a message. A call refused for its key, scope or rate is not charged.

| Status | When |
| --- | --- |
| 400 | A parameter has the wrong form, for example invalid_since for a timestamp that is not ISO-8601. |
| 401 | The key is missing, wrong or revoked. |
| 403 insufficient_scope | The key lacks the scope this endpoint needs. The body names required_scope and the scopes the key has. |
| 403 lookback_exceeded | A free key asked for a record older than its 7-day window. |
| 404 | Nothing with that id. The credits are refunded and X-Request-Cost is 0. |
| 422 | The request body or a typed parameter failed validation; the body lists each field. |
| 429 | Too many calls a minute, or daily_budget_exceeded. Wait for the Retry-After seconds; the daily allowance refills at 00:00 UTC. |

## Limits by plan

| Plan | Credits a day | Calls a minute | History | Rows a list |
| --- | --- | --- | --- | --- |
| Free | 100 | 30 | Last 7 days | 10 |
| Starter | 1,000 | 120 | 90 days | 50 |
| Growth | 5,000 | 240 | Full archive | 100 |
| Business | 10,000, plus 10,000 per managed customer, pooled | 600 | Full archive | No cap |

Headers and credits are covered in [conventions](https://threatcluster.io/about/api-reference#conventions).

## Things to know

A free key asking for a cluster older than 7 days gets 403 lookback_exceeded, not a 404. Check the cluster date, or use Starter for 90 days.

time_filter and since narrow by story date; a story that changed after you first saw it is only caught by ingested_since.

### What the data can miss

A cluster forms when sources cover a story, so an incident nobody reports is not here. threat_score is an assessment made from the reporting, not a measurement of impact.

## Standards and sources

- [STIX 2.1 specification (OASIS)](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html)
- [FIRST Traffic Light Protocol](https://www.first.org/tlp/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [MITRE D3FEND](https://d3fend.mitre.org/)
- [Attack Flow (Center for Threat-Informed Defense)](https://center-for-threat-informed-defense.github.io/attack-flow/)
- [RFC 9110, HTTP Semantics (status codes and headers)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 6585, 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585)
- [RFC 3339, the ISO 8601 profile used for timestamps](https://www.rfc-editor.org/rfc/rfc3339)
- [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259)

## FAQ

What is a cluster?
One story, deduplicated across every source that covered it: its articles, a summary, a timeline, the entities and IOCs named, and a threat score. A cluster id is a UUID; the last 8 characters are the short id the detail endpoints also accept.

How do I poll only new stories?
Pass since (or ingested_since, where the endpoint has it) set to the newest timestamp you stored last run. You pay for one call, not for re-reading the whole window, and ingested_since also catches rows that changed after you first saw them.

Which endpoint should I use: /threats, /breaking or /early-warning?
/threats lists everything in a window; /breaking only stories that five or more independent sources picked up within three hours (ten within six); /early-warning stories we expect the security press to cover soon, flagged about an hour after they reach ThreatCluster. All three return the same shape and cost 1 credit.

What does a free key get?
Free keys cover the last 7 days, with at most 10 rows a list and trimmed records; an older record returns 403 lookback_exceeded. Starter has 90 days of history, Growth and Business the full archive.

How is threat_score worked out?
It is a 0 to 100 blend of four assessments made from the cluster's reporting: severity 60%, sentiment 15%, geopolitical relevance 10% and actionability 15%. Free keys get the score; paid keys also get the four parts and the severity reason.

## Related

[Early-warning report · how far ahead of the press breaking and early-signal clusters land, month by month · →](https://threatcluster.io/reports/early-warning) · [STIX and TAXII feed guide · incidents and indicators in STIX 2.1 · →](https://threatcluster.io/guides/stix-taxii-threat-intelligence-feed) · [SIEM IOC enrichment script · IOC context for SIEM alerts · →](https://threatcluster.io/build/siem-ioc-enrichment) · [How the analysis works · what is generated, from what, and the checks a page passes · →](https://threatcluster.io/about/how-analysis-works)

---
Canonical: https://threatcluster.io/about/api-reference/threats  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
