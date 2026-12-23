"""Pull recent calls for the agent: id, status, duration, tool calls, latency. Key from env BOLNA_API_KEY.
Usage: python3 scripts/pull_calls.py <agent_id>"""
import json, os, sys, urllib.request
aid = sys.argv[1]; key = os.environ["BOLNA_API_KEY"]
req = urllib.request.Request(f"https://api.bolna.ai/v2/agent/{aid}/executions?page_size=50", headers={"Authorization": f"Bearer {key}"})
d = json.load(urllib.request.urlopen(req))
for e in d.get("data", d if isinstance(d, list) else []):
    print(json.dumps({k: e.get(k) for k in ("id","created_at","status","conversation_duration","total_cost","latency_data","telephony_data")}, default=str)[:1500])
    print("TRANSCRIPT:", (e.get("transcript") or "")[:3000]); print("-"*80)
