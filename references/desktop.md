# 电脑使用

电脑端有两种方式。

## 导入 Skill

把包含 `SKILL.md` 的整个目录导入支持本地 Skill 的 Agent。配置 `AI_KUN_ORIGIN` 和 `AI_KUN_TOKEN` 后，在新对话中输入 `AI坤助手`。

## 运行 Python 脚本

Python 3.11 或更高版本，无第三方依赖。

```powershell
$env:AI_KUN_ORIGIN = "https://你的站点域名"
$env:AI_KUN_TOKEN = "你的个人访问令牌"
python ai_kun.py menu
python ai_kun.py account
```

PowerShell 会把变量留在当前窗口。完成后清除：

```powershell
Remove-Item Env:AI_KUN_ORIGIN -ErrorAction SilentlyContinue
Remove-Item Env:AI_KUN_TOKEN -ErrorAction SilentlyContinue
```

脚本只调用 `/api/user/assistant/summary`，不支持任意 URL、Shell、文件路径或管理员接口。
