# Obsidian memory backend

Humanizer may use an Obsidian vault as an optional, user-controlled long-term memory backend. Obsidian is storage, not a second system prompt: only retrieved notes that are relevant to the current task should enter the model context.

## Retrieval budget

- Search only the allowlisted `AI Memory/` folder.
- Load at most 5 relevant notes per task.
- Keep the retrieved memory block under 1,000 tokens unless the user explicitly asks for more.
- Prefer the short `index.md` before opening detail notes.
- Summarize long notes once, then reuse the summary; do not inject the entire vault or raw chat history.
- If no note is relevant, continue without memory.

## Save policy

Save only facts the user explicitly asks to remember or confirms as reusable. Do not infer sensitive traits, copy distinctive phrases, or store credentials, private keys, full transcripts, or unverified claims. When a memory changes, mark the old entry `status: revoked` or update it with a source and timestamp rather than silently creating conflicting facts.

## Suggested note properties

```yaml
---
type: humanizer-memory
kind: preference | project | decision | summary
scope: user | project
status: confirmed | proposed | revoked
source: user | assistant-summary | imported
updated: YYYY-MM-DD
review_after: YYYY-MM-DD
---
```

## Transparency

When persistent memory materially changes an answer, mention the memory category used (for example, “按已确认的写作偏好处理”), not the entire private note. If the user asks to forget a memory, stop using it immediately and mark it revoked; ask before permanently deleting the file.
