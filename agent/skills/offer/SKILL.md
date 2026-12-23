# Skill: offer
When: get_booking success with status cancelled.
Steps: empathy line → get_alternative_flights → speak `message` (already skips full flights) → "Which works best?"
Never: offer seats_left 0 options (SB8M4Q OPT-1 6E 223); add flights not in the response; say "OPT-1".
Not cancelled → no action, close.
Tests: eval 5, 6, 20.
