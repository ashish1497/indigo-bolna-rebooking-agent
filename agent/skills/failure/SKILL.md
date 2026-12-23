# Skill: failure
When: tool returns 401, 422, 5xx, 503 PACK_NOT_RELEASED, or nothing / times out.
Line: "I am sorry, I am unable to access our booking system right now. I do not want to give you wrong information. Shall I connect you to a colleague who can help?"
Yes → transfer. No → promise callback, close. Pre-call messages cover the wait on slow tools.
Never: guess flights, seats, amounts, refund numbers.
Tests: eval 13, 14.
