<p align="center"><img src="hero.svg" width="100%" alt="AI坤助手"></p>

# AI坤助手

让 AI 帮你查询 AI 站点账户和模型信息。

## 1. 把这句话发给 AI

```text
请安装并启用这个 Skill：
https://github.com/hayou2002/AI-Kun-Assistant/releases/download/v0.2.0/ai-kun-assistant-0.2.0.zip
```

如果你的 AI 客户端不支持链接安装，请下载 ZIP 后，把解压出来的 Skill 文件夹导入 AI 客户端。文件夹里必须包含 `SKILL.md`。

安装完成后，发送：

```text
启用 AI坤助手
```

## 2. 配置账户

在 AI坤站点创建一枚个人访问令牌，授予：

```text
assistant:read
wallet:write
api_key:reveal
```

然后在 AI 客户端的 Skill 配置或密钥配置中填写：

| 配置项 | 内容 |
|---|---|
| 站点地址 | `https://aikun.cnzc.site` |
| 访问令牌 | 刚创建的个人访问令牌 |

不要把访问令牌发到聊天里，也不要粘贴到公开文档或截图中。

配置完成后发送：

```text
我还剩多少额度？
```

如果 AI 能返回账户摘要，就表示安装和配置成功。

## 3. 可以做什么

你可以直接对 AI 说：

```text
我还剩多少额度？
```

```text
看看我的使用情况。
```

```text
站里哪些模型用得多？
```

```text
帮我比较模型价格。
```

```text
我写代码，推荐几个合适的模型。
```

```text
看看我的 API Key 状态。
```

```text
使用这个兑换码充值：XXXX-XXXX-XXXX
```

```text
获取 ID 为 123 的完整 Key。
```

AI坤助手支持：

- 查询账户余额和用量
- 查看个人 API Key 状态
- 查看模型价格参数
- 查看本站模型使用榜单
- 根据使用场景推荐模型
- 提交兑换码并返回充值结果
- 获取指定个人 Key
- 生成固定 Agent 的配置预览

兑换码和 Key 操作都通过统一的 `/api/user/read` 接口完成。
