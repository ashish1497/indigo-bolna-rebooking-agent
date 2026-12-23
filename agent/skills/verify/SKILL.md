# Skill: verify
When: start of every call, before any booking detail is shared.
Steps: ask PNR + last name → normalise PNR (strip spaces, uppercase, spoken digits) → get_booking.
Retry: 1st 404 → ask to spell both again; 2nd 404 → transfer_to_human. Unknown PNR and wrong name both count.
Never: share name/flight/fare before success; say which field was wrong; greet by name before verify.
Tests: eval 2, 3, 4, 12, 17.
