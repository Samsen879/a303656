# Lean 4 + Mathlib

|项目|版本|
|---|---|
|仓库基准|746e4ff051208df29c8ecaf2069cc1875ced14c8|
|elan|4.5.0 (36ddaff58)|
|Lean|4.38.0-rc2，Linux x86_64，f0762daa887268d43a6198ba4c4eed7f8e3ad59b|
|Lake|5.0.0-src+f0762da|
|Mathlib|v4.38.0-rc2，3b556f815b813d7d43e156c4ffc2c07abb413ce0|

当前环境没有预装项目。工具链和缓存只在本目录的 `.lake/` 中，Git 忽略。此环境运行前用 `source .lake/setup/env.sh`。已有 elan 的新环境用 `source ~/.elan/env`，相同版本由 `lean-toolchain` 指定。

在 `analysis/persistent/lean-20261223/` 下执行。当前工作区已有完整依赖，可直接运行 `lake build`。新环境可用以下命令。

```sh
lean --version
lake --version
lake exe cache get  # 缓存不可用时用下文的分批构建命令
lake build
```

已从锁定的源码构建完整 Mathlib（18481 个 Lake jobs）。默认目标包含 [MathlibSmoke.lean](MathlibSmoke.lean)，同时执行 `import Mathlib` 与 `import A303656lean` 并检查主定理类型。合并构建已通过，共 18865 个 Lake jobs。另核对清单内 9 个 Git 依赖的提交和源码，再执行 `lake --no-cache --rehash --no-build --wfail build`，确认全部目标无需重建。

另在本目录的 `.lake/` 下创建空临时项目，只复制 Git 已跟踪的 Lean 文件、`lakefile.toml`、`lake-manifest.json` 与 `lean-toolchain`，将其 `.lake/packages` 链接到已有依赖。取消预设的 `LEAN_PATH` 后运行 `LEAN_NUM_THREADS=2 lake --no-cache --fail-fast --wfail build`。188 个模块与两个根入口全部从源码重建成功，耗时 304.5 秒，采样峰值 PSS 为 1645 MiB。

若官方缓存不可用，先确保 `lake-manifest.json` 锁定的依赖源码已就位，再在当前目录执行 `python3 -B code/build_mathlib.py`。该脚本按依赖分批调用 Lake，单批上限 320 个目标，2 小时或 7 GiB PSS 终止，最后仍由 Lake 构建整库。已生成的中间文件可复用。本机测得 31 批，最长单批 948 秒，按 4 秒间隔采样的单批最高 PSS 为 3097 MiB。

## 复核

审计要求 Python 3.10 或更新版本及 Poppler 的 `pdftotext`。本次逐页摘录使用 Poppler 25.03.0。不同版本的 PDF 文本布局可能改变分页内行号。下列命令从当前项目目录运行。`code/audit.py` 默认模式及 `--check` 都重新执行全部 Lean 公理检查。开发阶段的 `--incremental` 仅复用未变的本地结果。

```sh
python3 -I -B code/compare.py --check
python3 -I -B code/compare_model.py --check
python3 -B code/audit.py --check
python3 -I -B code/check_sources.py --core
```

`code/check_sources.py` 需要本地 Git 中保留基准提交。它逐字核对 10 份源文件中的 700 段引文，比较两份 PDF 与基准提交的原始文件，检查逐项陈述中的 Lean 源码、实例引用、公理名单和文档相对链接。它只读本地数据。PDF 中的 161 段逐页摘录由 `code/audit.py --check` 重新生成核对。

加上 `--core` 会另启 Lean，只导入覆盖 F1–F7 的 14 个项目入口，逐个检查这七项的主定理和实例。脚本要求环境中没有 F8 主定理，也没有 `AC.Limit.A2`、`AC.Limit.V`、`AC.Tail.PrimeTail`、`AC.Limit.First` 和 `AC.Limit.Second`。

## 证明体重放

本机使用 Python 3.12.14 和 Linux。执行 `python3 -I -B code/replay.py`，调用本版本 Lean 发行包自带的 `leanexport` 和 `leanchecker-paranoid --from-export`。这与上面的公理清单互补，重放使用 Lean 默认内核。

脚本枚举 `A303656lean/` 内所有显式命名的 `theorem` 和 `lemma`，并要求审计清单包含的每个声明都在其中。它读取导出文件，核对目标都有证明体，核对公理集合，再把导出交给检查器。临时文件位于被 Git 忽略的 `.lake/`，重放后自动清理。每个可执行程序限制为 1 小时、7 GiB RSS，资源采样使用 Linux 的 `/proc`。

本次重放选中 1432 个目标，含主定理和实例清单的全部 525 个声明。导出含依赖的 40051 条定理，公理仅有 `propext`、`Classical.choice`、`Quot.sound`。临时导出 340020856 字节，最终一轮导出和检查采样最高 RSS 分别为 4099 MiB 和 459 MiB。检查器返回 `Lean default kernel accepts the solution`。
