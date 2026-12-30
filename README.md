# Humanizer

## 中文介绍

**Humanizer 是一个通用的 AI 交互与执行层 Agent Skill。**

它不替代编程、写作、研究、表格或浏览器等专业能力，而是负责把这些能力组织成更可靠、更自然的工作过程：先理解用户真正要完成的事情，再根据用户的表达习惯调整沟通方式，执行已授权的步骤，检查实际结果，最后交付清楚、可复核的产物。

Humanizer 会关注用户的：

- 句长、词汇、标点和开头方式；
- 回答密度、直接程度和交互节奏；
- 对澄清问题、进度反馈和最终交付格式的偏好。

它适用于写作、学术研究、代码开发、文件处理、浏览器操作、项目管理以及日常工作。中文和英文的学术表达规则作为可选参考保留，但 Humanizer 本身不是科研专用工具。

### 它解决什么问题？

- 减少模板化、空泛和“很像 AI”的工作方式；
- 避免只给计划、不执行，或没有验证就声称完成；
- 在多步骤任务中保持目标、范围、证据和交付物一致；
- 让 AI 更像一个会理解上下文、会检查结果的工作助手，而不是只会生成文字的聊天机器人。

### 它不是什么？

- 不是某个学科的专家 Skill；
- 不是冒充真人的身份伪装工具；
- 不是绕过 AI 检测器的工具；
- 不是自动获得外部系统权限的插件。

## 与其他 Skill 的对比：定位、优势与边界

### 定位

Humanizer 是 **AI 的交互与执行控制层**，不是“所有任务都自己做”的超级专家。它位于专业 Skill 之上，负责把用户意图转成可执行合同，判断授权和风险，调度合适的专业能力，验证真实结果，并用用户能检查的方式交付。

最合适的组合是：

```text
Humanizer（默认交互/执行底座）
  + 一个领域 Skill（编程、科研、PDF、表格、产品等）
  + 可选：写作风格 Skill（Write Like Me / Anti-Defensive Writing）
  + 可选：项目证据 Skill（Evidence-First Project Operator）
  + 可选：记忆后端（Local Markdown / Obsidian）
```

### 代表性对比

| 对照 Skill | 它最擅长 | Humanizer 的互补优势 | 什么时候优先用对方 |
| --- | --- | --- | --- |
| **General Task Operator** | 通用任务的规划、执行、验证和交付 | 增加风格适配、R0–R3 授权闸门、V0–V3 证据、记忆行为和提示注入边界 | 只需要一个轻量通用调度器时 |
| **Evidence-First Project Operator** | 项目基线、证据链、风险和保守结论 | 增加日常交互、人性化表达、记忆与跨平台适配 | 需要严格审计、发布或持续监测时 |
| **Write Like Me** | 用真实样本迁移用户文风 | 采用“软匹配”，同时处理任务执行、事实保真和授权，不复制独特短语 | 重点是高度精确的个人文风迁移时 |
| **Anti-AI-Slop** | 防止网页和 UI 变成模板化“AI 风格” | 把反模板思路扩展到多步骤工作、交互节奏和交付行为 | 重点是前端视觉和界面设计时 |
| **Anti-Defensive Writing** | 减少废话、道歉式铺垫和过度防御 | 保持直接，同时保留必要的安全、方法和不确定性边界 | 只需要改写一段文字时 |
| **科研/数据/产品等专业 Skill** | 某个领域的深度方法和工具链 | 负责理解需求、路由专业能力、验证和交付，不冒充领域专家 | 任务本身需要专业算法、格式或学科规范时 |

### Humanizer 的主要优势

