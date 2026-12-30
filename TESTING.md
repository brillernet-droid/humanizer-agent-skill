# Testing and compatibility

The core package is instruction-only and can be statically checked without credentials. Platform status must be recorded from a fresh client session:

1. install or load the adapter;
2. ask the client to identify one Humanizer rule;
3. verify the returned text and any produced artifact;
4. record client version, date, and environmental blockers.

Do not report a platform as live-tested solely because an adapter file exists.


## Latest platform evidence

See [`evals/platform-smoke-2026-12-29.md`](evals/platform-smoke-2026-12-29.md) for the v0.4.0 Cursor/DeepSeek/Doubao/WorkBuddy smoke matrix, raw response summaries, and blockers.

See [`evals/codex-new-chat-smoke-2026-12-30.md`](evals/codex-new-chat-smoke-2026-12-30.md) for the fresh Codex Desktop thread check of project-level `AGENTS.md`, `.agents/skills/humanizer/`, and the universal interaction baseline.

See [`evals/codex-global-agents-smoke-2026-12-30.md`](evals/codex-global-agents-smoke-2026-12-30.md) for the fresh projectless Codex thread that loaded the global `/Users/lsn/.codex/AGENTS.md` and the global Humanizer Skill without a project copy.

See [`evals/codex-global-real-task-2026-12-30.md`](evals/codex-global-real-task-2026-12-30.md) for the new-project, new-chat task that produced and verified `output/action-plan.md` without an explicit `$humanizer` call.
