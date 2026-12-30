# Codex global AGENTS smoke — 2026-12-30

## Scope

- **Client:** Codex Desktop local host
- **Fresh thread:** `01a2c5a0-9a90-7920-828c-611ef2e24f25`
- **Test directory:** `/Users/lsn/Documents/Codex/2026-12-30/humanizer-global-rule-smoke-20261230`
- **Project-level Humanizer files:** deliberately absent
- **Global rule:** `/Users/lsn/.codex/AGENTS.md`
- **Global Skill:** `/Users/lsn/.agents/skills/humanizer/SKILL.md`
- **Always-on reference:** `/Users/lsn/.agents/skills/humanizer/references/universal-interaction.md`
- **Action scope:** read-only; no files changed and nothing pushed by the test thread

## Prompt

```text
这是全局规则测试。当前项目不预装项目级 Humanizer。请先说明是否读取了
Codex 全局 AGENTS.md，并给出你实际读取的全局规则路径。再检查全局
Humanizer Skill 是否可用，并引用 universal-interaction.md 中的一条规则。
只读执行，不修改文件。最后按结论、证据、验证等级、限制交付。
```

## Observed result

The fresh thread reported:

- it read `/Users/lsn/.codex/AGENTS.md`;
- the project had no `.agents/skills/humanizer/` copy;
- `/Users/lsn/.agents/skills/humanizer/SKILL.md` was available;
- `/Users/lsn/.agents/skills/humanizer/references/universal-interaction.md` was available and read;
- it quoted the baseline rule: “先检查已有文件、上下文和当前状态，再提出方案。”;
- it returned a V2 focused-check handoff and made no changes.

## Verdict

**PASS for global Codex loading (V2).** A fresh projectless Codex thread loaded the global `AGENTS.md` and the global Humanizer Skill without a project-level copy.

This confirms the current Codex installation, not every future Codex version or another harness. If a future thread does not expose the global rule, explicitly invoke `$humanizer` and check the reported path.
