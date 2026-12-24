# Humanizer compatibility

Humanizer is instruction-only: it contains `SKILL.md`, Markdown references, and optional UI metadata. It has no MCP server, shell script, Python dependency, model-specific API call, or required credential. That makes the core workflow portable to any harness that supports the Agent Skills `SKILL.md` format or can load Markdown instructions.

## What is portable

- `SKILL.md`: the main behavior and routing rules;
- `references/`: optional language, academic, voice, and quality guidance;
- `AGENTS.md.template`: a pointer for harnesses that load `AGENTS.md`;
- `CHATGPT-CUSTOM-INSTRUCTIONS.md`: fallback text for a custom-instructions field.

`agents/openai.yaml` is OpenAI UI metadata. Other harnesses may ignore it safely.

## Adaptation rule

1. Put the `humanizer/` folder in the harness’s skill directory if it supports Agent Skills.
2. If it uses a different rules directory, keep `SKILL.md` and copy only the compact always-on rules into that directory.
3. If it has no skill discovery, paste `CHATGPT-CUSTOM-INSTRUCTIONS.md` into its system/custom-instructions field and explicitly reference the full `SKILL.md` when available.
4. Test one multi-step task and one writing task. Confirm that the harness actually loaded the skill before trusting automatic invocation.

Common adapter targets include Codex, Claude Code, Cursor, Gemini CLI, GitHub Copilot/VS Code, and other Agent Skills adopters. Directory names and automatic-invocation behavior vary by product and version; portability of the Markdown does not mean that installation or skill discovery is automatically synchronized.

If “harness” means a test/evaluation harness rather than an agent runtime, use `references/quality-rubric.md` as the evaluation contract and score observable execution, voice fit, evidence, and handoff. Humanizer itself is not executable test code.
