# Codex 技能审计报告

日期：2026-11-28  
范围：`~/.codex/skills` 10 个技能 + `~/.agents/skills` 1 个技能  
工具：`skills/skill-audit/scripts/audit_skills.py`（本仓库）

## 方法

对每个 `SKILL.md` 检查五类问题：

1. **发现性** — 名称是否合法、目录是否同名、description 是否同时说明"做什么"和"何时用"。
2. **可移植性** — 是否写死本机路径、`python3`、`pkill`/`sed -i`/`zip`、`${CLAUDE_SKILL_DIR}`。
3. **宿主绑定** — 是否依赖 Claude 产品词汇、`artifact`、`create_file`、`WebSearch`/`WebFetch` 等特定工具名。
4. **结构** — 入口行数、包体大小、相对链接是否断。
5. **上下文成本** — 是否该按模式拆分到 `references/`，是否有 37 MB / 13,000 文件的包体。

评分是**排查顺序**，不是内容质量分。100 分只代表没有机械问题；humanizer 补强前也是 100 分，但它缺中文模式，分数看不出来。

## 总表

| 技能 | 补强前 | 补强后 | 结论 |
|---|---:|---:|---|
| doc-coauthoring | 0 | 100 | 按 Codex 重写，发布 |
| humanizer | 100 | 100 | 结构不动，新增中文清单，发布 |
| internal-comms | 92 | 100 | 从 32 行扩为 8 个场景，发布 |
| skill-audit | — | 100 | 新增审计器，发布 |
| docx | 80 | 86 | 本地补 Windows 说明，不发布 |
| pptx | 83 | 89 | 本地补 Windows 说明，不发布 |
| pdf | 92 | 92 | 保持原样 |
| xlsx | 92 | 92 | 保持原样 |
| web-access | 25 | 89 | 本地改造，仓库只放补丁说明 |
| our-free-model | 84 | 92 | 本机专用，补 PowerShell 调用 |
| ppt-master | 67 | 67 | 37 MB / 13,016 文件，跟随上游 |
| hindsight-coding-agent | 14 | 14 | 本机插件，不发布 |

`web-access` 和 `docx`/`pptx` 剩余的扣分来自**故意保留的 POSIX 命令**（macOS 的 `pkill`、打包用的 `zip`），旁边已给出 Windows 等价做法。这类扣分不应通过删掉原命令来消除。

## 逐项结论

### doc-coauthoring：0 → 100

**原问题：** 三个阶段的几乎每一步都绑定 Claude 产品——"fresh Claude"做读者测试、`create_file` 做 artifact、Claude 设置里的 connectors、`str_replace` 编辑 artifact。在 Codex 里这些词没有对应动作，模型会停在"我无法访问 artifact"。

**处理：** 保留三阶段骨架，重写执行层：

- 上下文收集改成 **brief 六字段 + 只问缺口**；用户已给材料时不再走 5–10 问。
- 文档落在工作区文件，明确"一稿一文件"，不造 `doc-v2-final.md`。
- 读者测试改为：独立子 agent、只给文档正文、两个角色（任务读者 + 怀疑审稿人）、80% 通过线；无子 agent 时给问题集和答案键，并明确"不算已验证"。
- 新增 PRD、RFC、ADR、提案、Runbook、复盘、单页备忘录的骨架。

**为什么适合 Codex：** 这是纯流程与写作判断，不依赖某个宿主的功能；Codex 有文件系统、子 agent、diff，正好承接。

### humanizer：100 → 100（内容增强）

**原问题：** 26 条模式全部来自英文写作，中文文本的直接翻译腔、四字格、大词、口号节奏没有覆盖。

**处理：** 英文主文件保持原样（397 行，自包含，适合一次性加载）；新增 `references/patterns-zh.md`，按中文特有模式分六组，每条给识别信号、问题、改法、前后对照。中文任务才读这个文件，英文任务不受影响。

**为什么适合 Codex：** 去 AI 味是高频需求，且完全模型无关；中文补充对中文用户是直接收益。

### internal-comms：92 → 100

**原问题：** 只有 32 行路由和 4 个示例文件，示例里还带着"Claude 应该使用"和特定公司的 Slack/Google Drive 假设。实际写公告时缺少格式、长度、owner、截止时间这些硬约束。

**处理：** 重写入口为"四个事实 + 六条质量线 + 路由表"，补 8 个场景：3P、状态报告、领导更新、Newsletter、FAQ、事故通知、发布公告、通用消息。每个场景给结构、示例、常见失败。

**为什么适合 Codex：** 内部沟通是"有明确质量门禁的写作"，Codex 可以直接产出可发送的草稿，而不是泛泛建议。

### skill-audit：新增

