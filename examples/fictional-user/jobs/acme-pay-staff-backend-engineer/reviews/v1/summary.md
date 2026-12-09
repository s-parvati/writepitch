# Review round v1: Acme Pay, Staff Backend Engineer (fictional)

Readiness 7.3 (ATS 8.0 × 20%, recruiter 7.0 × 25%, hiring manager 7.0 × 35%, panel 7.5 × 20%). Gates: ATS parse PASS; fact audit 100% supported, 0 unsupported, 0 conflict.
Level calibration: best fit Senior (STRONG), Staff BORDERLINE (6.5), Principal NOT SUPPORTED.

Most likely reason for rejection: no project on the page crosses team lines, which the JD names as a must.

| Finding | Tag | Stages | Raised by | Fix |
|---|---|---|---|---|
| No cross-team project shown | MISSING_EVIDENCE | recruiter, hiring manager | recruiter, HM, level | Ask Jordan: did the idempotency layer require agreement from the 4 owning teams? If yes, say so. |
| "Correct under retries" has no mechanism | UNSUPPORTED_CLAIM | panel | panel | Name the mechanism from the facts (idempotency keys stored in PostgreSQL) once Jordan confirms. |
| "Design reviews" appears once, not tied to outcomes | SAFE_REWRITE | hiring manager | HM | Merge with the tech lead bullet. |
| No double-entry experience | NOT_FIXABLE | hiring manager | HM | Leave; prepare an interview answer. |

Disagreement: the ATS reviewer wants "payments" in the summary twice; the hiring manager flags the summary as keyword-heavy already. Call: keep one mention.

Questions for Jordan:
1. Did the idempotency layer need sign-off from other teams? How many?
2. What stored the idempotency keys, and what happened on replay?
