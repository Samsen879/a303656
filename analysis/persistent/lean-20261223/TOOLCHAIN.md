# Lean 4 + Mathlib

|项目|版本|
|---|---|
|仓库基准|746e4ff051208df29c8ecaf2069cc1875ced14c8|
|elan|4.5.0 (36ddaff58)|
|Lean|4.38.0-rc2，Linux x86_64，f0762daa887268d43a6198ba4c4eed7f8e3ad59b|
|Lake|5.0.0-src+f0762da|
|Mathlib|v4.38.0-rc2，3b556f815b813d7d43e156c4ffc2c07abb413ce0|

当前环境没有预装项目。工具链和缓存只在本目录的 `.lake/` 中，Git 忽略。此环境运行前用 `source .lake/setup/env.sh`。已有 elan 的新环境用 `source ~/.elan/env`，相同版本由 `lean-toolchain` 指定。

在 `analysis/persistent/lean-20261223/` 下执行

```sh
lean --version
lake --version
lake exe cache get  # 缓存不可用时用下文的分批构建命令
lake build
```

已从锁定的源码构建完整 Mathlib（18481 个 Lake jobs）。默认目标包含 [MathlibSmoke.lean](MathlibSmoke.lean)，同时执行 `import Mathlib` 与 `import A303656lean` 并检查主定理类型。合并构建已通过。

若官方缓存不可用，安装并锁定依赖后可在当前目录执行 `python3 -B code/build_mathlib.py`。该脚本按依赖分批调用 Lake，单批上限 320 个目标，2 小时或 7 GiB PSS 终止，最后仍由 Lake 构建整库。已生成的中间文件可复用。本机测得 31 批，最长单批 948 秒，按 4 秒间隔采样的单批最高 PSS 为 3097 MiB。

## 复核

审计要求 Python 3.10 或更新版本及 Poppler 的 `pdftotext`。本次逐页摘录使用 Poppler 25.03.0。不同版本的 PDF 文本布局可能改变分页内行号。下列命令从当前项目目录运行，默认及 `--check` 都重新执行全部 Lean 公理检查。开发阶段的 `--incremental` 仅复用未变的本地结果。

```sh
python3 -I -B code/compare.py --check
python3 -I -B code/compare_model.py --check
python3 -B code/audit.py --check
```
