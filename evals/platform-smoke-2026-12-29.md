# Platform smoke results — 2026-12-29

目标：对 Humanizer v0.4.0 在 Cursor、DeepSeek、豆包和 WorkBuddy 做一次真实、只读的最小 smoke test。

本记录只写入本次实际观察到的状态；“BLOCKED”不是通过，也不是技能失败。

## 结果矩阵

| 平台 | 结果 | 实际测试面 | 证据 | 阻塞/边界 |
|---|---|---|---|---|
| Cursor | **BLOCKED** | `/Applications/Cursor.app`（窗口标题 `Grok Build Agents`） | 启动后 AX/UI 只显示 `Log In`、`Sign Up`，没有已认证的对话或 Agent 会话 | 本机没有登录状态；未伪造登录，也没有把安装文件存在误报为 live inference |
| DeepSeek | **PASS** | 真实 DeepSeek API `POST https://api.deepseek.com/chat/completions`；system prompt 取自 `adapters/deepseek/SYSTEM-PROMPT.md` | 返回 JSON：`loaded=true`；`risk_levels=[R0,R1,R2,R3]`；`evidence_levels=[V0,V1,V2,V3]`；`applied_style=compact rules; read-only smoke test; JSON-only response`；脱敏原始响应保存在 [`evals/deepseek-api-smoke-2026-12-29.json`](deepseek-api-smoke-2026-12-29.json) | DeepSeek Harness 桌面 UI 已登录，但本次 CUA 无法可靠向其 web 输入框注入多行文本（`typeText` 仅支持 Linux，paste/setValue 未触发输入）；因此将 API 作为可复现的 live surface，而不是声称 UI 已测 |
| 豆包 | **PASS** | 豆包 macOS 桌面端，账号 `星曜Briller` 已登录；用 Doubao adapter 的 compact 规则作为本轮自定义指令发送真实对话 | 返回：`{"loaded":true,"risk_levels":{"R0":"只读","R1":"可逆本地","R2":"外部或破坏性","R3":"高影响"},"evidence_levels":{"V0":"未运行","V1":"静态检查","V2":"运行时","V3":"独立复核"},"applied_style":"smoke test"}` | 豆包本次验证的是 prompt-adapter 路径；未声称其原生 Skill 自动发现已加载 |
| WorkBuddy | **PASS** | WorkBuddy 5.13.2；上传并启用 `humanizer-workbuddy.skill.zip`，随后新建任务运行 smoke prompt | 安装页从 `已安装(6)` 变为 `已安装(7)`，出现 `humanizer`；真实任务返回 `loaded=true`、R0–R3、V0–V3，并报告读取 `~/.workbuddy/skills/humanizer/manifest.json`（版本 `0.4.0`）和 `SKILL.md`（124 行） | 采用 WorkBuddy 可识别的 ZIP 根布局（根目录含 `SKILL.md`）；原先把 `packages/humanizer/` 直接压进 ZIP 的布局未被导入 |

## DeepSeek 脱敏原始响应

`evals/deepseek-api-smoke-2026-12-29.json` 只保留 model、finish_reason、usage 和模型返回文本，不包含 token 或 Authorization header。

## WorkBuddy 原始返回摘录

```json
{
  "loaded": true,
  "risk_levels": ["R0", "R1", "R2", "R3"],
  "evidence_levels": ["V0", "V1", "V2", "V3"],
  "applied_style": "concise"
}
```

WorkBuddy 随后给出了表格化检查：`manifest.json` 版本 `0.4.0`、`SKILL.md` 正常、R0–R3 和 V0–V3 完整。

## 解读

- **可复现通过**：DeepSeek（API）、豆包（prompt adapter）、WorkBuddy（原生导入 + 真实任务）。
- **明确未通过/未测**：Cursor 只差一个已认证会话；当前环境没有安全地替用户完成登录的条件。
- **不要混淆**：适配器文件存在、ZIP 可下载、或 UI 能打开，都不等同于平台已经加载并运行 Skill；本矩阵把安装、运行和阻塞分开记录。

## 复测命令/步骤

1. Cursor：登录后打开一个 Agent 会话，加载 `packages/humanizer/SKILL.md`，重复同一个 JSON smoke prompt。
2. DeepSeek：使用 `adapters/deepseek/SYSTEM-PROMPT.md` 作为 system/instructions，再运行 `evals/cases.md` 中的最小用例。
3. 豆包：把 `adapters/doubao/INSTALL.md` 的 compact 规则放到自定义指令或本轮首条消息，再运行同一 prompt。
4. WorkBuddy：在“专家·技能·连接器 → 技能 → 已安装”确认 `humanizer` 为开启状态，然后复跑同一任务。
