# Changelog

## 0.4.1 — 2026-12-30

- Added a Chinese-first universal interaction baseline for global custom instructions and `AGENTS.md` project rules.
- Documented the two-layer loading model: compact always-on rules plus the full Humanizer skill on demand.
- Added Codex new-chat guidance and a clear distinction between project-scope discovery, explicit `$humanizer` invocation, and unverified automatic loading.
- Verified a fresh projectless Codex thread loading the global `/Users/lsn/.codex/AGENTS.md` plus the global Humanizer Skill.
- Verified a real task in a new project and new chat without an explicit `$humanizer` call: the global rules produced and verified a Chinese action-plan artifact.
- Synchronized canonical and flat packages with the new reference and rebuilt distributable archives.

## 0.4.0 — 2026-12-29

- Tightened skill discovery metadata for Agent-Skills-compatible harnesses.
- Added an explicit R0–R3 authorization gate for read-only, reversible, external/destructive, and high-impact actions.
- Added V0–V3 evidence levels so completion claims name the actual verification reached.
- Added prompt-injection and truthful-disagreement boundaries; style adaptation no longer implies agreement.
- Added memory precedence and a Know/Act evaluation so retrieved preferences must change behavior, not just be mentioned.
- Added bounded progress/recovery rules and a dependency-free static quality validator.
- Added a harness-neutral regression suite covering execution, research, voice, memory, safety, injection, and failure recovery.
- Rebuilt the distributable packages and kept Codex/Claude Code smoke-test status explicit.
- Added live platform smoke evidence: DeepSeek API, Doubao prompt adapter, and WorkBuddy native import/task pass; Cursor remains explicitly blocked by unauthenticated local state.
- Expanded the Chinese-first and English README documentation with a comparison matrix, explicit positioning, strengths, boundaries, and a token-conscious composition guide.

## 0.3.1 — 2026-12-24

- Added optional `~/.humanizer/config.json` discovery for a local memory backend.
- Added Obsidian and local Markdown configuration examples.
- Verified read, confirmation-before-save, and retrieval-after-confirmation against a local Obsidian Vault.

## 0.3.0 — 2026-12-24

- Added local Markdown memory as the default optional backend; Obsidian remains optional.
- Added `.humanizer/memory/` templates and a shared memory-backend policy.
- Added no-Obsidian onboarding, confirmation-before-save, and bounded retrieval guidance.

## 0.2.0 — 2026-12-24

- Added the optional Obsidian memory adapter.
- Added a local Markdown `AI Memory/` template and memory prompt fragment.
- Added retrieval and save limits: up to five relevant notes, about 1,000 injected tokens, and confirmation before persistence.
- Added `obsidian` to the compatibility manifest.

## 0.1.0 — 2026-12-24

- Added the cross-domain Humanizer core skill.
- Added Chinese-first bilingual documentation.
- Added Codex, Claude Code, Cursor, DeepSeek, Doubao, and WorkBuddy adapters.
- Added canonical and flat package layouts plus distributable skill archives.
- Added positioning and safety boundaries: interaction quality and execution reliability, not impersonation or detector evasion.
