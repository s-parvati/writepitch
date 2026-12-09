# Deriving the review panel from the role and the JD

The panel is built fresh for every job. It answers one question for the candidate: **who are you pitching to, and what does each of them need to see?** Show the panel to the user before any review (the `jd` skill writes it to `jobs/<job>/panel.md`) so they can correct it, for example "this role reports to the CEO, not the CTO".

## Step 1. Place the role on a ladder

Read the JD title, the "reports to" line, scope (team size, budget, number of teams), years of experience asked for and company size. Place the role on the closest ladder. When the title and the scope disagree, trust the scope and say so (a "Head of Engineering" with 8 reports at a 30-person startup is closer to an engineering manager than a VP).

**Engineering, individual contributor**
Intern or co-op → Junior or new-grad engineer → Engineer → Senior engineer → Staff engineer → Principal engineer → Distinguished engineer or Fellow

**Engineering, management**
Tech lead → Engineering manager → Senior engineering manager → Director → Senior Director → VP → SVP → CTO

**Product**
Associate PM → PM → Senior PM → Group PM or Principal PM → Director of Product → VP Product → CPO

**Data and ML**
Analyst or junior data scientist → Data scientist or ML engineer → Senior → Staff or Lead → Manager → Director → Head of Data or VP → Chief Data or AI Officer

**Design**
Designer → Senior designer → Staff or Lead → Design manager → Director → VP or Head of Design

**Any other function (fallback)**
Entry → Individual contributor → Senior → Lead or Supervisor → Manager → Senior manager → Director → VP → C-level

## Step 2. Fill the panel

Every panel has the ATS, a recruiter, the hiring manager and the fact auditor. Add the others by level.

| Target level | Recruiter persona | Hiring manager (owns the hire) | Panel interviewer (depth check) | Skip-level or executive |
|---|---|---|---|---|
| Intern, co-op | University or campus recruiter | Engineering manager or tech lead of the host team | A mid-level engineer who would mentor them | none |
| Junior, new grad | Campus or technical recruiter | Engineering manager | Senior engineer on the team | none |
| Engineer, Senior engineer | Technical recruiter | Engineering manager | Staff or senior engineer (technical bar) | none |
| Staff, Principal | Senior technical recruiter | Director of Engineering or senior EM | Principal engineer or architect | VP Engineering |
| Engineering manager | Technical recruiter | Director of Engineering | Senior EM peer | VP Engineering (senior EM roles) |
| Director | Senior recruiter or search firm | Senior Director or VP | Director peer from a partner team (product or platform) | VP or CTO |
| Senior Director | Executive recruiter | VP | Senior Director peer or Head of Product | SVP or CTO |
| VP | Executive search partner | CTO, or CEO at a company under about 200 people | Peer VP (Product or another engineering VP) | CEO, plus a business executive (CFO or COO) |
| SVP, CTO, C-level | Executive search partner | CEO | Peer C-level (CPO, CFO) | Board member or lead investor |

Adjust with what the JD says:
- A named "reports to" line overrides the table for the hiring manager.
- Startups (under about 50 people): the founder or CEO is often the hiring manager two levels earlier than the table says.
- Regulated industries (health, finance, government): add one line to the hiring manager's lens about compliance and quality evidence.
- Non-tech roles: use the function's ladder; the panel interviewer is a senior peer in the same function.
- Contract or agency roles: the recruiter persona is the agency recruiter, who screens hard on exact keyword and tenure match.

## Step 3. Write each persona card

For each reviewer, write five short lines into `panel.md`. Base them on the JD's own words and quote it where you can.

- **Who:** title and context (for example "VP Engineering at a 400-person health tech company; the role reports here per the JD").
- **First look (10 seconds):** what they scan for first.
- **Must see:** the three to five things that make them say yes, quoted from the JD where possible.
- **Instant no:** what makes them stop reading (for an intern: no projects or coursework that matches; for a VP: no evidence of running managers or a budget).
- **Weight:** the persona's weight in the readiness score (see `rubrics.md`).

End the panel with one line on the mix: who is the hardest audience for this candidate and why. Ask the user to confirm or correct the panel before the review runs. If they do not answer, proceed with it and say so.

## Level calibration

The level-calibration reviewer scores fit at three rungs: one below the target, the target, one above. For a Director role that is Senior Manager, Director and Senior Director. Report best fit and stretch level.

## Examples

**Software engineering intern.** Recruiter: campus recruiter screening 300 applications for 10 slots. Hiring manager: engineering manager of the host team, wants evidence the student can ship small things with guidance. Panel interviewer: mid-level engineer who would mentor, looks at projects, coursework, GitHub and internships. Instant no: no code anywhere on the page.

**Director of Engineering.** Recruiter: senior recruiter or search firm. Hiring manager: Senior Director or VP, wants managers of managers, delivery across several teams, hiring and budget evidence. Panel interviewer: product director peer, checks partnership and roadmap trade-offs. Skip-level: VP or CTO, checks that the person can run the function without supervision.

**VP Engineering at a Series B startup.** Recruiter: executive search partner. Hiring manager: CEO, wants someone who can scale the team two to three times, ship and keep the board informed. Panel interviewer: VP Product. Executive: CFO or lead investor, checks budget discipline and hiring plans.
