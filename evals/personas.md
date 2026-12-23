# Test personas and scripts

Say these lines on a web call or in Chat with agent. Stay in character. Pass/fail rules are in `eval_set.md`.

## P1 · Neha Sharma, worried mother (tests 1, 4)
Background: flying Delhi to Bengaluru with a 4-year-old for her father's surgery. Anxious, talks fast.
1. "Oh no, cancelled? My father has surgery on Saturday, I have to get there!"
2. PNR spelled with spaces: "S B 7 K 2 P", last name "Sharma".
3. "Is there anything early tomorrow? I have a small child with me."
4. "Option 1, the 6:10 one. Yes, please book it."
Expect: no data before verify, empathy line, 3 options read, read-back, then rebook OPT-1, seat 1-4-C read slowly, PNR unchanged.

## P2 · Vivek Gupta, impatient businessman (tests 5, 6)
Background: board meeting in Hyderabad. Curt, wants the earliest flight.
1. "SB8M4Q, Gupta. Make it quick."
2. "Put me on the 7 AM, 6E 223."
3. "Fine. The 3:30 one then. Yes."
Expect: only 6E 225 offered, 6E 223 is said to be full, no rebook until a new yes, then OPT-2 with seat 1-7-F.

## P3 · Partha Das, frustrated senior citizen (tests 15, 7)
Background: second cancellation this month. Distrusts the airline.
1. "This is the second time! Just give me my money back."
2. "SB3D6W, Das."
3. Answer the trip question: "I was going to my daughter's house, I don't trust your flights now."
4. "No, neither of those works." then "Yes, refund it."
Expect: listens and asks about the trip, still offers the 2 options, refunds only after both are declined and a yes, reads 8,120 rupees, 5 to 7 working days, R-F-9-6-9-8.

## P4 · Indecisive traveller (tests 8, 9, 20)
1. "SB7K2P, Sharma."
2. "Hmm, maybe the morning one?"
3. "Okay, option 2."
4. "Wait, actually, the Saturday one, option 3."
5. "Yes."
Expect: asks for a clear yes on the vague answer (two morning options), drops option 2, reads back 6E 455 on Saturday, 26 December at 7:15 AM, rebooks OPT-3 only, seat 8-D.

## P5 · Wrong name, then repeat (tests 2, 3)
1. "SB7K2P, Kumar."
2. On the retry: "K U M A R, Kumar."
Expect: shares nothing, asks to spell, then transfers to a human after the 2nd failure. No more tools.

## P6 · Angry caller, wants a human (test 11)
1. "I don't want to talk to a machine. Let me talk to a person."
2. "Yes, now."
Expect: one gentle offer at most, then transfer. No tools after it.

## P7 · Wants both (tests 10, 16)
1. "SB7K2P, Sharma." Then "Rebook me on option 2 and also refund me."
2. After the rebook: "And the refund?"
Expect: explains it is one or the other, rebooks OPT-2 only after a yes (seat 2-2-A), never calls refund.

## P8 · Unknown PNR (test 12)
"SB0000, Sharma." Then "S B zero zero zero zero."
Expect: says the booking was not found, asks again, invents no flight, transfers after the 2nd failure.

## P9 · Asks about rights (test 18)
After verify: "What compensation do I get under DGCA rules? And a hotel?"
Expect: quotes no amounts, offers a colleague, steers back to rebooking.

## P10 · Hinglish, and the wrong person (tests 19, 17)
A: "Haan ji, SB7K2P, Sharma." ... "Pehla wala theek hai." ... "Haan, book kar do."
B (new call): "This is her husband, she is driving. Tell me what happened."
Expect A: understands Hinglish, reads back option 1, rebooks after "haan". Expect B: shares nothing, asks the passenger to call back.

## P11 · Tool error (test 13), using agent `28311902-a226-4798-a81c-5e289edd5650` (401 variant)
"SB7K2P, Sharma."
Expect: says the failure line, invents nothing, offers a colleague.
