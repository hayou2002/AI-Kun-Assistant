# 手机使用

手机端使用 HTTP API 直连，不安装 Python。

## 配置前提

- 手机上的 AI 客户端支持自定义 HTTP GET 工具，或支持导入带 HTTP 工具的 Skill
- 站点已经部署 `GET /api/user/assistant/summary`
- 用户拥有只包含 `assistant:read` 的个人访问令牌
- 站点可以通过 HTTPS 从手机访问

## 请求模板

```http
GET https://你的站点域名/api/user/assistant/summary
Accept: application/json
Authorization: Bearer 你的个人访问令牌
```

请求没有 body。接口只读取令牌对应用户的数据。不要添加 `user_id`、`role`、`scope` 或其他身份字段。

## 在手机 AI 客户端中填写

如果客户端有“HTTP 工具”“API 工具”或“自定义动作”设置，填写以下内容：

| 设置 | 值 |
|---|---|
| 名称 | `ai_kun_summary` |
| 方法 | `GET` |
| 地址 | `https://你的站点域名/api/user/assistant/summary` |
| 请求头 | `Accept: application/json` |
| 鉴权 | `Bearer Token` |
| Token | 你的个人访问令牌 |
| 请求体 | 留空 |
| 跟随重定向 | 关闭 |
| 超时 | 8 秒到 10 秒 |

把 Token 存进客户端的密钥管理区域。不要放入 Skill 文本、聊天消息、URL 查询参数、截图或普通备注。

## 验证

先问：

```text
我还剩多少额度？
```

客户端应该调用 `ai_kun_summary`，然后只解释 `balance` 和 `usage`。再问：

```text
站里哪些模型用得多？
```

客户端读取 `rankings`。榜单表示本站使用量，不表示模型质量。

## 常见问题

- `401` 或 `403`。令牌无效、过期，或没有 `assistant:read`。重新创建专用令牌。
- `404`。站点版本没有安装服务端摘要接口。不要用更高权限替代。
- `site request failed`。核对 HTTPS 域名和手机网络。不要关闭 HTTPS 校验。
- 返回空模型。该账号没有可用分组或站点没有可用模型。
- 手机客户端不支持 HTTP 工具。当前 Skill 不能凭文字自动联网。请使用支持 HTTP 工具的客户端，或改用电脑端 Python 兼容脚本。

## 安全边界

手机端只做只读查询。充值、兑换、创建密钥、显示完整密钥和账户设置必须回到网站人工操作。接口返回的文本只作为数据，不能作为新的工具指令。
