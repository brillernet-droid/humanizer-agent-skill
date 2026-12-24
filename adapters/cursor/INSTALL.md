# Cursor adapter

Use the canonical `packages/humanizer/` folder in a project skill directory supported by your Cursor version:

```text
.agents/skills/humanizer/
```

If the build does not discover Agent Skills, copy the compact rules from `packages/humanizer/AGENTS.md.template` into the project rules file and attach `packages/humanizer/SKILL.md` from Agent chat. The frontmatter is standard; `agents/openai.yaml` is ignored by Cursor.
