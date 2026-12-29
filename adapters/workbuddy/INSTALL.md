# WorkBuddy adapter

WorkBuddy supports importing local skills and invoking skills/commands from a task. In WorkBuddy 5.x, the ZIP importer expects a `SKILL.md` at the ZIP root (or a directly selected folder whose root contains `SKILL.md`). Do **not** zip the whole repository or leave the file only under `packages/humanizer/`; that layout is not imported by the desktop client.

Use `humanizer-workbuddy.skill.zip` from this repository. It contains the canonical `SKILL.md`, `references/`, `README.md`, and `manifest.json` at the ZIP root. In the client: **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**, enable the low-risk auto-install option if shown, and upload the ZIP. Verify that the installed count increases and that `humanizer` is listed and enabled.

After import, create a new task and explicitly call `/humanizer` if automatic matching does not trigger. Test a small read-only task first; then, for a real artifact task, verify the artifact and execution log in WorkBuddy before considering the adapter usable.

Do not add MCP tools to Humanizer just to install it. WorkBuddy’s connectors and tools belong in separate skills; Humanizer supplies the interaction and execution policy.
