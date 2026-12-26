<p align="center"><img src="hero.svg" width="100%" alt="AI坤助手：手机端 AI 站点个人管家"></p>

# AI坤助手

用手机或电脑查询自己的 AI 站点账户、模型和用量。

[下载 Skill](https://github.com/hayou2002/AI-Kun-Assistant/releases/download/v0.2.0/ai-kun-assistant-0.2.0.zip) · [查看版本](https://github.com/hayou2002/AI-Kun-Assistant/releases/tag/v0.2.0)

## 手机使用

手机不需要安装 Python。

### 你需要准备

- 一个支持“HTTP 工具”或“自定义 API”的手机 AI 客户端
- 已启用 AI坤助手接口的站点
- 一枚只有 `assistant:read` 权限的个人访问令牌

### 配置 HTTP 工具

在手机 AI 客户端新建工具，填入：

```text
名称：ai_kun_summary
方法：GET
地址：https://你的站点/api/user/assistant/summary
请求头：Accept: application/json
鉴权：Bearer Token
请求体：留空
重定向：关闭
```

把个人访问令牌放进客户端的密钥栏。不要把令牌发到聊天里，也不要放进 URL。

配置好以后，直接问：

```text
我还剩多少额度？
```

也可以问：

```text
站里哪些模型用得多？
帮我比较模型价格。
```

手机端只做查询。充值、兑换和完整密钥管理请在网站里操作。

## 电脑使用

电脑可以导入本 Skill，也可以运行 Python 脚本。Python 只用于电脑兼容模式，手机不需要它。

```powershell
$env:AI_KUN_ORIGIN = "https://你的站点"
$env:AI_KUN_TOKEN = "你的个人访问令牌"
python ai_kun.py account
```

常用命令：

```powershell
python ai_kun.py menu
python ai_kun.py account
python ai_kun.py keys
python ai_kun.py models --view prices
python ai_kun.py models --view rankings
python ai_kun.py models --view recommend --query "写代码，优先稳定"
python ai_kun.py wallet
```

## 能做什么

- 查看账户余额和用量汇总
- 查看脱敏后的个人 Key 状态
- 查看模型价格参数和本站榜单
- 根据场景给出模型选择参考
- 引导到网站钱包页
- 生成固定 Agent 的配置预览

## 安全限制

Skill 只访问两个固定接口：

- `GET /api/user/assistant/summary`
- `POST /api/user/assistant/mcp`

它不接受任意网址、Shell 命令、文件路径或管理员接口。不读取原始日志、IP、Webhook 密钥、支付单号或完整 API Key。

## 常见错误

| 错误 | 处理 |
|---|---|
| `401` / `403` | 检查令牌是否有效，以及是否只有 `assistant:read` 权限 |
| `404` | 站点没有启用 AI坤助手服务端接口 |
| 手机没有 HTTP 工具 | 换用支持自定义 HTTP 工具的客户端 |
| `site request failed` | 检查 HTTPS 地址和手机网络 |

更多接口说明见 [`references/mobile.md`](references/mobile.md)、[`references/desktop.md`](references/desktop.md) 和 [`references/api.md`](references/api.md)。
