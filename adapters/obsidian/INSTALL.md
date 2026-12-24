# Obsidian memory adapter

## 中文

Humanizer 可以把 Obsidian Vault 当作可选的长期记忆后端。推荐使用本地 Markdown 方案，不依赖 Obsidian Sync、Publish、云端 API 或特定模型服务；这在网络受限环境中最稳。

### 1. 创建允许访问的记忆目录

在你的 Vault 根目录下创建：

```text
AI Memory/
├── index.md
├── preferences.md
├── projects/
├── decisions/
└── sessions/
```

只把 `AI Memory/` 授权给 Agent，不要默认开放整个 Vault。模板位于 `adapters/obsidian/templates/AI Memory/`。

### 2. 接入方式

- **本地文件方式（推荐）**：让 Codex、Claude Code、Cursor 或其他本地 Harness 读写 Vault 中的 Markdown 文件。
- **Obsidian Connector / MCP**：在客户端支持时使用，并把工具权限限制在 `AI Memory/`。
- **Local REST API**：仅在确实需要远程调用时使用社区插件；API Key 不得写进 Skill 或 Git 仓库。

DeepSeek、豆包等网页端通常不能直接访问本地 Vault。可以把 `references/obsidian-memory.md` 和本目录下的提示词规则复制到它们的系统提示词中，或通过同一台机器上的受控本地连接器访问；如果客户端没有本地文件权限，就使用手动导入/导出，不要声称已接通。

### 3. 运行策略

- 只检索与当前任务有关的记忆；
- 每次最多加载 5 条、约 1,000 Token；
- 长笔记先摘要，不读取整个 Vault；
- 只保存用户明确要求记住或确认过的内容；
- 保存前向用户展示拟写入的摘要；
- 用户要求忘记时先标记 `status: revoked`，永久删除另行确认。

### 4. 验证

用一个低风险测试：让 Agent 读取 `preferences.md`，只回答其中一条已确认偏好；然后让它提出一条“拟保存记忆”，确认后检查 Obsidian 中是否只新增了对应 Markdown 文件。

## English

Humanizer can use an Obsidian vault as an optional, user-controlled long-term memory backend. The recommended mode is local Markdown, with no dependency on Obsidian Sync, Publish, cloud APIs, or a model-specific service. This is the most reliable approach in network-restricted environments.

Allow access only to an `AI Memory/` folder. Retrieve at most five relevant notes and keep the injected memory under about 1,000 tokens. Save only user-confirmed reusable facts. Never store credentials, full transcripts, or inferred sensitive traits. Forgetting a memory first marks it `status: revoked`; permanently deleting the note requires separate confirmation.
