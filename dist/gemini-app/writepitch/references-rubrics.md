# Scores, weights, tags and stop rules

## One anchor scale for every reviewer (0 to 10, half steps)

- 9 to 10: advance with strong conviction
- 7.5 to 8.5: advance
- 6 to 7: borderline, advances only if the pool is thin
- 4 to 5.5: does not advance
- below 4: reject

Use the same anchors every round so versions are comparable. Reviewers score against a strong external candidate pool at this level, not against an absolute ideal.

## Sub-scores per reviewer

- **ATS:** parse fitness, title match, keyword coverage, density and duplication. Also pass or fail on parse (a gate).
- **Recruiter:** six-second signal, level and scope match, progression and stability, claim credibility.
- **Hiring manager:** weighted: scope and level fit 25%, functional fit 25%, credibility of impact claims 20%, domain or industry fit 15%, hiring confidence 15% (10 means negligible risk).
- **Panel interviewer:** depth and credibility, defensibility under probing, collaboration signal.
- **Skip-level or executive:** business outcomes, budget and ROI, judgement, executive presence on paper.
- **Level calibration:** verdict per rung (STRONG, BORDERLINE, WEAK, NOT SUPPORTED) with a 0 to 10 score, best fit and stretch level.
- **Fact auditor:** no 0 to 10 score. Percent of claims supported; counts of PARTLY, UNSUPPORTED and CONFLICT; wording-rule violations.

## Readiness score

The readiness score is the weighted mean of the screening reviewers. Defaults (the user can change them in `config.md`):

| Panel | ATS | Recruiter | Hiring manager | Panel interviewer | Skip-level |
|---|---|---|---|---|---|
| Individual contributor and early career | 20% | 25% | 35% | 20% | none |
| Manager and Director | 15% | 25% | 35% | 10% | 15% |
| VP and above | 10% | 25% | 35% | 10% | 20% |

Two gates sit outside the average. A resume is not ready, whatever its score, if:
1. the ATS reviewer fails it on parse, or
2. the fact auditor finds any UNSUPPORTED or CONFLICT claim.

Level calibration is reported beside the score, not averaged in.

## Finding tags (every finding gets exactly one)

- **SAFE_REWRITE:** same facts, clearer or stronger wording.
- **SAFE_REORDER:** move existing content.
- **SAFE_CONSOLIDATION:** merge or cut repeated content, no fact lost.
- **SAFE_KEYWORD:** add a JD term the facts already support.
- **MISSING_EVIDENCE:** plausible from the background but not proven on the page; name the fact needed and the likely score change if supplied. Ask the user.
- **UNSUPPORTED_CLAIM:** on the page but lacks scope, baseline or mechanism, or goes beyond the facts.
- **NOT_FIXABLE:** a true experience gap. List once; do not spend edits on it.
- **INTERVIEW_ONLY:** needs verbal context; goes to interview prep, not the page.

## Reconciling the panel

1. Cluster duplicate findings across reviewers.
2. Rank by the screening stage they hurt: ATS, then recruiter, then hiring manager, then later rounds.
3. Where reviewers agree, treat it as real. Where they conflict, say why (for example a keyword the ATS wants that reads as stuffing to the hiring manager) and recommend a side.
4. Present one table: finding, tag, stages affected, reviewers who raised it, proposed fix.
5. Fix only what the facts support. Never change a claim to please a reviewer unless the facts back it.

## Iterating

Each round: apply the agreed fixes, bump the version, run a fresh blind panel (reviewers never see earlier scores), then compare with the previous round.

- **Frozen prompts:** within one job, every round uses the same reviewer prompts and personas from `panel.md`, so scores compare. If the prompts or personas change, re-score the previous version with the new prompts first and log both, or the comparison is meaningless.
- **Noise:** the same reviewer on the same resume can move up to about 1 point between runs. Treat differences under 0.3 in the readiness score as a tie. For a final check before applying, the user can ask for three runs per reviewer and use the mean.
- **Regressions:** after every round, list anything that got worse or any claim that lost its supporting bullet.
- **Stop when** any of these is true, then tell the user why you stopped:
  - readiness is at or above the target in `config.md` (default 8.0) and both gates pass;
  - two rounds in a row improved readiness by less than 0.3 (a plateau; the rest is evidence, not wording);
  - every open finding is NOT_FIXABLE, INTERVIEW_ONLY or MISSING_EVIDENCE the user cannot supply;
  - the round limit in `config.md` is reached (default 3); ask before going further.

## Score log

After each round append one row to `resumes/resume_index.md` and the job's `reviews/` folder:

```
{"job":"<company>-<role>","version":"v3","date":"YYYY-MM-DD","ats":7.5,"recruiter":7.0,"hiring_manager":7.0,"panel":7.5,"skip":null,"readiness":7.2,"gates":{"ats_parse":"pass","fact_audit":"0 unsupported, 0 conflict"},"level":{"best_fit":"Director","stretch":"Senior Director"},"open_missing_evidence":["..."]}
```
