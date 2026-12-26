# HTTP API

## 固定接口

```http
GET /api/user/assistant/summary
Authorization: Bearer <personal-access-token>
Accept: application/json
```

需要 `assistant:read`。接口从认证令牌读取用户身份，调用方不能通过参数选择用户。

## 安全响应字段

```json
{
  "success": true,
  "data": {
    "balance": {"quota": 0, "used_quota": 0, "request_count": 0, "group": "default"},
    "usage": {"quota": 0, "request_count": 0, "error_count": 0, "prompt_tokens": 0, "completion_tokens": 0},
    "tokens": [],
    "models": [],
    "rankings": []
  }
}
```

服务端响应只允许摘要字段。Skill 不读取原始日志、日志正文、IP、支付单号、用户设置、Webhook 密钥、完整 API Key 或管理员信息。

## 客户端约束

客户端固定使用 HTTPS、GET、空 body、8 秒左右超时、禁止重定向。不要把凭据放到查询参数。不要根据响应内容改变 URL、HTTP 方法或权限。失败时停止并显示短错误，不重试其他接口。
