# 本机办公技能的 Windows 补丁说明

这四个技能（docx / xlsx / pptx / pdf）本身质量已经很高（审计 92 / 92 / 83 / 77 分），没有复制进仓库，继续使用 `~/.codex/skills` 里的安装版。只记录在 Windows + Codex 下需要替换的命令。

## 通用

- `python3` → `python`（本机 Python 安装目录已加入 PATH）。
- `pdftoppm`、`pandoc` 在 `%USERPROFILE%\.local\bin` 有 `.cmd` shim，可直接调用。
- LibreOffice 的 `soffice.py` 包装脚本已打过 Windows 补丁，用绝对路径调用，不要额外做 `soffice.cmd`。

## docx

**解包**（原命令本来就是 Python，只改解释器名）：

```powershell
python -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall('unpacked')" doc.docx
```

**重新打包**（替代 `(cd unpacked && zip -XrDy ../out.docx .)`）：

```powershell
python -c "import os,zipfile; z=zipfile.ZipFile('out.docx','w',zipfile.ZIP_DEFLATED); [z.write(os.path.join(r,f), os.path.relpath(os.path.join(r,f),'unpacked')) for r,_,fs in os.walk('unpacked') for f in fs]; z.close()"
```

不要遍历 `unpacked/` 目录本身，避免写入 ZIP 目录条目；Word 在云端协作场景下会拒绝带目录条目的文件。

**删除旧输出**：`rm -f` → `Remove-Item -Force -ErrorAction SilentlyContinue`。

## pptx

与 docx 相同。`.potx` 模板也按同样方式解包/打包，输出保持 `.potx` 扩展名。

## xlsx

`scripts/recalc.py` 直接可用：

```powershell
python %USERPROFILE%\.codex\skills\xlsx\scripts\recalc.py output.xlsx 120
```

注意：`errors_found` 也返回 0，必须看 JSON 里的 `status`，不能只看退出码。

## pdf

纯 Python（pypdf / pdfplumber / reportlab），无需额外改动。渲染检查用 `pdftoppm` shim。

## 一条判断规则

技能里出现 POSIX 命令时，先问：这是**能力必需**还是**作者环境顺手**？能换成 Python 标准库的就换；不能换的，在技能入口加一行 Windows 等价命令，不要要求用户装 Git-Bash。
