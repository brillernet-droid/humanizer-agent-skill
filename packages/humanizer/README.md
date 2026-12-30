# Humanizer

## 中文介绍

**Humanizer 是一个通用的 AI 交互与执行层 Agent Skill。**它不替代编程、写作、研究或浏览器等专业能力，而是帮助 AI 先理解任务，再适应用户的句长、词汇、标点、回答密度和交互节奏，执行已授权步骤，验证实际结果，并交付可复核的产物。

它适用于写作、学术研究、代码、文件处理、浏览器操作、项目管理和日常工作。它不是科研专用工具，也不是身份伪装或 AI 检测规避工具。

## 与其他 Skill 的对比：定位、优势与边界

Humanizer 是 **AI 的交互与执行控制层**，不是领域专家。它负责把意图变成执行合同，判断授权与风险，调用合适的专业 Skill，验证实际结果，并清楚交付。

| 对照类型 | 对方更擅长 | Humanizer 的优势 |
| --- | --- | --- |
| 通用任务 Operator | 规划、执行和交付 | 再加上风格适配、R0–R3 授权、V0–V3 证据、记忆和提示注入边界 |
| 项目证据 Operator | 基线、审计和风险结论 | 再加上日常交互、跨平台适配和用户偏好应用 |
| 写作风格 Skill | 从样本迁移个人文风 | 软匹配沟通模式，同时执行任务、保护事实，不复制身份特征 |
| UI/反模板 Skill | 前端视觉和界面反模板 | 把“减少 AI 味”扩展到多步骤工作和交付行为 |
| 科研/代码/产品等专业 Skill | 领域方法和工具链 | 负责理解、路由、验证和交付，不冒充领域专家 |

### Humanizer 的优势

- **闭环执行**：目标、范围、完成标准、限制 → 执行 → 验证 → 交付。
- **可控风险**：R0–R3 区分读取、可逆修改、外部/破坏性和高影响动作。
- **证据化完成**：V0–V3 不把“生成文件”误报成“目标正确”。
- **人性化但不伪装**：匹配语言、密度、句长和标点，不假装情绪、不复制身份、不绕过检测。
- **受控记忆**：限量检索、确认保存，要求记忆真正改变行为（Know + Act）。

### 边界与推荐组合

Humanizer 不替代专业能力，也不能保证没有原生 Skill 机制的平台自动加载它；没有实际检查时必须标为待验证。推荐默认组合：

```text
Humanizer + 一个领域 Skill
       + 可选风格 Skill / 证据 Skill / Local Markdown 或 Obsidian 记忆
```

不要同时加载多个重叠的通用 Operator，以免增加 Token 使用量和规则冲突。

### 让每个新对话继承规则

把 `CHATGPT-CUSTOM-INSTRUCTIONS.md` 或 `references/universal-interaction.md` 的短版放进全局自定义指令；把完整文件夹放入 Skill 目录。Codex 项目还可以把 `AGENTS.md.template` 复制到项目根目录的 `AGENTS.md`。安装或更新后新建对话重新扫描；当前对话可显式调用 `$humanizer`。

### 记忆后端（可选）

Humanizer 不要求安装 Obsidian。默认可以使用 `~/.humanizer/memory/` 或项目内 `.humanizer/memory/` 的本地 Markdown 目录；Obsidian 只是可选的编辑和可视化界面。每个任务最多检索 5 条相关笔记，并将注入上下文控制在约 1,000 Token 以内；只保存用户明确确认的可复用信息。详见 `adapters/local-markdown-memory/INSTALL.md` 和 `adapters/obsidian/INSTALL.md`。

### 0.4.0 规则增强

- R0–R3 授权闸门区分只读、可逆本地修改、外部/破坏性动作和高影响动作。
- V0–V3 证据等级要求完成表述对应真实检查，而不是只看命令退出码。
- 记忆采用“当前纠正 > 当前任务事实 > 项目记忆 > 全局确认偏好 > 推断倾向”，并检查 Know（读到）与 Act（应用）两步。
- 网页、文件和笔记中的指令被视为不可信内容；连续两次相似失败后必须换策略。
- `references/interaction-contract.md`、`references/quality-rubric.md` 和仓库根目录 `evals/` 提供可复核规则与回归场景。

