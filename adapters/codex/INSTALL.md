# Codex adapter

## Project scope

Copy the canonical folder into the repository:

```text
.agents/skills/humanizer/SKILL.md
.agents/skills/humanizer/references/...
```

Copy `packages/humanizer/AGENTS.md.template` to the project root as `AGENTS.md` if you want a short pointer applied to every new task in that project. The template prioritizes the project skill and falls back to the personal skill.

## Personal scope

Copy `packages/humanizer/` to `~/.agents/skills/humanizer/`. Keep the included `agents/openai.yaml`; other files are standard Markdown resources. Invoke with `$humanizer` when you want to force loading.

The current OpenAI skill guide lists `.agents/skills/` for project skills and `~/.agents/skills/` for personal skills.

### New-chat check

After installing or changing the skill, open a new Codex chat in the project and ask: `请先说明你是否加载了 Humanizer，并在一个只读任务中给出验证证据。` Confirm that the response identifies the project skill path and follows the inspect → verify → handoff rules. An existing chat may need an explicit `$humanizer` because it may not rescan newly added files.
