# web-access：Codex 适配补丁

`web-access` 的整体设计（CDP 直连、登录态复用、并行子 agent）很适合 Codex，但入口文件里写死了 Claude Code 的环境变量和工具名。按下面五处修改即可，不必重写技能。

原版：MIT，作者 一泽Eze，https://github.com/eze-is/web-access

## 1. 定义 SKILL_DIR

在 `SKILL.md` 开头「前置检查」之前加：

```markdown
先将包含本文件的绝对目录记为 `SKILL_DIR`，后续所有脚本路径都由它展开。不要假设当前工作目录。
```

然后把全部 4 处 `${CLAUDE_SKILL_DIR}` 替换为 `${SKILL_DIR}`：

- 第 23 行 `check-deps.mjs`
- 第 30 行 `config.env`
- 第 94 行 `find-url.mjs`
- 第 118 行 `check-deps.mjs`

## 2. 跨平台停止 proxy

原句：

```text
切换浏览器时，proxy 是长驻进程，需先 `pkill -f cdp-proxy.mjs` 再重跑 check-deps。
```

改为：

```text
切换浏览器时，proxy 是长驻进程，需先停止它再重跑 check-deps：
- macOS / Linux：`pkill -f cdp-proxy.mjs`
- Windows PowerShell：`Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'cdp-proxy\.mjs' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }`
```

## 3. 把工具名改成能力描述

原表格依赖 `WebSearch` / `WebFetch`，这两个名字在 Codex 里不一定存在。改为：

| 场景 | 首选能力 |
|---|---|
| 搜索摘要或关键词结果，发现信息来源 | 宿主的联网搜索工具（如有） |
| URL 已知，需要定向提取 | 宿主的 URL 读取工具；没有就用 `curl` + 正文提取 |
| URL 已知，需要原始 HTML | `curl` |
| 非公开内容、登录态、交互操作 | 浏览器 CDP |

在表格后补一句：

```markdown
宿主没有联网搜索工具时，不要空等：直接用 CDP 打开搜索引擎或目标站点。工具名不重要，拿到一手内容才重要。
```

## 4. 临时文件路径

第 141 行的 `/tmp/shot.png` 在 Windows 不存在。改为工作区内的临时目录，例如：

```text
<workspace>/.tmp/shot.png
```

并在截图前确保目录存在。

## 5. 子 agent 的加载语句

第 220 行附近的子 agent prompt 要求「必须加载 web-access skill」。在 Codex 里改成：

```text
先加载 web-access 技能并遵循其指引；技能入口是本机 ~/.codex/skills/web-access/SKILL.md。
```

如果宿主不支持子 agent，主 agent 串行执行，不要伪造并行结果。

## 验证

改完后运行：

```powershell
node "$env:USERPROFILE\.codex\skills\web-access\scripts\check-deps.mjs"
```

期望 `exit 0`。然后做一次最小任务：打开一个公开页面、取标题、关闭自己创建的 tab，确认登录态和 `/close` 都正常。
