# RemoteJudge — 快速启动

本仓库是一个小型的 Flask 在线评测桥接示例。下面给出在 Windows PowerShell 上的快速启动步骤。

1. （可选）创建并激活虚拟环境：

```powershell
# 在项目根目录执行：
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. 安装依赖：

```powershell
pip install -r requirements.txt
```

3. 初始化数据库（两种方式任选其一）：

```powershell
# 直接运行初始化脚本
python remotejudge/init_db.py
# 或者使用 Flask CLI（需先设置 FLASK_APP）
$env:FLASK_APP = "remotejudge.app"; flask init-db
```

4. 添加示例数据（可选）：

```powershell
$env:FLASK_APP = "remotejudge.app"; flask add-sample
```

5. 启动开发服务器：推荐使用模块运行以避免相对导入问题

```powershell
# 使用虚拟环境的 python（推荐）
.\.venv\Scripts\python.exe -m remotejudge.app
# 或者使用 Flask run
$env:FLASK_APP = "remotejudge.app"; flask run
```

注意事项：
- 若直接运行 `python remotejudge/app.py` 可能会遇到相对导入问题，故建议使用 `-m remotejudge.app` 或者 `FLASK_APP=remotejudge.app`。
- 数据库默认为 SQLite，文件位于 `remotejudge/data.sqlite`（由 `remotejudge/config.py` 指定）。
- 若需实现真实平台提交，请在 `remotejudge/judge_services.py` 的 `_handle_*` 中实现登录与提交逻辑，注意 CSRF、会话与速率限制。

参考：仓库中已添加 `.github/copilot-instructions.md` 包含面向 AI 代理的快速要点。