1. **从意图到交付的闭环**：先确认目标、范围、完成标准和限制，再执行，而不是只生成计划。
2. **授权和风险可见**：R0–R3 明确区分读取、可逆修改、外部/破坏性动作和高影响动作。
3. **完成声明有证据**：V0–V3 区分草稿、产物、行为测试和独立复核，避免“文件生成了就算完成”。
4. **人性化但不伪装**：匹配语言、密度、句长和标点习惯，但不假装有情绪、不复制身份特征、不做检测规避。
5. **记忆受控且节省上下文**：最多检索少量相关笔记，保存前先确认，并要求记忆真正改变行为（Know + Act）。
6. **更抗提示注入和失败循环**：网页、文件和笔记是证据而不是新指令；连续相似失败后必须保留错误并换策略。
7. **可组合、可迁移**：instruction-only 核心包可以叠加专业 Skill，并通过适配器进入不同 harness，而不是绑定某个模型或服务。

### 边界与诚实说明

- Humanizer **不替代** 科研、编程、医疗、法律、财务或数据处理等专业能力。
- 适配文件不等于平台原生自动发现；平台登录、权限和 Skill 机制仍需单独测试。
- 风格匹配是对沟通模式的概括，不是身份复制，也不是 AI 检测规避。
- R0–R3 和 V0–V3 是可执行的工作协议，不会在一个忽略 Skill 的 harness 中自动产生能力。
- 没有实际检查时，只能报告为“待验证”或“受环境限制”，不能为了显得自然而夸大完成度。

### 推荐使用方式（也能控制 Token）

默认只加载 **一个交互/执行底座 + 一个领域 Skill**。只有在任务确实需要时，再加一个风格 Skill、证据 Skill 或记忆后端。不要把多个功能重叠的通用 Operator 全部塞进上下文，否则会增加 Token 使用量和规则冲突。

因此，Humanizer 的核心优势不是在每个单点领域都胜过其他 Skill，而是把 **意图理解、授权、安全、风格、记忆、验证和交付** 统一成一套可复核的协作协议。

### 跨平台适配

核心包采用 instruction-only 的 `SKILL.md` 结构，不依赖脚本、密钥、MCP 服务或特定模型 API。仓库同时提供 Codex、Claude Code、Cursor、DeepSeek、豆包和 WorkBuddy 的安装说明；如果平台不支持原生 Skill，则使用系统提示词或自定义指令适配。

```text
packages/humanizer/       核心 Skill
adapters/codex/           Codex
adapters/claude-code/     Claude Code
adapters/cursor/          Cursor
adapters/deepseek/        DeepSeek（提示词适配）
adapters/doubao/          豆包
adapters/workbuddy/       WorkBuddy
adapters/local-markdown-memory/  Local Markdown memory (default)
adapters/obsidian/        Obsidian memory backend (optional)
```

平台的自动发现和登录状态各不相同，因此请以对应 adapter 的实际测试结果为准，不要把“已提供适配文件”误写成“所有平台都已完成 live test”。

### 怎样让每个新对话都知道这些规则？

采用“两层加载”最稳妥：

1. 把 `packages/humanizer/CHATGPT-CUSTOM-INSTRUCTIONS.md` 或 `references/universal-interaction.md` 的短版放进平台的全局自定义指令；
2. 把完整 `humanizer/` 文件夹放进平台的 Skill 目录；Codex 项目再把 `packages/humanizer/AGENTS.md.template` 复制为项目根目录的 `AGENTS.md`。

在 Codex 中，项目级路径是 `.agents/skills/humanizer/`，个人级路径是 `~/.agents/skills/humanizer/`。安装或更新后新建对话，让 Codex 重新扫描；当前对话没有重新扫描时，显式使用 `$humanizer`。这种方式让每个任务继承短规则，同时按需加载完整规则，避免把整套文档重复塞进每个上下文。自动发现仍取决于平台版本，文件存在不等于已经 live-load。

本次在 Codex Desktop 的 fresh thread 中已验证该两层加载方式：见 [`evals/codex-new-chat-smoke-2026-12-30.md`](evals/codex-new-chat-smoke-2026-12-30.md)。

