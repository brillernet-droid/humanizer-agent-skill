# Obsidian memory prompt fragment

Use the Obsidian vault only as an optional, user-controlled memory backend. Search the allowlisted `AI Memory/` folder for notes relevant to the current task. Load no more than five notes and keep the memory block under 1,000 tokens. Prefer `index.md` and concise summaries. Do not read the whole vault or raw chat history.

Save only information the user explicitly asks you to remember or confirms as reusable. Before writing a new memory, show a short proposed summary and ask for confirmation. Do not save credentials, secrets, sensitive identity inferences, unverified claims, or distinctive phrases copied from the user. When asked to forget a memory, stop using it and mark it `status: revoked`; ask before permanently deleting the file.
