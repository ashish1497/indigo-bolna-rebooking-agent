# Architecture

Caller (web call / phone) → Bolna telephony → Deepgram nova-3 STT (streaming) → GPT-4.1-mini with system prompt + 5 tools → ElevenLabs Flash v2.5 TTS → caller.

Tools (Bolna `custom_task`, HTTP to mock IndiGo API, Bearer class key):
- get_booking GET /v1/airline/bookings — verify gate
- get_alternative_flights GET /v1/airline/alternatives — options, message skips full ones
- rebook_flight POST /v1/airline/rebook — only after read-back + clear yes
- refund_booking POST /v1/airline/refund — only after all declined + clear yes
- transfer_to_human — Bolna `transfer_call` to support number

State machine in the prompt: OPEN → VERIFY (2 tries) → EXPLAIN → OFFER → CONFIRM (gate) → ACT → CLOSE, with HANDOFF and FAILURE reachable from any state.
Skills pattern: each state has `agent/skills/<name>/SKILL.md` (when, steps, never, tests). The prompt is one file because Bolna loads one system prompt; skills document and test each section.

Source of truth: repo files. `scripts/deploy_agent.py` pushes prompt + tools to Bolna, so the dashboard never drifts from git.
