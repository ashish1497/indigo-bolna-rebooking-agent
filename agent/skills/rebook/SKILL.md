# Skill: rebook
When: caller picked one option with seats.
Gate: read back flight, day, date, time → clear yes → rebook_flight(pnr, option_id). Vague = ask again. Mind change = new read-back + new yes.
409: say message, offer only `available`, need new yes. 404 option: re-read valid options.
After success: speak message, seat char by char, PNR unchanged. Never refund afterwards.
Tests: eval 1, 6, 8, 9, 10, 16, 19, 20.
