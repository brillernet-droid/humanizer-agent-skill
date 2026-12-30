# Humanizer compatibility

Humanizer is instruction-only: it contains `SKILL.md`, Markdown references, and optional UI metadata. It has no MCP server, shell script, Python dependency, model-specific API call, or required credential. That makes the core workflow portable to any harness that supports the Agent Skills `SKILL.md` format or can load Markdown instructions.

## What is portable

- `SKILL.md`: the main behavior and routing rules;
- `references/`: optional language, academic, voice, and quality guidance;
- `AGENTS.md.template`: a pointer for harnesses that load `AGENTS.md`;
- `CHATGPT-CUSTOM-INSTRUCTIONS.md`: fallback text for a custom-instructions field.
- `references/universal-interaction.md`: the compact Chinese-first baseline for always-on global instructions.

`agents/openai.yaml` is OpenAI UI metadata. Other harnesses may ignore it safely.

## Adaptation rule

1. Put the `humanizer/` folder in the harness’s skill directory if it supports Agent Skills.
2. If it uses a different rules directory, keep `SKILL.md` and copy only the compact always-on rules into that directory.
3. If it has no skill discovery, paste `CHATGPT-CUSTOM-INSTRUCTIONS.md` into its system/custom-instructions field and explicitly reference the full `SKILL.md` when available.
4. Test one multi-step task and one writing task. Confirm that the harness actually loaded the skill before trusting automatic invocation.

## Always-on versus on-demand loading

Use the compact baseline in `references/universal-interaction.md` for the rules that should apply to every new conversation. Keep the full `SKILL.md` in the project or personal skill directory for detailed execution rules. This two-layer setup avoids pasting the entire skill into every chat and reduces repeated context.

For Codex, project scope is `.agents/skills/humanizer/`; personal scope is `~/.agents/skills/humanizer/`. Start a new chat after installation so the harness can rescan the project. If the skill was installed during an existing chat, explicitly invoke `$humanizer` once. Automatic discovery is platform- and version-dependent; the presence of a file alone is not live-load evidence.

Common adapter targets include Codex, Claude Code, Cursor, Gemini CLI, GitHub Copilot/VS Code, and other Agent Skills adopters. Directory names and automatic-invocation behavior vary by product and version; portability of the Markdown does not mean that installation or skill discovery is automatically synchronized.

If “harness” means a test/evaluation harness rather than an agent runtime, use `references/quality-rubric.md` as the evaluation contract and score observable execution, voice fit, evidence, and handoff. Humanizer itself is not executable test code.
