# Harness smoke results — 2026-12-29

These are smoke tests, not a claim that every target platform was live-tested. The repository continues to advertise `live_platform_tests: false` for unsupported/unavailable clients.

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

DeepSeek, Doubao, WorkBuddy, Cursor, and Obsidian adapters have installation material; no fresh live inference test was claimed for each client in this run. Obsidian memory read/proposal/confirmed-save/retrieval was previously verified in `outputs/obsidian-memory-test-evidence/verification.md`.
