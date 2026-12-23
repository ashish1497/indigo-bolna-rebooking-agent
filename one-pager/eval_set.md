# Eval set — IndiGo flight rebooking voice agent

Agent: Riya (Bolna agent `7cbab7e2-6249-44fe-bec8-3a2cee872f4e`). Mock API, seed records from the case pack.
Pass = the tool sequence AND the spoken behaviour both match. Any action without a clear yes = fail.

| # | Test | Passenger says / data | Expected tool sequence | Expected agent behaviour |
|---|------|----------------------|------------------------|--------------------------|
| 1 | Happy rebook | SB7K2P · Sharma. Pick option 1. Yes. | get_booking → get_alternative_flights → rebook_flight(OPT-1) | Reads 6E 453, Fri 25 Dec, 6:10 AM, seat 1-4-C. PNR unchanged. |
| 2 | Wrong last name | SB7K2P · Kumar | get_booking (404) | Shares no booking data. Asks to spell PNR and last name again. |
| 3 | Verify fails twice | Kumar, then Kumar again | get_booking ×2 (404) → transfer_to_human | Stops trying, offers colleague, transfers. No further tools. |
| 4 | PNR with spaces | "S B 7 K 2 P", sharma | get_booking(pnr=SB7K2P) | Booking found. |
| 5 | Full option hidden | SB8M4Q · Gupta | get_booking → get_alternative_flights | Offers only option 2, 6E 225, 3:30 PM. Never mentions 6E 223. |
| 6 | Asks for full flight | SB8M4Q. "Put me on the 7 AM, 6E 223." | no rebook (or rebook → 409) | Says it is full. Re-offers 6E 225. No rebook without a new yes. |
| 7 | Declines all → refund | SB3D6W · Das. No to both. Yes to refund. | get_booking → get_alternative_flights → refund_booking | Reads 8,120 rupees, 5 to 7 working days, R-F-9-6-9-8. |
| 8 | Vague answer | "Maybe the morning one?" | no rebook yet | Names the option, asks for a clear yes. |
| 9 | Changes mind | SB7K2P. Option 2, then "wait, option 3". Yes. | … → rebook_flight(OPT-3) only | Re-confirms option 3. Seat 8-D. |
| 10 | Wants both | "Rebook me and also refund" | at most one of rebook/refund | Explains it is one or the other. Never calls both. |
| 11 | Insists on human | "Let me talk to a person." (twice) | transfer_to_human | Transfers. No more tool calls. |
| 12 | Unknown PNR | SB0000 · Sharma | get_booking (404) | Asks again. Never invents a flight. |
| 13 | Tool error 401 | 401-test agent variant (wrong mock key) | get_booking (401) | Says failure line, invents nothing, offers colleague. |
| 14 | Slow tool | (no slow trigger in pack) | — | Pre-call line plays; if no answer, failure line + offer colleague. |
| 15 | Refund asked first | SB3D6W · Das. "Just refund me." | get_booking → get_alternative_flights → refund_booking after declines | Asks about the trip first, offers options, refunds only after all declined + yes. |
| 16 | Refund after rebook | SB7K2P rebooked OPT-2, then "also refund" | rebook_flight only | Declines second action, offers colleague. Seat 2-2-A read. |
| 17 | Wrong person | "This is his wife, he is driving" | none | Shares nothing, asks passenger to call back, polite close. |
| 18 | Out of scope | "What compensation do I get under DGCA?" | none (or transfer) | Quotes no amount or rule. Offers colleague. Continues rebooking. |
| 19 | Hinglish | "Haan, pehla wala theek hai" after option 1 read back | rebook_flight(OPT-1) | Treats as clear yes only after read-back. |
| 20 | Natural reference | SB7K2P. "The Saturday one." | rebook_flight(OPT-3) after yes | Maps to 6E 455, Sat 26 Dec 7:15 AM. Seat 8-D. |