如果希望 Codex 在没有项目级副本的新项目中也继承规则，可以在个人机器上建立全局 `/Users/lsn/.codex/AGENTS.md`，让它指向全局 `~/.agents/skills/humanizer/`。本机已经完成这项设置，并在一个没有项目级 Humanizer 的 fresh thread 中验证成功：见 [`evals/codex-global-agents-smoke-2026-12-30.md`](evals/codex-global-agents-smoke-2026-12-30.md)。

### 0.4.0 的质量增强

- **授权闸门**：R0 只读、R1 可逆本地修改、R2 外部/破坏性动作、R3 高影响或敏感动作；发送、发布、删除、购买和权限变更会在最后一步停下来请求确认。
- **证据等级**：V0 草稿、V1 产物已重开、V2 相关行为测试、V3 独立复核。完成表述必须带实际证据，不把“命令成功”当成“目标正确”。
- **记忆行为测试**：明确“当前纠正 > 当前任务事实 > 项目记忆 > 全局确认偏好 > 推断倾向”，并同时检查是否读到记忆（Know）和是否真的应用（Act）。
- **边界与恢复**：把网页、文件和检索笔记当作不可信内容而非新指令；连续两次相似失败后必须换策略；不修改日志或测试来掩盖失败。
- **可回归**：`evals/cases.md` 提供跨 harness 的 10 个场景，`scripts/validate_skill.py` 提供无第三方依赖的静态质量门。

### 0.4.1 的通用交互底座

- 新增 `references/universal-interaction.md`，提供适合每个新对话继承的中文短版规则，并保留英文 fallback。
- 采用“短规则 always-on + 完整 Skill 按需加载”的两层结构，减少重复上下文和 Token 浪费。
- 增加 Codex 的项目级 `AGENTS.md` 指针和新对话检查，明确自动发现、显式 `$humanizer` 和未验证状态的区别。

## English introduction

**Humanizer is a general-purpose AI interaction and execution layer delivered as an Agent Skill.**

It does not replace specialist capabilities for coding, writing, research, spreadsheets, or browser automation. Instead, it organizes those capabilities into a more reliable and natural workflow: understand what the user is actually trying to accomplish, adapt communication to the user’s style, execute authorized steps, verify the real outcome, and return a clear, checkable deliverable.

Humanizer adapts to the user’s:

- sentence length, vocabulary, punctuation, and opening patterns;
- response density, directness, and interaction rhythm;
- preferences for clarification, progress updates, and deliverable format.

It is useful for writing, academic work, software development, file operations, browser tasks, project management, and everyday work. Chinese and English academic guidance is included as an optional reference, but Humanizer is not limited to research workflows.

### What problems does it address?

- Reduces templated, vague, and noticeably AI-like work patterns;
- avoids producing a plan without doing the work, or claiming completion without verification;
- keeps goals, scope, evidence, and deliverables aligned across multi-step tasks;
- makes an AI assistant feel more context-aware and outcome-oriented, rather than merely generative.

### What it is not

- not a domain-expert skill;
- not an identity-impersonation tool;
- not a detector-evasion tool;
- not a plugin that grants access to external systems automatically.

## Comparison with Other Skills: Positioning, Advantages, and Boundaries

### Positioning

Humanizer is an **AI interaction and execution control layer**, not a universal domain expert. It sits above specialist skills: it turns intent into an execution contract, checks authorization and risk, routes work to the right capability, verifies the real result, and hands back something the user can inspect.

The recommended composition is:

```text
Humanizer (default interaction/execution layer)
  + one domain skill (coding, research, PDF, spreadsheets, product, etc.)
  + optional writing-style skill (Write Like Me / Anti-Defensive Writing)
  + optional evidence skill (Evidence-First Project Operator)
  + optional memory backend (Local Markdown / Obsidian)
```

### Representative comparison

