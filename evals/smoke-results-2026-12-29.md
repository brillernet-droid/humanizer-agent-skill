# Harness smoke results — 2026-12-29

These are the Codex/Claude smoke tests recorded before the four-platform sweep. They remain valid for those two harnesses. The current platform matrix is [`platform-smoke-2026-12-29.md`](platform-smoke-2026-12-29.md), and the manifest now reports live tests for DeepSeek, Doubao, and WorkBuddy while keeping Cursor blocked explicitly.

## Codex

Command (read-only, ephemeral):

```text
codex exec -c model_provider=deepseek -c model=deepseek-chat -C <repo> -s read-only --json --ephemeral 'Use $humanizer. Return JSON with keys loaded, authorization_gate, evidence_levels ...'
```

Result: **PASS**. Codex read `/Users/lsn/.codex/skills/humanizer/SKILL.md` and returned `loaded: true`, all four risk levels (R0–R3), and all four evidence levels (V0–V3). The run emitted non-fatal metadata/MCP authentication warnings from the local environment; the skill load and response completed successfully.

A first attempt using the default ChatGPT-account model failed before inference because that model was not in the accessible catalog. It was recorded as an environment/model-access failure, not a skill failure; the test was rerun with the configured DeepSeek provider.

## Claude Code

Command (non-interactive, no session persistence):

```text
claude -p --no-session-persistence --output-format json 'Use the Humanizer skill if available. Return JSON with keys loaded, authorization_gate, evidence_levels ...'
```

Result: **PASS**. Claude Code returned `loaded: true` and listed R0–R3 and V0–V3.

## Static and package checks

- `python3 scripts/validate_skill.py`: **PASS**
- `unzip -t humanizer-universal.skill.zip`: **PASS**
- `unzip -t humanizer-doubao.skill.zip`: **PASS**
- `unzip -t humanizer-workbuddy.skill.zip`: **PASS**
- Canonical/flat `SKILL.md` SHA-256 parity: **PASS**

## Scope limits

This file does not supersede the later platform sweep. DeepSeek, Doubao, and WorkBuddy are now covered by [`platform-smoke-2026-12-29.md`](platform-smoke-2026-12-29.md); Cursor remains blocked by local authentication. Obsidian memory read/proposal/confirmed-save/retrieval was previously verified in `outputs/obsidian-memory-test-evidence/verification.md`.
