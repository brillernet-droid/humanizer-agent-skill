# Local Markdown memory prompt fragment

Persistent memory is optional. If enabled, use only the configured local Markdown memory folder (`~/.humanizer/memory/` or the project-local `.humanizer/memory/`). Search the short `index.md` first, load no more than five relevant notes, and keep the injected memory under about 1,000 tokens. Never read the entire home directory, project history, or raw chat archive by default.

Save only facts the user explicitly asks to remember or confirms as reusable. Before writing, show a short proposed summary and ask for confirmation. Do not store credentials, secrets, sensitive identity inferences, unverified claims, or distinctive phrases copied from the user. When the user asks to forget a memory, stop using it and mark it `status: revoked`; ask before permanently deleting the note.
