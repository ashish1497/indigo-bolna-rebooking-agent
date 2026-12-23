"""Pull the latest N calls for an agent and print transcript + latency summary.
Usage: BOLNA_API_KEY=... python3 scripts/grade_call.py <agent_id> [n]"""
import json, os, sys, statistics, urllib.request
aid = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
req = urllib.request.Request(f"https://api.bolna.ai/v2/agent/{aid}/executions?page_size={n}", headers={"Authorization": f"Bearer {os.environ['BOLNA_API_KEY']}"})
for e in json.load(urllib.request.urlopen(req))["data"][:n]:
    ld = e.get("latency_data") or {}
    llm = {t["turn"]: t["time_to_first_token"] for t in (ld.get("llm") or {}).get("turns", []) if t.get("time_to_first_token")}
    tts = {t["turn"]: t["time_to_first_token"] for t in (ld.get("synthesizer") or {}).get("turns", []) if t.get("time_to_first_token")}
    resp = sorted(llm[k] + tts.get(k, 0) for k in llm)
    print(f"== {e['id']}  {e['created_at']}  status={e['status']}  cost={e.get('total_cost')}")
    if resp: print(f"   response latency (LLM first token + TTS first audio): median {statistics.median(resp):.0f} ms, worst {max(resp):.0f} ms over {len(resp)} turns")
    print(f"   interruptions: {(ld.get('interruption_stats') or {}).get('user_interrupted_agent_count')}  transfer: {bool(e.get('transfer_call_data'))}  recording: {(e.get('telephony_data') or {}).get('recording_url')}")
    print(e.get("transcript"))
