# Persistent memory backends

Humanizer works without persistent memory. When memory is enabled, use the smallest backend that fits the user’s environment:

1. **No memory** — use only the current conversation and task files.
2. **Local Markdown (default)** — store confirmed memories under `~/.humanizer/memory/` or a project-local `.humanizer/memory/` folder. This requires no Obsidian, cloud service, database, or network connection.
3. **Obsidian** — point the adapter at an `AI Memory/` folder inside an existing Obsidian vault. Obsidian is an optional editor and navigation layer, not a core dependency.

## Optional local configuration

If `~/.humanizer/config.json` exists, read only its `memory` object to locate the selected backend and allowlisted folder. A configuration file is local user state and must never be committed to the public repository or uploaded to a third party. If it is absent or invalid, do not guess a path; continue without persistent memory or ask the user to configure one.

Example fields: `backend`, `vault_path` or `path`, `relative_path`, `max_items`, `max_tokens`, and `save_mode`.

## Shared policy

- Search only the configured allowlist.
- Retrieve at most five relevant notes per task.
- Keep injected memory under about 1,000 tokens unless the user asks for more.
- Prefer a short `index.md`; summarize long notes before reuse.
- Save only user-confirmed reusable facts.
- Do not store credentials, full transcripts, sensitive identity inferences, or unverified claims.
- Before a write, show a short proposed memory and ask for confirmation.
- On “forget,” mark the note `status: revoked` before considering permanent deletion.
- If the memory backend is unavailable, continue without memory and say so only when it materially affects the result.
