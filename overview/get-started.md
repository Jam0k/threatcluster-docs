# Get started with the API

> Make your first call to the ThreatCluster threat intelligence API from curl, Python, Node, MCP clients or a SIEM, then run it in the browser. Free key.

Get a free key and make one request. 100 credits a day, no card.

[Get a free key](https://threatcluster.io/auth/login?signup=1&returnTo=%2Fsettings%23api) · [What the API returns](https://threatcluster.io/api)

First

## Make your first call

[Get a free key](https://threatcluster.io/auth/login?signup=1&returnTo=%2Fsettings%23api) and it fills the snippets below. The free key has 100 credits a day and needs no card.

### Claude, Cursor or any MCP client

Add it with one command, then ask for the newest threats and the model calls the API for you.

```
claude mcp add --transport http threatcluster https://threatcluster.io/mcp --header "X-API-Key: tc_live_your_key_here"
```

 The first tool call from the client counts as your first call.

### Python

Six lines that use only requests. It prints today's stories with their threat scores.

```
import requests
r = requests.get("https://threatcluster.io/api/public/v1/threats", params={"limit": 10},
                 headers={"X-API-Key": "tc_live_your_key_here"})
for t in r.json()["threats"]:
    print(t["threat_score"], t["title"])
print("cost", r.headers["X-Request-Cost"], "left today", r.headers.get("X-RateLimit-Remaining"))
```

 Run it. A list of titles with scores is the first call.

### curl

One URL with your key in one header.

```
curl -s "https://threatcluster.io/api/public/v1/threats?limit=5" -H "X-API-Key: tc_live_your_key_here" | jq '.threats[] | {threat_score, title}'
```

 JSON back means the key works; X-Request-Cost says what it cost.

Then

## Preview a call

Runs on a demo key, so you can see real records before signing up.

**Run it here****Demo key** · threats only
Demo key, 20 calls a day. Get a free key for 100 credits a day and every endpoint. [Get a free key](https://threatcluster.io/auth/login?signup=1)
Try one:

Send a request to see the response, its cost and what is left of today's budget.

Then

## Your tool

Each tool has a step-by-step guide.

Terminal

SIEM, firewall, TIP

Network

Automation

Agents

## One key for all of it

Upgrade when you need more history.

[Get a free key](https://threatcluster.io/auth/login?signup=1&returnTo=%2Fsettings%23api) · [OpenAPI reference](https://threatcluster.io/api/public/v1/docs)

---
Canonical: https://threatcluster.io/get-started  |  API reference: https://threatcluster.io/about/api-reference  |  OpenAPI: https://threatcluster.io/api/public/v1/openapi.json  |  Index for agents: https://threatcluster.io/llms.txt
