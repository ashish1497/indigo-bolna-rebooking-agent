"""Create or update the IndiGo rebooking agent on Bolna from repo files.
Usage: BOLNA_API_KEY=... TRANSFER_NUMBER=+91... python3 scripts/deploy_agent.py [--agent-id ID] [--variant 401|slow]
The Bolna key is read from the environment only. Never commit it."""
import json, os, sys, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = os.environ["BOLNA_API_KEY"]
TRANSFER = os.environ.get("TRANSFER_NUMBER", "")
args = sys.argv[1:]
agent_id = args[args.index("--agent-id") + 1] if "--agent-id" in args else None
variant = args[args.index("--variant") + 1] if "--variant" in args else None
variant_401 = variant == "401"
# slow: get_booking points at a public port that never answers, so the call hangs and times out (test 14)
VARIANT_FILE = {"401": "401-test", "slow": "slow-test"}.get(variant)

T = ROOT / "bolna-tools" / "airline"
names = ["get_booking", "get_alternative_flights", "rebook_flight", "refund_booking"]
tools, params = [], {}
for n in names:
    f = T / (f"{n}.{VARIANT_FILE}.json" if (VARIANT_FILE and n == "get_booking") else f"{n}.json")
    t = json.loads(f.read_text())
    tools.append({k: t[k] for k in ("name", "description", "pre_call_message", "parameters", "key")})
    v = dict(t["value"]); v["param"] = json.dumps(v["param"])
    params[n] = v
if TRANSFER:
    tr = json.loads((T / "transfer_to_human.json").read_text())
    tools.append({k: tr[k] for k in ("name", "description", "pre_call_message", "parameters", "key")})
    p = dict(tr["value"]); p["param"] = json.dumps({"call_transfer_number": TRANSFER, "call_sid": "%(call_sid)s"})
    params[tr["name"]] = p

HANGUP_PROMPT = """A conversation is considered complete if any of the following conditions are met:
The assistant has said one of these closing lines (or a line that ends with "Goodbye."):
  "Thank you for your patience, and once again, sorry for the trouble. Thank you for choosing IndiGo, have a safe journey, and Let's IndiGo! Goodbye."
  "I am sorry, I could not connect you to a colleague right now. A colleague from IndiGo will call you back shortly."
  "Of course. A colleague from IndiGo will call you back on this number. Thank you for choosing IndiGo, and Let's IndiGo! Goodbye."
  "Goodbye."
And the user has responded after that with anything, including "goodbye", "bye", "thank you", "thanks", "ok", "okay", "good day", or similar.
The user has said goodbye, bye, or that they need nothing else, and the assistant has replied.
The user has said they are not the passenger and the assistant has closed the call.
The last message in the transcript must be from the user."""
prompt = (ROOT / "agent" / "system_prompt.md").read_text()
name = "IndiGo Rebooking - Riya" + {"401": " (401 test)", "slow": " (slow tool test)"}.get(variant, "")
body = {
  "agent_config": {
    "agent_name": name,
    "agent_welcome_message": "Hello! This is Riya, calling from IndiGo customer support. I am calling about your cancelled IndiGo flight, to help you with a new flight or a refund. May I have your PNR and last name, please?",
    "tasks": [{
      "task_type": "conversation",
      "toolchain": {"execution": "parallel", "pipelines": [["transcriber", "llm", "synthesizer"]]},
      "tools_config": {
        "llm_agent": {"agent_type": "simple_llm_agent", "agent_flow_type": "streaming",
          "llm_config": {"provider": "openai", "family": "openai", "model": "gpt-4.1-mini", "max_tokens": 250, "temperature": 0.2}},
        "synthesizer": {"provider": "elevenlabs", "stream": True, "buffer_size": 200, "audio_format": "wav",
          "provider_config": {"voice": "Riya Rao -  Professional Voice", "voice_id": "vYENaCJHl4vFKNDYPr8y", "model": "eleven_flash_v2_5"},
          "pronunciation_rules": [{"word": "Riya", "say_as": "Ree-yaa"}, {"word": "6E", "say_as": "six E"}, {"word": "PNR", "say_as": "P N R"}]},
        "transcriber": {"provider": "deepgram", "model": "nova-3", "language": "en", "stream": True,
          "encoding": "linear16", "sampling_rate": 16000, "endpointing": 300,
          "keywords": "PNR,IndiGo,6E,refund,rebook,Sharma,Gupta,Das,Kumar"},
        "input": {"provider": "plivo", "format": "wav"},
        "output": {"provider": "plivo", "format": "wav"},
        "api_tools": {"tools": tools, "tools_params": params}
      },
      "task_config": {"hangup_after_silence": 12, "call_terminate": 600, "incremental_delay": 300,
        "number_of_words_for_interruption": 1, "noise_cancellation_level": 80, "hangup_after_LLMCall": True,
        "call_cancellation_prompt": HANGUP_PROMPT,
        "check_if_user_online": True, "welcome_message_delay": 1000, "trigger_user_online_message_after": 8,
        "backchanneling": False, "voicemail": False}
    }]
  },
  "agent_prompts": {"task_1": {"system_prompt": prompt}}
}
url = "https://api.bolna.ai/v2/agent" + (f"/{agent_id}" if agent_id else "")
req = urllib.request.Request(url, data=json.dumps(body).encode(), method="PUT" if agent_id else "POST",
    headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r: print(r.status, r.read().decode())
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode()); sys.exit(1)
