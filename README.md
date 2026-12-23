# IndiGo flight rebooking voice agent (Bolna)

Outbound call to a passenger whose flight is cancelled. Riya verifies PNR + last name, explains the cancellation, offers up to 3 flights with free seats, then rebooks one or refunds in full, only after a clear yes. Transfers to a human when asked, or after two failed verifications or a tool failure.

Case study for Mesa School. Mock API and mock data. Not affiliated with or endorsed by IndiGo.

- **Talk to the agent (web call): https://ashish1497.github.io/indigo-bolna-rebooking-agent/**
- Call recordings: https://ashish1497.github.io/indigo-bolna-rebooking-agent/recordings/
- Bolna agent ID: `7cbab7e2-6249-44fe-bec8-3a2cee872f4e`
- Test variants: 401 test `28311902-a226-4798-a81c-5e289edd5650`, slow-tool test `2126ef0b-1f62-470d-8902-fcb94353f264` (`scripts/deploy_agent.py --variant 401|slow`)
- Plain widget page (fallback): https://ashish1497.github.io/indigo-bolna-rebooking-agent/classic/
- Prompt: `agent/system_prompt.md`
- Tool JSON: `bolna-tools/airline/`
- Eval set: `evals/eval_set.md` · Test log: `evals/test_log.md`
- One pager: `one-pager/`
- Architecture + decisions: `docs/`

```
config/settings.yaml        models, voice, latency budget
agent/system_prompt.md      the prompt Bolna runs (state machine)
agent/skills/*/SKILL.md     verify, offer, rebook, refund, handoff, failure, close
bolna-tools/airline/*.json  4 API tools + transfer + 401 and slow-tool test variants
scripts/deploy_agent.py     pushes prompt + tools to Bolna (key from env only)
scripts/pull_calls.py       pulls executions into the test log
evals/                      eval set, API check, test log
```

Deploy: `BOLNA_API_KEY=... TRANSFER_NUMBER=+91... python3 scripts/deploy_agent.py --agent-id <id>`. The Bolna key is never stored in this repo.