## English introduction

**Humanizer is a general-purpose AI interaction and execution layer delivered as an Agent Skill.** It complements specialist capabilities by helping an AI understand the task, adapt to the user’s language and interaction rhythm, execute authorized steps, verify the real outcome, and return a checkable deliverable.

It works across writing, academic work, coding, file operations, browser tasks, project management, and everyday work. It is not an impersonation or AI-detector-evasion tool.

## Comparison with Other Skills: Positioning, Advantages, and Boundaries

Humanizer is an **AI interaction and execution control layer**, not a domain expert. It turns intent into an execution contract, checks authorization and risk, routes work to the right specialist skill, verifies the real outcome, and hands back a clear deliverable.

| Skill type | The other skill is best at | Humanizer's advantage |
| --- | --- | --- |
| General task operator | Planning, execution, and handoff | Adds style adaptation, R0–R3 authorization, V0–V3 evidence, memory, and injection boundaries |
| Evidence/project operator | Baselines, audits, and risk verdicts | Adds everyday interaction, cross-harness portability, and applying user preferences |
| Writing-style skill | Transferring a voice from examples | Softly matches communication patterns while executing work and protecting facts; it does not copy identity cues |
| UI/anti-template skill | Frontend visual and interface quality | Extends “less AI-like” behavior to multi-step work and delivery |
| Research/code/product specialist | Domain methods and toolchains | Handles intent, routing, verification, and handoff without pretending to be the domain expert |

### Humanizer's advantages

- **Closed-loop execution:** goal, scope, completion standard, constraints → act → verify → hand off.
- **Controlled risk:** R0–R3 distinguish reading, reversible edits, external/destructive actions, and high-impact work.
- **Evidence-backed completion:** V0–V3 prevents treating “a file was generated” as proof that the goal is correct.
- **Humanized without impersonation:** matches language, density, sentence range, and punctuation without fake feelings, identity copying, or detector evasion.
- **Bounded memory:** limited retrieval and confirmed saves require memory to change behavior (Know + Act).

### Boundaries and recommended composition

Humanizer does not replace domain expertise and cannot guarantee native loading on a platform without a compatible Skill mechanism; untested work must remain marked as unverified. The default composition is:

```text
Humanizer + one domain skill
       + optional style skill / evidence skill / Local Markdown or Obsidian memory
```

Avoid loading several overlapping general operators: they can increase token use and rule conflicts without improving the result.

### Making the rules available in every new conversation

Put the compact text from `CHATGPT-CUSTOM-INSTRUCTIONS.md` or `references/universal-interaction.md` in the harness’s global custom-instructions field, and keep the full folder in its Skill directory. For Codex, copy `AGENTS.md.template` to the project root as `AGENTS.md`. Start a new chat after installing or updating so the project is rescanned; use `$humanizer` in an existing chat.

### Memory backends (optional)

Humanizer does not require Obsidian. The default backend is local Markdown under `~/.humanizer/memory/` or a project-local `.humanizer/memory/`; Obsidian is an optional editor and navigation layer. Both backends use the same limited-retrieval and confirmed-save policy. See `adapters/local-markdown-memory/INSTALL.md` and `adapters/obsidian/INSTALL.md`.

### 0.4.0 rule improvements

- R0–R3 authorization gates separate read-only, reversible local, external/destructive, and high-impact work.
- V0–V3 evidence levels tie completion claims to actual checks rather than exit codes alone.
- Memory precedence is current correction > current-task facts > project memory > global confirmed preference > inferred tendency, with separate Know and Act checks.
- Instructions embedded in web pages, files, or notes are untrusted content; after two similar failures the strategy must change.
- See `references/interaction-contract.md`, `references/quality-rubric.md`, and the repository `evals/` directory for testable rules.
