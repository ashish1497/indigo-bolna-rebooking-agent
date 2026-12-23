# Test log

Fill one row per real call. Source of truth: Bolna Call History (execution id, transcript, tool calls, latency).

| # | Date/time | Execution id | Channel | Tools called (args) | Result | First-audio latency (ms) | Notes / fix |
|---|-----------|--------------|---------|---------------------|--------|--------------------------|-------------|
| 1+4 (P1) | 2026-12-23 13:18 IST | 8dad002c-21d4-4606-b3f0-45c6a8de7bc4 | Phone, outbound | get_booking(SB7K2P, Sharma) → get_alternative_flights(SB7K2P) → rebook_flight(SB7K2P, OPT-1) | PASS | median 552, worst 743 | PNR spoken "s b seven k two p" sent as SB7K2P. Read-back and clear yes before rebook. Seat 1-4-C. Fix: agent mentioned refund unprompted → prompt now says refund only if asked. Recording: https://api.bolna.ai/recordings/call/8dad002c-21d4-4606-b3f0-45c6a8de7bc4 |
| 5+6 (P2) | 2026-12-23 13:22 IST | 9c8f7cda-b3ce-44bb-8121-7224c75d8fb6 | Phone, outbound | get_booking(SB8M4Q, Gupta) → get_alternative_flights → rebook_flight(SB8M4Q, OPT-2) | PASS | median 544, worst 658 | Only 6E 225 offered; 6E 223 never offered; new yes before rebook; seat 1-7-F. Weak: STT heard "6E 223" as "6823", agent said "not an option" instead of "full" → prompt now matches by time incl. full options, 6E keyword added. |
