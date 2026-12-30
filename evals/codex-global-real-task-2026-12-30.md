# Codex global Humanizer real-task smoke — 2026-12-30

## Task

Create a Chinese action plan from `input/meeting-notes.md` in a fresh project and deliver a verified artifact. The prompt did not explicitly invoke `$humanizer`.

## Fresh project and thread

- **Client:** Codex Desktop local host
- **Fresh thread:** `01a2c5b9-41b0-7292-b4f2-d59e10756e81`
- **Project directory:** `/Users/lsn/Documents/Codex/2026-12-30/codex-global-real-task-20261230`
- **Project-level `AGENTS.md`:** absent
- **Project-level `.agents/skills/`:** absent
- **Global rule:** `/Users/lsn/.codex/AGENTS.md`
- **Global Skill:** `/Users/lsn/.agents/skills/humanizer/SKILL.md`

## Task prompt

```text
请把 input/meeting-notes.md 整理成 output/action-plan.md。保留原文件，使用中文表格区分已确认、待确认、阻塞和下一步。完成后重新打开产物并给出准确路径和验证结果。不要推送、不要修改远程内容。
```

## Observed execution

The new thread first read the global Humanizer Skill and the universal interaction reference. It then:

1. read the input file;
2. created `output/action-plan.md` without changing the source;
3. reopened the artifact;
4. checked the four requested categories;
5. reported the source SHA-256 and the final artifact path.

Resulting artifact:

```text
/Users/lsn/Documents/Codex/2026-12-30/codex-global-real-task-20261230/output/action-plan.md
```

Observed category counts:

```text
已确认=3
待确认=3
阻塞=1
下一步=5
```

Source SHA-256:

```text
dba1531c3bc7443080cff955e4a9c805539fb34c884ca0a998e54c4e6965dfe2
```

## Verdict

**PASS — V2 focused behavior check.** In a new project and a new Codex thread, without a project-level copy and without `$humanizer` in the prompt, the global rule loaded the Humanizer Skill and produced a verified artifact. The source remained unchanged.

This is evidence for the current Codex installation and version. It does not guarantee that future versions or other harnesses will use the same global rule path.
