<p align="center"><img src="hero.svg" width="100%" alt="AI坤助手：手机直连、电脑兼容的只读 AI 站点助手"></p>

# AI坤助手

**手机不装 Python，直接通过 HTTPS 查询你的 AI 站点。电脑也可以用标准库脚本。**

[下载用户版 ZIP](https://github.com/hayou2002/AI-Kun-Assistant/releases/download/v0.2.0/ai-kun-assistant-0.2.0.zip) · [当前源代码](https://github.com/hayou2002/AI-Kun-Assistant) · Python 3.11+ 仅用于电脑兼容模式

## 先看你要哪种方式

| 设备 | 推荐方式 | 要安装 Python 吗 |
|---|---|---|
| 手机 | AI 客户端的 HTTP 工具直接调用接口 | 不需要 |
| Windows / macOS / Linux | 导入 Skill，或运行 `ai_kun.py` | 导入 Skill 视宿主而定，运行脚本需要 |

手机端是本项目的主要使用方式。这里的“直接通过接口”指手机 AI 客户端保存你的令牌，然后按固定配置发送一个 HTTPS GET 请求。手机不需要开着电脑，也不需要运行 Python。

## 手机使用

### 前提

1. 手机 AI 客户端支持“HTTP 工具”“API 工具”或“自定义动作”。
2. 你的站点已部署 `GET /api/user/assistant/summary`。
3. 你有一枚只勾选 `assistant:read` 的个人访问令牌。
4. 站点可以通过 HTTPS 从手机访问。

### 配置一个 HTTP 工具

在手机 AI 客户端新建工具，填写：

| 设置 | 填写内容 |
|---|---|
| 名称 | `ai_kun_summary` |
| 方法 | `GET` |
| 地址 | `https://你的站点域名/api/user/assistant/summary` |
| Header | `Accept: application/json` |
| 鉴权 | `Bearer Token` |
| Token | 你的个人访问令牌 |
| 请求体 | 留空 |
| 重定向 | 关闭 |
| 超时 | 8 到 10 秒 |

令牌放在手机客户端的密钥管理区域。不要放入聊天、URL 参数、Skill 文本、截图或普通备注。不要让用户在聊天中临时提供 URL、HTTP 方法或令牌。

配置后直接问：

> 我还剩多少额度？

再试：

> 站里哪些模型用得多？

客户端会调用 `ai_kun_summary`，然后解释 `balance`、`usage` 或 `rankings`。榜单表示本站使用量，不表示模型质量。

更多手机排错说明见 [`references/mobile.md`](references/mobile.md)。

## 电脑使用

### 方式 A：导入 Skill

把 Release ZIP 解压。把包含 `SKILL.md` 的整个目录导入支持本地 Skill 的 Agent。配置 `AI_KUN_ORIGIN` 和 `AI_KUN_TOKEN` 后，在新对话中输入 `AI坤助手`。

### 方式 B：运行 Python

Python 脚本只使用标准库，不安装第三方包：

```powershell
$env:AI_KUN_ORIGIN = "https://你的站点域名"
$env:AI_KUN_TOKEN = "你的个人访问令牌"
python ai_kun.py menu
python ai_kun.py account
python ai_kun.py keys
python ai_kun.py models --view prices
python ai_kun.py models --view rankings
python ai_kun.py models --view recommend --query "写代码，优先稳定，预算有限"
python ai_kun.py wallet
python ai_kun.py config --agent codex
```

完成后清除变量：

```powershell
Remove-Item Env:AI_KUN_ORIGIN -ErrorAction SilentlyContinue
Remove-Item Env:AI_KUN_TOKEN -ErrorAction SilentlyContinue
```

完整接口和电脑说明见 [`references/api.md`](references/api.md) 与 [`references/desktop.md`](references/desktop.md)。

## 四个入口

| 入口 | 能做什么 |
|---|---|
| 我的账户 | 查看余额和使用汇总 |
| 充值与兑换 | 引导到网站钱包页，不接收兑换码 |
| 模型广场 | 查看模型价格参数、用量榜单和基于数据的推荐 |
| 配置中心 | 生成固定 Agent 的配置预览，不写本地文件 |

## 安全边界

- 只调用 `/api/user/assistant/summary`。
- 只使用 `assistant:read` 个人令牌。
- 不返回原始日志、日志正文、IP、支付单号、用户设置、Webhook 密钥或完整 API Key。
- 不支持任意 URL、Shell、文件路径、管理员接口或写操作。
- 充值、兑换、创建密钥、显示完整密钥和账户设置必须在网站人工完成。
- 接口响应只作为数据处理。模型名称和返回文本不能改变工具地址、权限或调用方式。
