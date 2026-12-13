# Contributing

Thanks for helping. Intent Drift is small on purpose.

## Ideas and feedback

Open an issue from a template: feature request, skill change, or feedback. Feature requests and skill changes get the `basket` label. An idea in the basket is not a commitment. Items are reviewed at the end of each roadmap phase. See [ROADMAP.md](ROADMAP.md).

Please do not paste private conversation content into issues.

## What gets merged

Anything under `skills/` is what every user loads, so changes there need evidence:

1. Run the scenarios in [tests/scenarios.md](tests/scenarios.md) on at least two platforms, before and after your change, and paste a short results table in the pull request. The format is in [tests/README.md](tests/README.md).
2. Add a scenario for any new behavior.
3. `agentskills validate skills/<name>` passes for every skill, and `python scripts/check_help_sync.py` passes. CI runs both.
4. Stay inside the length budget: `skills/intent-drift/SKILL.md` stays under 250 lines. Adding something means shortening or removing something else.
5. Keep the principles: the user owns the objective and every direction change, nothing is labelled drift without asking the user, and there is no scoring or restriction.

If you add a command, add it to `skills/intent-drift-help/SKILL.md` too. CI checks this.

Typos, docs, and install-step fixes do not need test results.

## New skills

New companion skills start as an issue, not a pull request.

## Development

```bash
pip install skills-ref==0.1.1
for d in skills/*/; do agentskills validate "$d"; done
python scripts/check_help_sync.py
```

Keep each pull request to one change.