**作用：** 扫描任意技能目录，输出分数、等级、逐行发现；支持 `--json`、`--threshold`；支持 `audit_ignore` 标记"这是故意引用的反模式"。

**为什么适合 Codex：** 技能生态越大，越需要机械检查。分享前跑一次，能提前发现"为什么这个技能不触发"和"为什么换台机器就断"。

### docx / pptx：80/83 → 86/89

**原问题：** `python3` 在 Windows 不存在；`zip`/`unzip` 不是 Windows 自带；SKILL.md 里的 `rm -f`、`cd &&` 是 POSIX 写法。

**处理：** 本地把 `python3` 改为 `python`，在入口加一行 Windows 说明：用 Python `zipfile` 重打包，且不要写 ZIP 目录条目。完整替换命令见 [local-patches.md](local-patches.md)。

**为什么不发布：** 这两个技能是 Anthropic 的 Apache-2.0 包，含 1.1 MB 脚本与模板；复制进仓库收益低、维护成本高。保留安装版并记录补丁更合适。

### pdf / xlsx：92 → 92

没有结构性问题。pdf 是纯 Python 工具链；xlsx 的门禁（`recalc.py` 的 `errors_found`）设计得很好。保持原样。

### web-access：25 → 89

**原问题：**

- 4 处 `${CLAUDE_SKILL_DIR}`，在 Codex 里是空字符串，所有脚本路径失效。
- `pkill -f cdp-proxy.mjs` 只有 macOS/Linux 写法。
- 工具表要求 `WebSearch` / `WebFetch`，Codex 不一定提供这两个名字。
- 截图示例写死 `/tmp/shot.png`。

**处理：** 本地按 [web-access-codex.patch.md](web-access-codex.patch.md) 改五处：`SKILL_DIR`、跨平台停进程、工具名改能力描述、临时目录改工作区、子 agent 加载语句。核心脚本没有改，CDP proxy 本身已经是跨平台的（读 `LOCALAPPDATA`）。

**为什么不发布：** 这是 一泽Eze 的 MIT 技能，适合跟随上游更新；仓库放补丁说明，避免制造一个会过期的分叉。

### our-free-model：84 → 92

**原问题：** 启动命令用 Git-Bash 的 `/d/...`，取 key 用 `grep`/`sed`，在 PowerShell 里直接失败。

**处理：** 本地补 PowerShell 的启动、健康检查、模型列表、对话调用；路径改用 `D:\...` 与 `$env:USERPROFILE`。

**为什么不发布：** 端口、数据目录、上游服务都绑定本机，公开仓库没有复用价值。

### ppt-master：67 → 67

**原问题：** 37.19 MB、13,016 个文件；`python3` 命令需要 Windows 回退；入口有大量赞助商与第三方模型推荐。

**处理：** 不复制、不改写。它本身已有 Codex 支持，按上游安装并锁版本；使用时把 `python3` 换成 `python`。

### hindsight-coding-agent：14 → 14

**原问题：** 734 行，几乎全部在描述本机的 Hindsight 插件、Claude Code 安装参数和本地 daemon。它是**生成文件**，改了会被 `npm run skill:build` 覆盖。

**处理：** 不动。它只在这台机器上有意义。

## 判定规则：什么样的技能适合 Codex

**适合：**

1. 能力是**方法**而不是某个产品的菜单——写作、审稿、拆解、检查清单。
2. 有**确定性脚本**兜底——格式转换、公式重算、渲染验证。
3. 能用**文件 + 命令**完成，不依赖聊天界面里的专有对象。
4. 失败时有明确回退——没有子 agent 就人工测，没有搜索工具就 CDP。

**不适合直接搬：**

1. 绑定某台机器的路径、端口、本地服务。
2. 绑定某个宿主的工具名、环境变量、产品词汇。
3. 超过 20 MB 或上千文件的第三方工作流——跟随上游，不要 vendoring。
4. 纯提示词堆砌、没有可验证产出和停止条件的"万能技能"。

## 复现

```bash
# 扫描全部已安装技能
python skills/skill-audit/scripts/audit_skills.py ~/.codex/skills ~/.agents/skills

# 只看本仓库
python skills/skill-audit/scripts/audit_skills.py ./skills

# CI 门禁
python skills/skill-audit/scripts/audit_skills.py ./skills --threshold 85
```

## 未做的事

- 没有把 office 四件套复制进仓库：包体大、许可见 NOTICE、上游更新频繁。
- 没有分叉 web-access / ppt-master：只给补丁说明，避免过期分叉。
- 没有追求所有技能 100 分：`pkill`、`zip` 这类命令在对应平台是正确写法，删掉反而降低可执行性。
- 没有改 hindsight：它是生成文件，改动会被构建覆盖。
