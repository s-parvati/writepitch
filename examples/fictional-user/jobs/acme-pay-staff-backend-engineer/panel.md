# Review panel: Acme Pay, Staff Backend Engineer, Ledger

Ladder: Engineering IC · Target rung: Staff · Rungs for level calibration: Senior / Staff / Principal
Confirmed by user: yes

## 1. ATS (unknown vendor) · weight 20%
- Must find: "event-driven", "Kafka", "PostgreSQL", "payments", "PCI DSS", "design reviews", "mentor", "Go"
- Instant no: no payments terms anywhere; title history that stops at mid-level

## 2. Recruiter: senior technical recruiter, in-house · weight 25%
- Who: screens 150 applicants for one Staff role; submits 6 to the hiring manager
- First look (10 seconds): current title, years, payments in the last role
- Must see: 8+ years, payments experience, a project that crossed team lines
- Instant no: job hopping, or no sign of technical leadership

## 3. Hiring manager: Engineering Manager, Ledger (per the JD) · weight 35%
- Who: owns the Ledger team of 6 and its on-call; needs a technical leader who can carry design decisions
- First look: does this person already make decisions at the level of a system, not a ticket?
- Must see: "leading cross-team technical projects without formal authority"; correctness under "retries, partial failures and replays"; mentoring
- Instant no: only feature work; no ownership of a production system's correctness

## 4. Panel interviewer: Principal engineer, Payments platform · weight 20%
- Who: runs the design-review bar; will spend an hour on one past design
- Will probe: the idempotency layer, exactly-once claims, how the Kafka migration handled replays
- Instant no: claims about correctness with no mechanism

## Level calibration and fact audit
Reported beside the score, not weighted.

## Hardest audience for this candidate
The panel interviewer: the resume claims an idempotency layer and an event-driven migration, and a principal engineer will test both in depth. Jordan should have the design story for each ready.