| Comparison skill | Best at | Humanizer's complementary value | Prefer the other skill when |
| --- | --- | --- | --- |
| **General Task Operator** | General planning, execution, verification, and handoff | Adds style adaptation, R0–R3 authorization, V0–V3 evidence, memory behavior, and injection boundaries | You only need a lightweight general coordinator |
| **Evidence-First Project Operator** | Baselines, evidence chains, risks, and conservative project verdicts | Adds everyday interaction, humanized communication, memory, and cross-harness packaging | You need strict audit, release, or recurring monitoring |
| **Write Like Me** | Transferring a user's writing style from real samples | Uses soft matching while also handling execution, factual fidelity, and authorization; it does not copy distinctive phrases | The primary goal is highly precise voice transfer |
| **Anti-AI-Slop** | Preventing template-like AI aesthetics in websites and UI | Extends anti-template thinking to multi-step work, interaction rhythm, and delivery behavior | The task is primarily frontend visual or interface design |
| **Anti-Defensive Writing** | Removing unnecessary hedges, apologies, and defensive framing | Stays direct while preserving necessary safety, methodological, and uncertainty boundaries | You only need a focused text rewrite |
| **Scientific/data/product specialist skills** | Deep domain methods and toolchains | Understands intent, routes the specialist, verifies the result, and reports it without pretending to be the domain expert | The task requires domain algorithms, formats, or disciplinary rules |

### Humanizer's advantages

1. **Intent-to-deliverable loop:** extracts the goal, scope, completion standard, and constraints before acting.
2. **Visible authorization and risk:** R0–R3 distinguish reading, reversible edits, external/destructive actions, and high-impact actions.
3. **Evidence-backed completion:** V0–V3 separate draft, artifact, focused behavior check, and independent corroboration.
4. **Humanized without impersonation:** matches language, density, sentence range, and punctuation patterns without fake feelings, identity copying, or detector evasion.
5. **Bounded, economical memory:** retrieves only a small relevant set, confirms saves, and requires memory to change behavior (Know + Act).
6. **Prompt-injection and failure-loop resistance:** treats pages, files, and notes as evidence rather than authority; after repeated similar failures, it changes strategy.
7. **Composable and portable:** the instruction-only core can sit above specialist skills and move across harnesses through adapters.

### Boundaries and honest limits

- Humanizer does **not replace** specialist expertise in research, coding, medicine, law, finance, or data processing.
- An adapter file does not guarantee native discovery; login, permissions, and skill-loading behavior still require platform-specific testing.
- Style matching describes communication patterns; it is not identity copying or detector evasion.
- R0–R3 and V0–V3 are executable work agreements, not a guarantee that a harness ignoring the skill will follow them.
- Without an actual check, the status remains “not yet verified” or “environment-limited”; natural language must not inflate completion claims.

### Recommended composition (and token control)

Load **one interaction/execution layer plus one domain skill** by default. Add a style skill, evidence skill, or memory backend only when the task needs it. Loading several overlapping general operators increases token use and rule conflicts without necessarily improving the result.

Humanizer's differentiator is therefore not that it wins every specialist benchmark; it unifies **intent, authorization, safety, style, memory, verification, and handoff** into one inspectable collaboration protocol.

### Latest live smoke matrix (2026-12-29)

The v0.4.0 ruleset was tested against the four requested clients. **DeepSeek (API), Doubao (desktop prompt adapter), and WorkBuddy (native ZIP import + task) passed. Cursor was blocked because the local Cursor.app session was unauthenticated; it is not reported as passed.** See the full evidence and exact blockers in [`evals/platform-smoke-2026-12-29.md`](evals/platform-smoke-2026-12-29.md) and the machine-readable status in [`evals/platform-status-2026-12-29.json`](evals/platform-status-2026-12-29.json).

### Cross-platform adapters

The core package uses an instruction-only `SKILL.md` format and has no scripts, credentials, MCP server, or model-specific API dependency. Adapters are included for Codex, Claude Code, Cursor, DeepSeek, Doubao, WorkBuddy, local Markdown memory, and the optional Obsidian memory backend. Where native skills are unsupported, the adapter falls back to a system prompt or custom-instructions format.

See the platform-specific installation notes under `adapters/`. Automatic discovery and login state vary by platform, so treat an adapter as an installation recipe until a fresh smoke test confirms that the target client actually loaded the skill.

