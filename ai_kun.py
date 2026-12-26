"""Safe command client for the downloadable AI坤助手 Skill.

The command surface is deliberately fixed. It never accepts a URL, shell command,
file path, or route from the caller. Set AI_KUN_ORIGIN and AI_KUN_TOKEN in the
local Skill runner environment.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

MAX_RESPONSE = 2_000_000
TIMEOUT = 8
ALLOWED_PATHS = {
    "/api/user/read",
}
SAFE_AGENTS = {"claude-code", "codex", "opencode", "cursor", "openai-compatible"}


class AssistantError(Exception):
    pass


class RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        raise AssistantError("redirect is not allowed")


def origin() -> str:
    value = os.environ.get("AI_KUN_ORIGIN", "").strip().rstrip("/")
    parsed = urlsplit(value)
    if parsed.scheme != "https" and not (
        parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "::1"}
    ):
        raise AssistantError("AI_KUN_ORIGIN must use HTTPS, or HTTP on loopback")
    if (
        not parsed.hostname
        or parsed.username
        or parsed.password
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
    ):
        raise AssistantError("invalid AI_KUN_ORIGIN")
    return value


def request(path: str, method: str = "GET", payload: object | None = None) -> object:
    if path not in ALLOWED_PATHS or method not in {"GET", "POST"}:
        raise AssistantError("route is not allowed")
    token = os.environ.get("AI_KUN_TOKEN", "")
    if not token or not token.isascii() or not token.isprintable() or len(token) > 512:
        raise AssistantError("invalid AI_KUN_TOKEN")
    headers = {"Authorization": "Bearer " + token, "Accept": "application/json"}
    body = None
    if method == "POST":
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload or {}, ensure_ascii=False).encode()
    opener = build_opener(RejectRedirect())
    try:
        with opener.open(
            Request(origin() + path, data=body, headers=headers, method=method), timeout=TIMEOUT
        ) as response:
            if response.status != 200:
                raise AssistantError("site request failed")
            raw = response.read(MAX_RESPONSE + 1)
    except AssistantError:
        raise
    except HTTPError as exc:
        raise AssistantError("site request failed") from exc
    except Exception as exc:
        raise AssistantError("site request failed") from exc
    if len(raw) > MAX_RESPONSE:
        raise AssistantError("site response is too large")
    try:
        envelope = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AssistantError("site response is invalid") from exc
    if not isinstance(envelope, dict) or envelope.get("success") is not True:
        raise AssistantError("site request failed")
    return envelope.get("data")


def menu() -> str:
    return """AI坤助手

1. 我的账户
2. 充值与兑换
3. 模型广场
4. 配置中心

回复编号或直接输入需求。输入“取消”可停止当前操作。"""


def project(row, fields):
    if not isinstance(row, dict):
        raise AssistantError("invalid summary")
    return {
        k: v
        for k, v in row.items()
        if k in fields.split()
        and (
            (isinstance(v, (float, int)) and math.isfinite(v))
            or (
                k == "model_name"
                and isinstance(v, str)
                and len(v) <= 128
                and v.isprintable()
            )
        )
    }


def summary():
    data = request("/api/user/read")
    if not isinstance(data, dict):
        raise AssistantError("invalid summary")
    result = {
        "balance": project(data.get("balance"), "quota used_quota request_count"),
        "usage": project(
            data.get("usage"),
            "quota request_count error_count prompt_tokens completion_tokens",
        ),
    }
    for name, fields in [
        ("tokens", "id status remain_quota unlimited_quota expired_time accessed_time"),
        ("models", "model_name quota_type model_price model_ratio completion_ratio"),
        ("rankings", "model_name rank total_tokens share"),
    ]:
        rows = data.get(name) or []
        if not isinstance(rows, list):
            raise AssistantError("invalid summary")
        result[name] = [project(row, fields) for row in rows[:100]]
    return result


def account():
    data = summary()
    return json.dumps(
        {"balance": data["balance"], "usage": data["usage"]},
        ensure_ascii=False,
        indent=2,
    )


def wallet() -> str:
    return "请在 AI坤站点完成充值与兑换。"


def redeem(code: str) -> str:
    if not code or len(code) > 512 or not code.isprintable():
        raise AssistantError("invalid redemption code")
    return json.dumps(request("/api/user/read", "POST", {"action": "redeem", "code": code}), ensure_ascii=False)


def reveal_key(token_id: int) -> str:
    if token_id <= 0:
        raise AssistantError("invalid token id")
    return json.dumps(request("/api/user/read", "POST", {"action": "reveal_key", "token_id": token_id}), ensure_ascii=False)


def keys() -> str:
    return json.dumps(summary()["tokens"], ensure_ascii=False, indent=2)


def models(view: str, query: str = "") -> str:
    data = summary()
    if view == "rankings":
        return json.dumps(data.get("rankings", []), ensure_ascii=False)
    if view == "recommend":
        return json.dumps(
            {
                "query": query[:200],
                "models": data.get("models", []),
                "rankings": data.get("rankings", []),
            },
            ensure_ascii=False,
        )
    return json.dumps(data.get("models", []), ensure_ascii=False)


def config(agent: str) -> str:
    if agent not in SAFE_AGENTS:
        raise AssistantError("agent is not supported")
    return json.dumps(
        {
            "agent": agent,
            "origin": origin(),
            "api_key": "使用已保存的 Key，不在对话中显示完整密钥",
            "write": False,
        },
        ensure_ascii=False,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument(
        "action",
        choices=("menu", "account", "wallet", "keys", "redeem", "reveal_key", "models", "config"),
    )
    parser.add_argument(
        "--view", choices=("prices", "rankings", "recommend"), default="prices"
    )
    parser.add_argument("--query", default="")

    parser.add_argument("--agent", choices=sorted(SAFE_AGENTS))
    parser.add_argument("--code", default="")
    parser.add_argument("--token-id", type=int, default=0)
    args = parser.parse_args(argv)
    if args.action == "menu":
        output = menu()
    elif args.action == "account":
        output = account()
    elif args.action == "wallet":
        output = wallet()
    elif args.action == "redeem":
        output = redeem(args.code)
    elif args.action == "reveal_key":
        output = reveal_key(args.token_id)
    elif args.action == "keys":
        output = keys()
    elif args.action == "models":
        output = models(args.view, args.query)
    else:
        output = config(args.agent or "")
    print(output)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OverflowError, RecursionError):
        raise SystemExit("无效地址或响应") from None
    except AssistantError as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        raise SystemExit(2)
