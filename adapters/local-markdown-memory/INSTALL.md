# Local Markdown memory adapter

## 中文

Humanizer 不要求安装 Obsidian。默认可以使用本地 Markdown 目录作为长期记忆后端：

```text
~/.humanizer/memory/
├── index.md
├── preferences.md
├── projects/
├── decisions/
└── sessions/
```

如果记忆只属于一个项目，也可以放在：

```text
项目目录/.humanizer/memory/
```

项目目录优先于全局目录。只允许 Agent 访问配置的记忆目录，不要默认开放整个用户主目录。

### 可选配置

可以在 `~/.humanizer/config.json` 指定后端、路径、检索条数和 Token 上限。示例配置见本目录的 `CONFIG.example.json`。该文件只保存在本机，不要提交到 GitHub。

### 启用步骤

1. 复制 `templates/.humanizer/memory/` 到 `~/.humanizer/memory/`，或复制到项目的 `.humanizer/memory/`。
2. 在对应 Harness 的 Skill、Rules 或系统提示词中加入 `MEMORY-PROMPT.md` 的规则。
3. 首次运行选择“确认后保存”，不要自动总结全部历史对话。
4. 用一个低风险任务测试：读取 `preferences.md` 中的一条示例偏好，但不要写入真实个人信息。

### 隐私与 Token

- 本地文件本身不产生模型 Token；只有被检索并送入上下文的内容才会产生 Token。
- 每次最多检索 5 条相关笔记，注入记忆控制在约 1,000 Token。
- 不保存 API Key、密码、完整聊天记录或未确认的敏感信息。
- 没有长期记忆需求时选择“关闭”，Humanizer 仍然可以正常工作。

## English

Humanizer does not require Obsidian. The default persistent-memory backend is a local Markdown folder at `~/.humanizer/memory/` or a project-local `.humanizer/memory/`. Copy the templates, allow access only to that folder, and use confirmation before saving. Retrieve no more than five relevant notes and keep injected memory under about 1,000 tokens. If the backend is unavailable, continue without memory.
