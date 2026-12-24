# Codex adapter

## Project scope

Copy the canonical folder into the repository:

```text
.agents/skills/humanizer/SKILL.md
.agents/skills/humanizer/references/...
```

## Personal scope

Copy `packages/humanizer/` to `~/.agents/skills/humanizer/`. Keep the included `agents/openai.yaml`; other files are standard Markdown resources. Invoke with `$humanizer` when you want to force loading.

The current OpenAI skill guide lists `.agents/skills/` for project skills and `~/.agents/skills/` for personal skills.