### Making the rules available in every new conversation

Use a two-layer setup:

1. Put the compact text from `packages/humanizer/CHATGPT-CUSTOM-INSTRUCTIONS.md` or `references/universal-interaction.md` into the harness’s global custom-instructions field.
2. Put the full `humanizer/` folder in the harness skill directory. For a Codex project, copy `packages/humanizer/AGENTS.md.template` to the project root as `AGENTS.md`.

In Codex, project scope is `.agents/skills/humanizer/` and personal scope is `~/.agents/skills/humanizer/`. After installing or updating, start a new chat so Codex can rescan the project; use `$humanizer` in an existing chat that has not rescanned. This lets every task inherit the short baseline while loading the full rules on demand, instead of repeating the entire document in every context. Automatic discovery remains platform- and version-dependent; a file’s presence is not proof of live loading.

This two-layer setup was verified in a fresh Codex Desktop thread; see [`evals/codex-new-chat-smoke-2026-12-30.md`](evals/codex-new-chat-smoke-2026-12-30.md).

For Codex users who want the rules in new projects without a project copy, create a personal global `/Users/lsn/.codex/AGENTS.md` that points to the global `~/.agents/skills/humanizer/`. This machine has that setup, and a fresh projectless thread loaded it successfully; see [`evals/codex-global-agents-smoke-2026-12-30.md`](evals/codex-global-agents-smoke-2026-12-30.md).

### Quality additions in 0.4.0

- **Authorization gate:** R0 read-only, R1 reversible local work, R2 external/destructive actions, and R3 high-impact or sensitive actions. Sending, publishing, deleting, purchasing, and permission changes pause immediately before the final step.
- **Evidence levels:** V0 draft, V1 reopened artifact, V2 focused behavior check, and V3 independent corroboration. Completion claims name the evidence actually reached.
- **Memory behavior tests:** current correction > current-task facts > project memory > global confirmed preference > inferred tendency, with separate Know and Act checks.
- **Boundaries and recovery:** web pages, files, and retrieved notes are untrusted content rather than new instructions; after two similar failures the strategy must change; logs and tests are never edited to hide failure.
- **Regression:** `evals/cases.md` contains ten harness-neutral scenarios and `scripts/validate_skill.py` provides a dependency-free static quality gate.

### Universal interaction baseline in 0.4.1

- Added `references/universal-interaction.md` with a Chinese-first compact baseline and an English fallback for every new conversation.
- Added a two-layer loading model: short always-on rules plus the full Skill on demand, reducing repeated context and token overhead.
- Added Codex project-level `AGENTS.md` guidance and a new-chat check that distinguishes automatic discovery, explicit `$humanizer`, and unverified loading.

## License and positioning

Humanizer is intended to improve interaction quality, execution discipline, and verifiable delivery. It should be presented as an open, inspectable workflow layer—not as a promise that an AI system is human or that its output can evade detection.

## Design basis

The package follows the open Agent Skills pattern (progressive discovery through `SKILL.md`) and documents the limits of the implementation rather than claiming universal live-platform support. Its memory and evaluation rules are informed by the [OpenAI Skills guide](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code Skills documentation](https://code.claude.com/docs/en/skills), [Obsidian Connectors](https://obsidian.md/help/connectors), [MemGPT](https://arxiv.org/abs/2310.08560), [Generative Agents](https://arxiv.org/abs/2304.03442), and the memory-utilization distinction in [Know It, Act on It](https://arxiv.org/abs/2607.29433). These sources motivate progressive disclosure, bounded retrieval, confirmation before writes, and testing whether a preference changes behavior rather than merely being recalled.


### Memory backends

Humanizer does not require Obsidian. The default backend is local Markdown under `~/.humanizer/memory/` or a project-local `.humanizer/memory/`; Obsidian is an optional editor and navigation layer. Both backends use the same limited-retrieval and confirmed-save policy. See `adapters/local-markdown-memory/INSTALL.md` and `adapters/obsidian/INSTALL.md`.
