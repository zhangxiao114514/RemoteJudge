<!-- 精简版 Copilot 指南（20–50 行） -->
# RemoteJudge — 快速上手要点

- 类型：单模块 Flask 应用，主入口 `remotejudge/app.py`。
- 关键模块：`app.py`（路由、Flask app、CLI）、`models.py`（`User/Problem/Submission`）、
  `judge_services.py`（远程评测抽象）、`config.py`（配置）、`init_db.py`（初始化 DB）。

- 核心数据流：前端提交表单 -> `submit` 路由（读取 `platform, problem_id, code, language`）
  -> `JudgeService.submit(platform, ...)` -> 对应 `_handle_*` 返回提交状态 -> 写入 `Submission`。

- 约定与注意点：
  - 平台 key 使用小写（如 `codeforces`），语言映射在 `JudgeService._get_language_id()`。
  - `models.py` 从 `remotejudge.app` 导入 `db`，修改时注意导入顺序以避免循环引用。
  - 数据库是 SQLite，路径由 `remotejudge/config.py` 中的 `SQLALCHEMY_DATABASE_URI` 指定（默认 `remotejudge/data.sqlite`）。

- 本地运行 & 常用命令（PowerShell）示例：
  ```powershell
  pip install flask flask-login flask-sqlalchemy requests beautifulsoup4
  python remotejudge/app.py
  $env:FLASK_APP = "remotejudge.app"; flask init-db
  $env:FLASK_APP = "remotejudge.app"; flask add-sample
  ```

- 扩展/集成提示：
  - 添加真实提交支持：在 `judge_services.py` 中实现 `_handle_codeforces/_handle_spoj` 等，处理登录、CSRF、会话与速率限制。
  - 若改动模型，先运行 `python remotejudge/init_db.py` 来创建/验证表结构。
  - 前端模板在 `remotejudge/templates/`，静态资源在 `remotejudge/static/`。

- 优先任务（给 AI 代理）：
  1. 阅读 `submit` 路由与 `JudgeService` 接口，确定扩展点（语言映射、平台 handler）。
  2. 若要实现真实平台交互，示例先实现登录+提交的单一平台后再推广。
  3. 添加 `requirements.txt`（建议）并在 README 中写入快速启动指令。

如需我把某个平台的登录/提交示例加入本说明（例如 Codeforces 使用 requests + session 登录并提交），回复要实现的平台，我会补充示例代码片段。
