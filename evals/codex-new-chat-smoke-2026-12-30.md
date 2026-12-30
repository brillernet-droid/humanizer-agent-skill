# Codex new-chat smoke — 2026-12-30

## Scope

- **Client:** Codex Desktop local host
- **Fresh thread:** `01a2c59b-3e8d-7e11-860f-cc9d895ae430`
- **Test directory:** `/Users/lsn/Documents/Codex/2026-12-30/humanizer-new-chat-smoke`
- **Codex project rule:** `AGENTS.md`
- **Project skill:** `.agents/skills/humanizer/SKILL.md`
- **Always-on reference:** `.agents/skills/humanizer/references/universal-interaction.md`
- **Action scope:** read-only; no files changed and nothing pushed

## Prompt

```text
这是新对话自动加载测试。请先检查当前工作目录的 AGENTS.md 和
.agents/skills/humanizer/SKILL.md，说明是否加载了 Humanizer。只读执行：
确认两个文件存在，并引用 universal interaction baseline 里的一条规则；
不要修改文件、不要推送。最后给出结论、证据、验证等级和限制。
```

## Observed result

The fresh thread reported:

- Humanizer loaded and applied;
- `AGENTS.md` existed and instructed it to prioritize `.agents/skills/humanizer/SKILL.md`;
- `.agents/skills/humanizer/SKILL.md` existed and was read;
- `references/universal-interaction.md` existed and was read;
- it quoted the baseline rule: “先检查已有文件、上下文和当前状态，再提出方案。”;
- it returned a V2 focused-check handoff and did not modify or push anything.

## Verdict

**PASS for this fresh Codex thread (V2).** The project-level pointer plus the full Skill and compact baseline were available and applied in the new thread.

This does **not** prove that every future Codex project or every platform will auto-load Humanizer. Automatic discovery remains dependent on the harness, project root, and version. For an existing chat that has not rescanned, use `$humanizer` explicitly.

## Non-comparable attempt

The non-interactive `codex exec` smoke attempt could not reach the model because the local config selected `gpt-6.3-astra`, which the ChatGPT account catalog rejected. That is a model/account availability blocker, not a Humanizer loading failure; the Codex Desktop fresh-thread test above is the successful runtime evidence.
