# Recruiter search test

How your profile fares in the searches a recruiter would likely run for your target roles. An approximation of how recruiter tools weigh fields, not any vendor's ranking.

| Search | Result | Weak or missing |
|---|---|---|
| Staff backend engineer, payments | MISSED | staff backend engineer / staff software engineer / staff engineer (missing); payments / billing (weak); kafka (weak) |
| Senior backend engineer, distributed systems | WEAK | distributed systems / event-driven (weak) |
| Payments platform engineer, Java | MISSED | payments engineer / platform engineer (missing); payments (missing); pci dss (missing) |

## Detail

### Staff backend engineer, payments: MISSED
- title: staff backend engineer | staff software engineer | staff engineer: missing
- must: go | golang: strong (in headline, skills)
- must: payments | billing: weak (in experience)
- must: kafka: weak (in about, experience)
- nice: ledger: missing
- nice: idempotency: present (in about)
- nice: postgresql: present (in skills, experience)
- location: denver | remote: strong (in location, open to work)

### Senior backend engineer, distributed systems: WEAK
- title: senior backend engineer | senior software engineer: strong (in headline, current title, open to work)
- must: go | golang: strong (in headline, skills)
- must: distributed systems | event-driven: weak (in about)
- location: denver | remote: strong (in location, open to work)

### Payments platform engineer, Java: MISSED
- title: payments engineer | platform engineer: missing
- must: java: strong (in skills)
- must: payments: missing
- must: pci dss: missing
- location: remote: strong (in open to work)

## Fixes (backed by your keyword bank)

- **event-driven**: put it in Skills (now only in About or Experience)
- **kafka**: put it in Skills (now only in About or Experience)
- **payments**: put it in Skills and the headline

## Titles

Add target titles you have not held to your open-to-work titles, where only recruiters see them. Put a title in the headline only if you have held it or it describes your current work.

- payments engineer
- staff backend engineer

## Not in your keyword bank yet

Check your facts. If one backs the term, add it to `profile/keyword_bank.md` as backed and rerun.

- ledger

## Not backed by your facts (do not add)

Recruiters search for these, but your facts do not support them. They belong in `facts/gaps.md`.

- pci dss

