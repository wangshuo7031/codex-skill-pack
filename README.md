# Codex Skill Pack · 技能补强包

对已有 11 个本地技能做了一次 Codex 适配审计，只保留**真正能提升日常体验、且不绑定某一台机器**的部分，重写或补强后放在这里。

审计日期：2026-11-28

## 先说结论：哪些技能适合 Codex

| 类型 | 适合度 | 原因 |
|---|---|---|
| 写作与思考流程（humanizer、doc-coauthoring、internal-comms） | 高 | 纯方法与语言能力，不依赖宿主 API，换模型不失效 |
| 办公文档（docx / xlsx / pptx / pdf） | 高 | 有确定性脚本和质量门禁，适合 Codex 执行；但命令需兼容 Windows |
| 浏览器自动化（web-access） | 高，但需改造 | 原版按 Claude Code 的工具名和环境变量写，直接装会在 Codex 里断链 |
| 超大型第三方工作流（ppt-master，37 MB / 13,000 文件） | 中 | 应跟随上游安装与更新，不适合复制进技能仓库 |
| 本机专用服务（our-free-model、hindsight-coding-agent） | 低（对公众） | 路径、端口、本地插件都绑定这台机器，公开仓库没有复用价值 |

## 审计结果（补强前）

| 技能 | 得分 | 主要问题 | 处理 |
|---|---:|---|---|
| humanizer | 100 | 无结构性问题，缺中文模式 | 保留，新增中文 AI 味清单 |
| internal-comms | 92 | 只有 32 行路由，格式太薄 | 重写为 1 个入口 + 8 种场景 |
| pdf | 92 | 无 | 保持原样，不复制 |
| xlsx | 92 | 无 | 保持原样，不复制 |
| our-free-model | 84 → 92 | 写死 `D:\...` 本机路径、bash 取 key | 本地补 PowerShell，不收录 |
| pptx | 83 → 89 | `python3`、`zip` 在 Windows 缺失 | 本地补兼容说明 |
| docx | 80 → 86 | `python3`、`zip`、artifact 用语 | 本地补兼容说明 |
| ppt-master | 67 | 37 MB、13,016 个文件 | 跟随上游，不 vendoring |
| web-access | 25 → 89 | `${CLAUDE_SKILL_DIR}`、`pkill`、WebSearch/WebFetch | 本地改造，仓库只放补丁说明 |
| hindsight-coding-agent | 14 | 绑定本机插件与 Claude 词汇 | 不收录 |
| doc-coauthoring | 0 → 100 | 几乎每步都写 Claude / artifact / 连接器 | 按 Codex 重写 |

完整发现与修复建议见 [docs/skill-audit-2026-11-28.md](docs/skill-audit-2026-11-28.md)。

## 包含的技能

```text
skills/
├── doc-coauthoring/   三阶段文档共创：收集上下文 → 分节起草 → 陌生读者测试
├── humanizer/         去 AI 味；英文原版 + 中文补充清单
├── internal-comms/    内部沟通：3P、状态报告、领导更新、Newsletter、FAQ、事故、公告
└── skill-audit/       技能审计器：发现描述、可移植性、断链、上下文成本
```

### doc-coauthoring

适用于规格、设计文档、ADR、提案、PRD、RFC、Runbook、复盘。核心改动：

- 不再要求一次问 5–10 个问题；用户已给上下文时先写 brief，再只问缺口。
- 文档落在工作区文件里，不依赖 artifact。
- 读者测试用独立子 agent，只给文档正文，不给对话历史；没有子 agent 时给问题集与答案键，不假装测试过。
- 增加按文档类型的骨架与问题库。

### humanizer

保留原版 26 条英文模式，新增 `references/patterns-zh.md`：

- 翻译腔（在……的背景下、通过……的方式、对……进行……）
- 大词与空词（赋能、闭环、抓手、极大地、持续深入）
- 口号节奏（四字格堆砌、既要又要、以……为……）
- 格式套路（每条加粗、emoji 小标题、结尾升华）

### internal-comms

从 32 行扩成可执行的路由 + 8 个场景参考。统一质量线：首句给结论、一个主要请求、数字与日期、绝对时间、明确 owner。

### skill-audit

用脚本扫描任意技能目录，输出分数、等级、逐行发现。适合在分享技能前自查，或排查"技能为什么不触发"。

```bash
python skills/skill-audit/scripts/audit_skills.py ~/.codex/skills
python skills/skill-audit/scripts/audit_skills.py ~/.codex/skills --json
python skills/skill-audit/scripts/audit_skills.py . --threshold 70
```

评分模型：发现性 26、命名 10、入口规模 6、包体 13、断链与可移植性按条扣分。A ≥ 85，B ≥ 70，C ≥ 55，D < 55。

## 安装

把需要的技能目录复制到 Codex 技能目录：

```powershell
# Windows
Copy-Item -Recurse .\skills\* "$env:USERPROFILE\.codex\skills\"
```

```bash
# macOS / Linux
cp -R skills/* ~/.codex/skills/
```

新开一个 Codex 会话生效。技能通过 `SKILL.md` 的 `name` 与 `description` 自动发现，不需要注册命令。

只装一个也可以：

```powershell
Copy-Item -Recurse .\skills\humanizer "$env:USERPROFILE\.codex\skills\"
```

## 设计原则

1. **先能触发，再谈质量。** 描述写清能力与触发场景；不写营销文案。
2. **不绑定宿主。** 用"能力"描述工具（搜索网页、读取 URL），不写死 `WebSearch`、`artifact`、`CLAUDE_SKILL_DIR`。
3. **跨平台。** Windows 上 `python` 可用就用 `python`；`zip/unzip`、`pkill`、`sed -i` 不作为必需依赖。
4. **渐进披露。** 入口只放路由与硬约束；长清单、模板、评分表放 `references/`，按需读取。
5. **文件优先。** 长文档、报告、清单落在工作区，聊天只放决策与差异。
6. **不过度提问。** 能从工作区或已给信息推断的，不问；必须假设时显式标注。

## 未收录的技能怎么处理

- **docx / xlsx / pptx / pdf**：继续用已安装版本。本机已打 LibreOffice 路径补丁；使用时把 `python3` 换成 `python`，把 `zip/unzip` 换成 Python `zipfile`。详见 [docs/local-patches.md](docs/local-patches.md)。
- **web-access**：保留本地安装，按 [docs/web-access-codex.patch.md](docs/web-access-codex.patch.md) 改三处：`SKILL_DIR`、跨平台停止进程、工具能力描述。
- **ppt-master**：从上游安装并锁定版本，不复制进仓库。
- **our-free-model / hindsight-coding-agent**：本机专用，留在本机。

## 许可与来源

- 本仓库原创部分：MIT，见 [LICENSE](LICENSE)。
- `doc-coauthoring`、`internal-comms`：改编自 Anthropic 的 Apache-2.0 技能，保留 Apache-2.0，见 [NOTICE.md](NOTICE.md) 与 [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt)。
- `humanizer`：MIT，模式来自 Wikipedia 的 "Signs of AI writing"；中文清单为本仓库新增。

## English summary

An audit-driven Codex skill pack. Eleven local skills were scanned for discovery quality, host portability, broken links, and context cost. Four are published here: a rewritten `doc-coauthoring` workflow, `humanizer` with a Chinese-pattern supplement, an expanded `internal-comms` kit, and a `skill-audit` scanner. Machine-specific and oversized third-party packs are deliberately not vendored; patch notes explain how to adapt them locally.
