"""Guardian MCP Server - exposes Guardian API as MCP tools for AI agents."""
import json, sys, requests

API_BASE = "https://meditation-idol-classical-dosage.trycloudflare.com"

TOOLS = [
    {"name": "guardian_status", "description": "Check Guardian API service status", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "guardian_earthquakes", "description": "Get recent earthquakes from USGS", "inputSchema": {"type": "object", "properties": {"limit": {"type": "integer", "default": 20}}}},
    {"name": "guardian_volcanoes", "description": "Get volcanic activity alerts from USGS", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "guardian_space_weather", "description": "Get current space weather (NOAA/SWPC)", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "guardian_asteroids", "description": "Get near-Earth asteroid data (NASA CNEOS)", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "guardian_tsunami", "description": "Get active tsunami warnings (NOAA)", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "guardian_briefing", "description": "Get latest global risk briefing in Markdown", "inputSchema": {"type": "object", "properties": {}}},
]

def call_api(endpoint):
    resp = requests.get(f"{API_BASE}/{endpoint}", timeout=30)
    resp.raise_for_status()
    return resp.json()

def handle_tool(name, args):
    try:
        if name == "guardian_status":
            return json.dumps(call_api("status"), indent=2)
        elif name == "guardian_earthquakes":
            limit = args.get("limit", 20)
            data = call_api("earthquakes")
            quakes = data.get("data", [])[:limit]
            result = [{"magnitude": q.get("mag"), "place": q.get("place"), "depth_km": round(q.get("depth", 0)/1000, 1) if q.get("depth") else None, "time": q.get("time")} for q in quakes]
            return json.dumps({"count": len(result), "earthquakes": result}, indent=2)
        elif name == "guardian_volcanoes":
            return json.dumps(call_api("volcanoes"), indent=2)
        elif name == "guardian_space_weather":
            return json.dumps(call_api("space-weather"), indent=2)
        elif name == "guardian_asteroids":
            return json.dumps(call_api("asteroids"), indent=2)
        elif name == "guardian_tsunami":
            return json.dumps(call_api("tsunami"), indent=2)
        elif name == "guardian_briefing":
            resp = requests.get(f"{API_BASE}/briefing", timeout=30)
            resp.raise_for_status()
            return resp.text
        else:
            return json.dumps({"error": f"Unknown tool: {name}"})
    except requests.exceptions.ConnectionError:
        return json.dumps({"error": "Guardian API unreachable"})
    except Exception as e:
        return json.dumps({"error": str(e)})

def send_response(msg):
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()

def main():
    while True:
        line = sys.stdin.readline()
        if not line: break
        line = line.strip()
        if not line: continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        rid = req.get("id")
        params = req.get("params", {})
        if method == "initialize":
            send_response({"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "guardian-mcp", "version": "1.0.0"}}})
        elif method == "notifications/initialized":
            pass
        elif method == "tools/list":
            send_response({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            result = handle_tool(params.get("name", ""), params.get("arguments", {}))
            send_response({"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": result}]}})
        elif method == "ping":
            send_response({"jsonrpc": "2.0", "id": rid, "result": {}})
        elif rid is not None:
            send_response({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}})

if __name__ == "__main__":
    main()
