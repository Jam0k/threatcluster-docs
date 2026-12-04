# A lookup tool for LLM agents

> A tool-calling function `threatcluster_lookup(query)` for LLM agents. A working Python script for the free ThreatCluster threat intelligence API.

A tool-calling function `threatcluster_lookup(query)` for LLM agents.

By [James Mockford](https://threatcluster.io/about#founder) · Founder, ThreatCluster · Last verified against the live API 29 September 2026 · [Report an error](https://threatcluster.io/corrections)

[Get a free key](https://threatcluster.io/auth/login?signup=1) · [View on GitHub](https://github.com/Jam0k/Cyber-Threat-Intelligence-API/blob/main/examples/scripts/agent-tool.py) · [All scripts](https://threatcluster.io/build)

## What you get

Wraps the unified search endpoint as a plain Python function that returns a compact, JSON-serialisable answer: a one-line summary, the matching clusters with scores, the matching entities and dark-web groups, and a `citations` list of ThreatCluster URLs the model can quote. No LLM client is needed to run it; see TOOL_SCHEMA for registration.

It does not include an LLM client. It is the function you hand to one. For a ready-made server, use the MCP server instead.

| Endpoints | /search |
| --- | --- |
| Credits per run | 5 |
| Level | Beginner: Python 3 and a terminal, plus requests |
| Key | Works on the free key |

## Step by step

1. 1

### Get a key

Sign in, open Settings, then API & Feeds, and select Generate API Key. The free key covers this script.

The API page. The key itself is created in Settings, under API & Feeds.

2. 2

### Download the script and set the key

One file, one dependency; the key is read from the environment.

```
curl -sO https://raw.githubusercontent.com/Jam0k/Cyber-Threat-Intelligence-API/main/examples/scripts/agent-tool.py
pip install requests
export THREATCLUSTER_API_KEY=tc_live_your_key_here
```

3. 3

### Run it

Run from the command line, the script prints the JSON a model would receive from the tool: a one-line answer, the matching incidents, and a list of citation links.

```
python3 agent-tool.py "citrix netscaler"
```

 Run on 29 September 2026. Five incidents matched. The answer line names the highest-scoring one.

4. 4

### Follow a citation

Every incident in the result carries its link, so the model can cite what it used and a person can check it.

The first citation from the run above.

5. 5

### Register it with a model

Import the function and its schema from the file. The same schema works for OpenAI and for Claude, which names the field input_schema.

```
# OpenAI
tools=[{"type": "function", "function": TOOL_SCHEMA}]

# Claude
tools=[{"name": TOOL_SCHEMA["name"], "description": TOOL_SCHEMA["description"],
        "input_schema": TOOL_SCHEMA["parameters"]}]

# either: on a tool call, return this as the tool result
json.dumps(threatcluster_lookup(**args))
```

## The code

`agent-tool.py`, 132 lines. Python 3, needs `requests`.

```
#!/usr/bin/env python3
"""agent-tool: a tool-calling function `threatcluster_lookup(query)` for LLM agents.

What it does
  Wraps the unified search endpoint as a plain Python function that returns a compact,
  JSON-serialisable answer: a one-line summary, the matching clusters with scores, the
  matching entities and dark-web groups, and a `citations` list of ThreatCluster URLs the
  model can quote. No LLM client is needed to run it; see TOOL_SCHEMA for registration.

Endpoints
  GET /search?q=<query>&limit=<n>   (5 credits)

Cost: 5 credits per call. Works on the free tier (7-day window).

Usage
  python3 agent-tool.py "lockbit"            # prints the JSON the model would receive

Registering it as a tool (three lines, either vendor):
  OpenAI:  tools=[{"type": "function", "function": TOOL_SCHEMA}]; on a tool call run threatcluster_lookup(**args)
  Claude:  tools=[{"name": TOOL_SCHEMA["name"], "description": TOOL_SCHEMA["description"], "input_schema": TOOL_SCHEMA["parameters"]}]
  Either:  return json.dumps(threatcluster_lookup(**args)) as the tool result; the model cites the `citations` URLs.
"""
import json
import os
import sys
import time

import requests

API_BASE = os.environ.get("THREATCLUSTER_API_BASE", "https://threatcluster.io/api/public/v1").rstrip("/")
API_KEY = os.environ.get("THREATCLUSTER_API_KEY", "")
SITE = os.environ.get("THREATCLUSTER_SITE", "https://threatcluster.io")  # where the linked pages live
PACE_SECONDS = 2.1  # free keys get 30 requests/min; ~28/min keeps loops clear of 429s
_credits = {"used": 0, "remaining": None}

def _auth_headers():
    # A tc_... key is sent as X-API-Key; anything else is a short-lived bearer (e.g. from `tc login`).
    if not API_KEY:
        sys.exit("THREATCLUSTER_API_KEY is not set. Free keys: https://threatcluster.io/about/api")
    if API_KEY.startswith("tc_"):
        return {"X-API-Key": API_KEY}
    return {"Authorization": "Bearer " + API_KEY}

def api_get(path, _allow=(), **params):
    """GET one endpoint. Exits non-zero with the API's own error body, unless the
    status is listed in _allow (per-item lookups where a 404 is itself an answer)."""
    r = requests.get(API_BASE + path, headers=_auth_headers(), params=params, timeout=60)
    if "X-Request-Cost" in r.headers:
        _credits["used"] += int(r.headers["X-Request-Cost"])
    if "X-RateLimit-Remaining" in r.headers:
        _credits["remaining"] = r.headers["X-RateLimit-Remaining"]
    if r.status_code >= 400 and r.status_code not in _allow:
        try:
            body = json.dumps(r.json())
        except ValueError:
            body = r.text[:500]
        sys.exit("HTTP %d from %s: %s" % (r.status_code, path, body))
    return r

def cluster_url(cluster):
    # The free payload carries `slug` (canonical page) and `cluster_id`; the last 8 hex
    # chars of the id also resolve, via a 301 to the slug, when slug is missing.
    ident = cluster.get("slug") or cluster.get("short_id") or cluster.get("cluster_id", "").replace("-", "")[-8:]
    return "%s/cluster/%s" % (SITE, ident)

def report_credits():
    # Stderr, so it never pollutes piped output (brief.md, blocklists, JSON).
    # Keys without a daily cap send no remaining-credits header.
    left = ", remaining today: %s" % _credits["remaining"] if _credits["remaining"] is not None else ""
    sys.stderr.write("[threatcluster] credits used this run: %d%s\n" % (_credits["used"], left))

TOOL_SCHEMA = {
    "name": "threatcluster_lookup",
    "description": ("Look up a threat actor, malware family, CVE, vendor, product or campaign in ThreatCluster's "
                    "incident corpus (last 7 days on a free key). Returns matching incident clusters with threat "
                    "scores, related entities, dark-web groups, and citation URLs."),
    "parameters": {
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "What to look up, e.g. 'LockBit', 'CVE-2026-83549', 'Ivanti'"},
            "limit": {"type": "integer", "description": "Max clusters to return (1-10)", "default": 5},
        },
        "required": ["query"],
    },
}

def threatcluster_lookup(query, limit=5):
    data = api_get("/search", q=query, limit=max(1, min(int(limit), 10))).json()
    clusters = []
    for c in data.get("clusters", []):
        clusters.append({
            "title": c.get("ai_title") or c.get("title"),
            "threat_score": c.get("threat_score"),
            "latest_activity": (c.get("date_range_latest") or c.get("updated_at") or "")[:10],
            "summary": c.get("ai_summary"),
            "url": cluster_url(c),
        })
    entities = [{"type": e.get("entity_type"), "value": e.get("entity_value"),
                 "clusters": e.get("cluster_count"),
                 "url": "%s/entities/%s/%s" % (SITE, (e.get("entity_type") or "").replace("_", "-"), e.get("entity_value"))}
                for e in data.get("entities", [])]
    darkweb = [{"type": d.get("type"), "name": d.get("name"), "active": d.get("active"),
                "victim_count": d.get("victim_count")} for d in data.get("darkweb", [])]

    if clusters:
        top = clusters[0]
        answer = ("%d incident cluster(s) in the last %s days match %r; highest-scoring: %r (score %s, %s)."
                  % (len(clusters), data.get("days") or data.get("lookback_days") or 7, query,
                     top["title"], top["threat_score"], top["latest_activity"]))
    else:
        answer = "No incident clusters in the last %s days match %r." % (data.get("days") or 7, query)
    return {
        "query": query,
        "window_days": data.get("days") or data.get("lookback_days"),
        "answer": answer,
        "clusters": clusters,
        "entities": entities,
        "darkweb": darkweb,
        "citations": [c["url"] for c in clusters] + [e["url"] for e in entities[:3]],
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: agent-tool.py <query>")
    print(json.dumps(threatcluster_lookup(" ".join(sys.argv[1:])), indent=2))
    report_credits()
```

 The shell one-liner, `agent-tool.sh`:

```
#!/usr/bin/env bash
# agent-tool.sh: the raw call behind threatcluster_lookup(query): unified search, compact JSON with citations. 5 credits. Free tier OK.
# usage: ./agent-tool.sh lockbit
set -euo pipefail
: "${THREATCLUSTER_API_KEY:?set THREATCLUSTER_API_KEY (free keys: https://threatcluster.io/about/api)}"
BASE="${THREATCLUSTER_API_BASE:-https://threatcluster.io/api/public/v1}"
SITE="${THREATCLUSTER_SITE:-https://threatcluster.io}"
# A tc_... key goes in X-API-Key; anything else is a bearer (e.g. from `tc login`).
if [[ "$THREATCLUSTER_API_KEY" == tc_* ]]; then AUTH="X-API-Key: $THREATCLUSTER_API_KEY"; else AUTH="Authorization: Bearer $THREATCLUSTER_API_KEY"; fi
# tc_get <path> [curl -G args...]: prints the body; on HTTP >= 400 prints the API error to stderr and fails.
tc_get() { local path=$1; shift; local out code
  out=$(curl -sS -G -H "$AUTH" -w $'\n%{http_code}' "$BASE$path" "$@"); code=${out##*$'\n'}
  if [ "$code" -ge 400 ]; then echo "HTTP $code from $path: ${out%$'\n'*}" >&2; return 1; fi; printf '%s' "${out%$'\n'*}"; }
tc_get /search --data-urlencode "q=${1:?query}" --data-urlencode limit=5 \
 | jq --arg site "$SITE" '{query, window_days: .days,
     clusters: [.clusters[] | {title: .ai_title, threat_score, latest_activity: (.date_range_latest[:10]), url: "\($site)/cluster/\(.slug)"}],
     entities: [.entities[] | {type: .entity_type, value: .entity_value, clusters: .cluster_count}],
     darkweb:  [.darkweb[]  | {type, name, victim_count}],
     citations: [.clusters[] | "\($site)/cluster/\(.slug)"]}'
```

 On GitHub: [agent-tool.py](https://github.com/Jam0k/Cyber-Threat-Intelligence-API/blob/main/examples/scripts/agent-tool.py) and [agent-tool.sh](https://github.com/Jam0k/Cyber-Threat-Intelligence-API/blob/main/examples/scripts/agent-tool.sh).

## Output

From a run on 29 September 2026 against the live API. Yours will differ.

```
{
  "query": "citrix netscaler",
  "window_days": 3650,
  "answer": "5 incident cluster(s) in the last 3650 days match 'citrix netscaler'; highest-scoring: 'Critical Zero-Day Exploits in Citrix NetScaler Confirmed by CISA' (score 80.0, 2026-09-29).",
  "clusters": [
    {
      "title": "Critical Zero-Day Exploits in Citrix NetScaler Confirmed by CISA",
      "threat_score": 80.0,
      "latest_activity": "2026-09-29",
      "summary": "On September 26, 2026, CISA confirmed the active exploitation of two critical zero-day vulnerabilities in Citrix NetScaler, identified as CVE-2026-88771 and CVE-2026-88772, both with a CVSS score of 9.5. These vulnerabilities allow remote code execution and affect all default configurations of NetScaler ADC and Gateway. Reports indicated that administrators were advised to disconnect their systems without prior explanation, signaling ongoing exploitation. Citrix released security updates on September 27, 2026, but the vulnerabilities had already been exploited before patches were available. The vulnerabilities stem from improper input validation and a buffer overflow, impacting numerous organizations worldwide. The National Cybersecurity Centre of the Netherlands alerted local organizations based on information from a European CERT. The situation underscores the urgency for affected organizations to apply the patches immediately.\n\nKey Points:\n\u2022 CISA confirmed active exploitation of two critical zero-day vulnerabilities in Citrix NetScaler.\n\u2022 Vulnerabilities CVE-2026-88771 and CVE-2026-88772 allow remote code execution with a CVSS score of 9.5.\n\u2022 Administrators were urged to disconnect systems before official patch release, indicating ongoing attacks.",
      "url": "https://threatcluster.io/cluster/critical-zero-day-exploits-in-citrix-netscaler-confirmed-by--5b100c3f"
    },
    {
      "title": "Critical Zero-Day Vulnerabilities in Citrix NetScaler Under Active Exploitation",
      "threat_score": 82.25,
      "latest_activity": "2026-09-29",
      "summary": "Citrix has disclosed multiple critical vulnerabilities in its NetScaler ADC and Gateway products, with two zero-day vulnerabilities (CVE-2026-88771 and CVE-2026-88772) actively exploited in the wild. These vulnerabilities allow unauthenticated remote code execution and denial of service, affecting all default configurations. Citrix released patches on September 27, 2026, and cybersecurity agencies, including CISA, have urged immediate updates. The vulnerabilities have been added to CISA's Known Exploited Vulnerabilities Catalog. Other vulnerabilities disclosed include CVE-2026-88773 through CVE-2026-88778, with CVSS scores ranging from 7 to 9.5. Organizations are advised to check for signs of compromise before applying updates, as exploitation is confirmed globally. The situation is critical, with significant implications for organizations using Citrix products.\n\nKey Points:\n\u2022 Two critical zero-day vulnerabilities (CVE-2026-88771, CVE-2026-88772) are actively exploited.\n\u2022 Citrix has released urgent patches for eight vulnerabilities affecting NetScaler ADC and Gateway.\n\u2022 CISA has added the vulnerabilities to its Known Exploited Vulnerabilities Catalog.",
      "url": "https://threatcluster.io/cluster/critical-zero-day-vulnerabilities-in-citrix-netscaler-under--16a7b04e"
    },
    {
      "title": "Citrix NetScaler Zero-Days Exploited: Urgent Patches Released",
      "threat_score": 74.75,
      "latest_activity": "2026-09-29",
      "summary": "Citrix confirmed active exploitation of two critical zero-day vulnerabilities in its NetScaler products, CVE-2026-88771 and CVE-2026-88772, on September 27, 2026. These vulnerabilities, rated 9.5 on the CVSS scale, allow remote code execution and affect all NetScaler appliances in default configurations. The earliest known exploitation attempt occurred on September 24, 2026, when GreyNoise detected a malicious cyber actor attempting to exploit a Citrix NetScaler Gateway. Citrix's delayed communication left customers relying on unofficial channels for threat information. As of September 29, 2026, over 50,000 instances of Citrix NetScaler devices were identified as potentially vulnerable. Citrix has released patches and provided indicators of compromise to assist customers. Attribution for the attacks remains under investigation, with concerns about financially motivated cybercriminals and state-sponsored groups targeting these vulnerabilities.\n\nKey Points:\n\u2022 Citrix confirmed active exploitation of two critical zero-days in NetScaler products.\n\u2022 Patches were released on September 27, 2026, after a significant communication delay.\n\u2022 Over 50,000 Citrix NetScaler instances are potentially vulnerable to these exploits.",
      "url": "https://threatcluster.io/cluster/citrix-netscaler-zero-days-exploited-urgent-patches-released-10cc0704"
    },
    {
      "title": null,
      "threat_score": 62.13,
      "latest_activity": "2026-09-28",
      "summary": null,
      "url": "https://threatcluster.io/cluster/086b5e0b"
    },
    {
      "title": "Critical Zero-Day Exploits Target Citrix and Other Major Platforms",
…
```

 The summaries in this output are written by a model from news reports. Their CVSS figures are what those reports said at the time (9.5 for both Citrix CVEs). The CVE records themselves carry NVD's scores: 9.8 for CVE-2026-88771 and 8.1 for CVE-2026-88772, as the CVE triage script shows. Use the CVE record, not a summary, for scoring.

The fourth cluster has title and summary null: it had no title or summary yet when the run was captured. Your agent code should skip or retry rows without a title rather than show them.

window_days reads 3650 in this capture. It reports the search window the API applied; a free key's window is clamped to 7 days, so on a free key it reads 7 and only clusters from the last 7 days come back.

Register TOOL_SCHEMA with your model client, hand it threatcluster_lookup, and have the agent quote the citations it returns.

## Background

Tool calling lets a language model ask your code to run a named function and read the result. A function that returns a short answer plus a list of URLs lets the model cite its sources instead of guessing.

- [Claude docs: tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OpenAI docs: function calling](https://developers.openai.com/api/docs/guides/function-calling)

## This function or the MCP server

|  | This function | MCP server |
| --- | --- | --- |
| What you run | Your own agent code calls a Python function | Your MCP client (Claude, Cursor, VS Code) connects to the server |
| Tools | One: threatcluster_lookup | Ten read-only tools: search, threats, CVEs, entities and leak-site victims |
| Setup | Copy one file, register TOOL_SCHEMA | Add the server to the client config |

## Problems you may hit

| Error | What to do |
| --- | --- |
|  | Empty clusters list on a free key for an older story: a free key searches the last 7 days only. Starter searches 90 days. |
| HTTP 401 | the key is missing, mistyped or revoked. Check THREATCLUSTER_API_KEY; a key starts with tc_live_ or tc_agent_. |
| HTTP 429 rate_limit_exceeded | a free key allows 30 requests a minute. The script waits 2.1 seconds between calls, so this only happens if you run several scripts at once. |
| HTTP 429 daily_budget_exceeded | a free key has 100 credits a day. The budget refills at 00:00 UTC; GET /me (free) shows what is left. |

## FAQ

What does one run cost?
5 credits per run. Every response says what it cost in X-Request-Cost, and a call that finds nothing is refunded.

Does it work on a free key?
Yes. A free key has 100 credits a day, 30 requests a minute and the last 7 days of data, which covers this script.

Why is my output different from this page?
The output here is from a run on 29 September 2026. The corpus changes every hour, so a run today returns different records.

What is tool calling?
A model asks your code to run a named function with arguments, then reads what it returns. Claude calls it tool use; OpenAI calls it function calling.

What is the citations list?
The ThreatCluster URLs behind the answer, so the model can quote a source for each claim.

Should I use this or the MCP server?
Use this function when you write your own agent code. Use the MCP server when your client already speaks MCP.

## Related

[Claude integration · agent keys and the CLI as a tool · →](https://threatcluster.io/integrations/claude) · [Brand and domain dark-web monitor · Are my brands or domains showing up on the dark web? · →](https://threatcluster.io/build/brand-domain-monitor) · [CVE triage: KEV and EPSS filter · From a list of CVE ids, keep only the ones that matter right now. · →](https://threatcluster.io/build/cve-triage) · [Exploited this week · CVEs from the last 7 days that are in KEV or have a public exploit. · →](https://threatcluster.io/build/exploited-this-week)

---
Canonical: https://threatcluster.io/build/agent-tool  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
