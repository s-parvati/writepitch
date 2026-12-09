# WritePitch settings

Edit the values after the colons. Claude reads this file before reviews and closing roles.

- target_readiness: 8.0        # stop iterating once the weighted readiness score reaches this and both gates pass
- max_rounds_before_asking: 3  # review rounds before Claude asks whether to keep going
- runs_per_reviewer_final: 3   # runs per screening reviewer for the final pre-apply check (1 = faster, 3 = steadier)
- delete_closed_jds: true      # delete a saved JD after its ledger row is written
- render_default: none         # none | docx | pdf | both
- scout_mode: web              # web | browser (Claude in Chrome)
- scout_frequency: on-demand   # on-demand | daily

## Reviewer weights (leave blank to use the defaults for the role's level)

| Reviewer | Weight |
|---|---|
| ATS | |
| Recruiter | |
| Hiring manager | |
| Panel interviewer | |
| Skip-level or executive | |
