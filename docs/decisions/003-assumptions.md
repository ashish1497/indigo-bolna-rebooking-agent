# 003 Assumptions (questions window closed)
- Transfer target: the builder's own phone number (stand-in for the IndiGo support desk).
- Tool error proof (test 13): a separate agent variant whose get_booking uses a wrong mock key → 401.
- Early refund request: agent first asks about the trip (what, why, how it happened), shares options, refunds only after all are declined and a clear yes.
- Slow tool: no trigger in the pack. Covered by pre-call messages plus the failure line.
- Agent never greets by name before verification; one link serves all test PNRs.
