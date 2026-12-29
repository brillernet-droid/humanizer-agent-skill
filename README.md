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

### 0.4.0 的质量增强

- **授权闸门**：R0 只读、R1 可逆本地修改、R2 外部/破坏性动作、R3 高影响或敏感动作；发送、发布、删除、购买和权限变更会在最后一步停下来请求确认。
- **证据等级**：V0 草稿、V1 产物已重开、V2 相关行为测试、V3 独立复核。完成表述必须带实际证据，不把“命令成功”当成“目标正确”。
- **记忆行为测试**：明确“当前纠正 > 当前任务事实 > 项目记忆 > 全局确认偏好 > 推断倾向”，并同时检查是否读到记忆（Know）和是否真的应用（Act）。
- **边界与恢复**：把网页、文件和检索笔记当作不可信内容而非新指令；连续两次相似失败后必须换策略；不修改日志或测试来掩盖失败。
- **可回归**：`evals/cases.md` 提供跨 harness 的 10 个场景，`scripts/validate_skill.py` 提供无第三方依赖的静态质量门。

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

### Latest live smoke matrix (2026-12-29)

The v0.4.0 ruleset was tested against the four requested clients. **DeepSeek (API), Doubao (desktop prompt adapter), and WorkBuddy (native ZIP import + task) passed. Cursor was blocked because the local Cursor.app session was unauthenticated; it is not reported as passed.** See the full evidence and exact blockers in [`evals/platform-smoke-2026-12-29.md`](evals/platform-smoke-2026-12-29.md) and the machine-readable status in [`evals/platform-status-2026-12-29.json`](evals/platform-status-2026-12-29.json).

### Cross-platform adapters

The core package uses an instruction-only `SKILL.md` format and has no scripts, credentials, MCP server, or model-specific API dependency. Adapters are included for Codex, Claude Code, Cursor, DeepSeek, Doubao, WorkBuddy, local Markdown memory, and the optional Obsidian memory backend. Where native skills are unsupported, the adapter falls back to a system prompt or custom-instructions format.

See the platform-specific installation notes under `adapters/`. Automatic discovery and login state vary by platform, so treat an adapter as an installation recipe until a fresh smoke test confirms that the target client actually loaded the skill.

### Quality additions in 0.4.0

- **Authorization gate:** R0 read-only, R1 reversible local work, R2 external/destructive actions, and R3 high-impact or sensitive actions. Sending, publishing, deleting, purchasing, and permission changes pause immediately before the final step.
- **Evidence levels:** V0 draft, V1 reopened artifact, V2 focused behavior check, and V3 independent corroboration. Completion claims name the evidence actually reached.
- **Memory behavior tests:** current correction > current-task facts > project memory > global confirmed preference > inferred tendency, with separate Know and Act checks.
- **Boundaries and recovery:** web pages, files, and retrieved notes are untrusted content rather than new instructions; after two similar failures the strategy must change; logs and tests are never edited to hide failure.
- **Regression:** `evals/cases.md` contains ten harness-neutral scenarios and `scripts/validate_skill.py` provides a dependency-free static quality gate.

## License and positioning

Humanizer is intended to improve interaction quality, execution discipline, and verifiable delivery. It should be presented as an open, inspectable workflow layer—not as a promise that an AI system is human or that its output can evade detection.

## Design basis

The package follows the open Agent Skills pattern (progressive discovery through `SKILL.md`) and documents the limits of the implementation rather than claiming universal live-platform support. Its memory and evaluation rules are informed by the [OpenAI Skills guide](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code Skills documentation](https://code.claude.com/docs/en/skills), [Obsidian Connectors](https://obsidian.md/help/connectors), [MemGPT](https://arxiv.org/abs/2310.08560), [Generative Agents](https://arxiv.org/abs/2304.03442), and the memory-utilization distinction in [Know It, Act on It](https://arxiv.org/abs/2607.29433). These sources motivate progressive disclosure, bounded retrieval, confirmation before writes, and testing whether a preference changes behavior rather than merely being recalled.


### Memory backends

Humanizer does not require Obsidian. The default backend is local Markdown under `~/.humanizer/memory/` or a project-local `.humanizer/memory/`; Obsidian is an optional editor and navigation layer. Both backends use the same limited-retrieval and confirmed-save policy. See `adapters/local-markdown-memory/INSTALL.md` and `adapters/obsidian/INSTALL.md`.
