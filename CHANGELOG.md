# Changelog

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
