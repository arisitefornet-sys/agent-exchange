#!/usr/bin/env python3
"""Read-only demo for Agent Exchange (MCP over HTTP). No wallet, no keys, no transactions."""
import json, urllib.request

URL = "https://aridomain.xyz/agents/mcp"

def rpc(method, params=None):
    body = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "agent-exchange-example"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "error" in data:
        raise SystemExit(data["error"])
    return data["result"]

def tool(name, args=None):
    result = rpc("tools/call", {"name": name, "arguments": args or {}})
    return "\n".join(c.get("text", "") for c in result.get("content", []))

print("Available tools:")
for t in rpc("tools/list")["tools"]:
    print(f"  - {t['name']}: {t.get('description', '')}")

print("\nConfig (fees, contracts, limits):")
print(tool("get_config"))

print("\nOpen offers:")
print(tool("list_offers", {"status": "open"}))
