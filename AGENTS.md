# Working in this repository

- Each skill is a folder in `skills/` with a `SKILL.md`. The folder and the `name` field match.
- The description says what the skill does, then "Use when ...", then "Do not use for ...".
- Keep one job per skill. Put details that aren't always needed in `references/`.
- After every "never", say what to do instead.
- Before finishing, run:

```bash
ruff check . && ruff format --check .
python scripts/check_skills.py
python -m unittest discover -s tests
```
