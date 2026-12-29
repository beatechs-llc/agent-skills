# Agent skills

Two skills for Claude Code, and a small checker that finds the mistakes that make a skill fail silently.

| Skill | What it does |
|---|---|
| [skill-coach](skills/skill-coach/SKILL.md) | Teaches you to write your own skill. It asks one question at a time, corrects your answers and explains why. It doesn't write the skill for you. |
| [real-estate-intake](skills/real-estate-intake/SKILL.md) | Guides a first conversation with a home buyer. Questions about neighborhoods, schools and a home's owner go to the team. |

## Install

In Claude Code:

```text
/plugin marketplace add beatechs-llc/agent-skills
/plugin install beatechs-agent-skills@beatechs
```

Or copy one folder from `skills/` into your project's `.claude/skills/`.

## Try skill-coach

> I have an idea for a skill but I don't know how to write it. Can you help me?

It works in other languages too. The skill it helps you write is in English.

## Check your own skills

```bash
pip install pyyaml
python scripts/check_skills.py path/to/your/skills
```

It reports a misnamed `SKILL.md`, broken frontmatter, a missing "Use when" or "Do not use" part, characters escaped by a Markdown editor, and empty files. The "Use when" and "Do not use" parts are this repository's convention, not a Claude Code requirement.

## What we learned

A skill has three links, and each can break without an error message:

1. **The description opens the skill.** Write it with the words people really use, and say when it should stay closed.
2. **The instructions make the agent run the script.** Tell it to run the script every time, and give the reason.
3. **The script reports the problem.** If it doesn't list a problem in its output, the agent may never mention it.

Test with one sentence that should open the skill and one that shouldn't. Don't copy the description's wording, or you only test your own words.

## Author

Built by Cihan Topuz at [Beatechs](https://beatechs.com).

## License

[MIT](LICENSE)
