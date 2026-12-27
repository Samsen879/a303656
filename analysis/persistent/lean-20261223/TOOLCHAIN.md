# Lean 4 + Mathlib

本轮从 `2b1cd817f893f9400ad3fd704d34d83537c1ccf3` 开始，沿用上轮锁文件。复现本轮结果请用 [REPORT.md 的命令](REPORT.md#复现命令)。本文先保留旧环境记录，第二轮的 G0 和 G5 结果列在后面。

## 第一轮 · 版本与原始重建记录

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

### 第一轮复核

审计要求 Python 3.10 或更新版本及 Poppler 的 `pdftotext`。本次逐页摘录使用 Poppler 25.03.0。不同版本的 PDF 文本布局可能改变分页内行号。下列命令从当前项目目录运行。`code/audit.py` 默认模式及 `--check` 都重新执行全部 Lean 公理检查。开发阶段的 `--incremental` 仅复用未变的本地结果。

```sh
python3 -I -B code/compare.py --check
python3 -I -B code/compare_model.py --check
python3 -B code/audit.py --check
python3 -I -B code/check_sources.py --core
```

`code/check_sources.py` 需要本地 Git 中保留基准提交。它逐字核对 10 份源文件中的 700 段引文，比较两份 PDF 与基准提交的原始文件，检查逐项陈述中的 Lean 源码、实例引用、公理名单和文档相对链接。它只读本地数据。PDF 中的 161 段逐页摘录由 `code/audit.py --check` 重新生成核对。

加上 `--core` 会另启 Lean，只导入覆盖 F1–F7 的 14 个项目入口，逐个检查这七项的主定理和实例。脚本要求环境中没有 F8 主定理，也没有 `AC.Limit.A2`、`AC.Limit.V`、`AC.Tail.PrimeTail`、`AC.Limit.First` 和 `AC.Limit.Second`。

### 第一轮证明体重放

本机使用 Python 3.12.14 和 Linux。执行 `python3 -I -B code/replay.py`，调用本版本 Lean 发行包自带的 `leanexport` 和 `leanchecker-paranoid --from-export`。这与上面的公理清单互补，重放使用 Lean 默认内核。

脚本枚举 `A303656lean/` 内所有显式命名的 `theorem` 和 `lemma`，并要求审计清单包含的每个声明都在其中。它读取导出文件，核对目标都有证明体，核对公理集合，再把导出交给检查器。临时文件位于被 Git 忽略的 `.lake/`，重放后自动清理。每个可执行程序限制为 1 小时、7 GiB RSS，资源采样使用 Linux 的 `/proc`。

本次重放选中 1432 个目标，含主定理和实例清单的全部 525 个声明。导出含依赖的 40051 条定理，公理仅有 `propext`、`Classical.choice`、`Quot.sound`。临时导出 340020856 字节，最终一轮导出和检查采样最高 RSS 分别为 4099 MiB 和 459 MiB。检查器返回 `Lean default kernel accepts the solution`。

## 第二轮 · 基准 2b1cd817f893f9400ad3fd704d34d83537c1ccf3

G0 在空的项目缓存中开始。原报告的 Git blob 为 `45a23108a239192c53ba2c81865bb7348fdee2cc`，副本 [REPORT_R1.md](REPORT_R1.md) 相同。当前项目使用 Linux x86_64、Python 3.12.14、Poppler 25.03.0 和表中的同一套 elan、Lean、Lake、Mathlib。上一轮的文献比对基准仍为 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。

本机通过官方 elan-init.sh 的 `--no-modify-path --default-toolchain none` 选项在 `.lake/setup/elan` 安装 elan。从 Lean 官方 GitHub release 取 `lean-4.38.0-rc2-linux.tar.zst`，`zstd -t` 验证后解压，使用 `elan toolchain link leanprover/lean4:v4.38.0-rc2` 指向该发行包。九个依赖均检出清单中的确切 Git SHA，已核对 origin、HEAD 和已跟踪源码。未更新清单。项目根目录中执行 `source .lake/setup/env.sh` 可使用此安装。

`lake exe cache get` 建好客户端后，cache.mathlib.org 返回 CONNECT 403，停止请求。用 `python3 -B code/build_mathlib.py` 分批构建，脚本将每个 Lake 进程组的采样 PSS 限制在 7 GiB，并设 2 小时单批上限。此次 cgroup 上限为 16 GiB。

### G0 独立重建与重放（2026-12-27 UTC）

原项目 188 个库模块和两个入口从空项目缓存构建。15:03 开始，rest-18 期间执行服务断线，19:49 恢复后复用 8647 个 Mathlib 子模块，从余下 102 个 rest-18 目标续跑。31 批最终均以 0 退出，已完成批次采样 PSS 最高 3071 MiB，最长一次成功调用 761 秒。19:51 整库通过，19:52 默认构建完成，19:58 检查和重放全部完成。下表保留添加本轮证明前的结果。

|命令|实测结果，退出码均为 0|
|---|---|
|`lake build`|整库 18481 jobs，项目默认目标 18865 jobs，MathlibSmoke 导入 Mathlib 和 A303656lean|
|`python3 -I -B code/compare.py --check`|400 个 fibres、11816 个 slices 一致|
|`python3 -I -B code/compare_model.py --check`|353 个 counts、1904 个 terms、960 个 summands、120 个 profiles 一致|
|`python3 -B code/audit.py --check`|407 条主陈述，525 个公理列表，525 个全部重算|
|`python3 -I -B code/check_sources.py --core`|700 段文本，161 个 PDF 摘录，121 个实例，323 个 F1–F7 声明在无 F8 环境通过|
|`python3 -I -B code/replay.py`|1432 个证明体，传递闭包 40051 条定理，340020856 字节。公理仅 Classical.choice、Quot.sound、propext|

`leanexport` 11.6 秒，采样 RSS 峰值 4037 MiB。`leanchecker-paranoid --from-export` 45.9 秒，采样峰值 460 MiB，输出 `Lean default kernel accepts the solution`。

## 本轮新增检查

G1 使用同一锁文件和同一个 Lake 项目。新增的检查只用 Python 标准库和项目中的 Lean 声明。运行 `python3 -I -B code/ps_sample.py --check` 重算 664578 个乘法阶和表中有限子和。开发时运行 `python3 -B code/audit.py --incremental`，仅复用由同一锁文件、检查器、导入图及二进制指纹标识的输出。最终的 `--check` 仍复算全部输出。

G2 运行 `python3 -I -B code/window_sample.py --check`。由 `code/WindowEval.lean` 输出原始 r₂ 和 domain 数据，与 Python 枚举有序带符号整数对的结果交叉核对。误差表和 9 组闭窗口结果存于 [window-output.md](code/window-output.md)。G1、G2 分别在新增模块之后通过 18887、18901 jobs 的默认目标构建，均开启 `--wfail`。

G3 的四段平移相关样本由 `python3 -I -B code/chamizo_sample.py --check` 复核。固定 1≤m≤1024 和 21 个整数上端，另对 4≤X≤256 全部满足内层范围的平移对做闭窗口比较。该脚本不使用任何未证输入。

G3b 的等范数和碰撞例子在 [TieExample.lean](A303656lean/TieExample.lean) 用内核化简及已证估计检查。默认目标 `lake --wfail build` 18917 jobs 通过，`audit.py --incremental` 覆盖 600 条声明，`check_sources.py --core` 继续单独导入并检查 323 项。

G3d 直接导入锁定版本的 `Mathlib.NumberTheory.ZetaValues`，用 `hasSum_zeta_two` 筛出有限乘积下界。G3e 的 [Box64](A303656lean/Box64.lean) 先证明窗口所需的所有坐标绝对值至多 11，再用 `decide +kernel` 数出 65 项。它位于默认构建和 replay 的覆盖范围内。算得交叉和 208、两条平方和之和 3840。

G4 的完整目标 `lake --wfail build` 为 18959 jobs。可在 `import A303656lean.DensityZero` 后直接运行 `#print axioms AC.Limit.density_zero`、`#print axioms AC.Limit.density_zero_of_NoCover` 和 `#print axioms AC.Limit.density_zero_of_LP`。这三个输出都为 `[propext, Classical.choice, Quot.sound]`。命题参数保留在定理签名中。

G5a、G5b 的有界参数与筛法均无额外依赖。默认目标 18975 jobs。模 4 的六个素数和实际筛选的五个下标由 [SieveExample](A303656lean/SieveExample.lean) 在内核中检查。使用的是锁定的 Mathlib 的 Möbius 反演、有限和、因子分解等引理。

G5c 用 `python3 -I -B code/sieve_sample.py --check` 核对 [筛权、等差数列与弱计数界](code/sieve-output.md)。Python 标准库，p≤10⁶。默认目标 18981 jobs。Lean 的具体小例子 [OrderExample.lean](A303656lean/OrderExample.lean) 在 x=17 时枚举完整集合，涵盖两段和高次幂截断。

G5d 的 [MathlibSmoke](MathlibSmoke.lean) 在原检查后增加 13 个类型约束，包含三个完整终定理的签名。运行 `lake --wfail build` 时，Lean 必须在同时导入完整 Mathlib 和项目根的环境中接受这些类型。F1–F7 的独立导入检查另排除六个新增的解析命题定义，原入口、原检查和全部 407 项旧审计记录保留。

## 第二轮 · 最终复核

### 从已提交源码独立重建

以 `098a842ec8c223c6f9b6f6da43df09bbdfc608f6` 为程序版本。在本目录的 `.lake/` 下新建空项目，逐文件比较 Git 对象。只复制 250 个库模块、两个入口与三份配置文件。先确认清单中 9 个依赖的 HEAD 与锁值一致，已跟踪源码无改动。只复用已构建的 `.lake/packages`，不复制项目构建目录。清除 `LEAN_PATH`，核对新项目搜索路径不含原项目的 `.lake/build`，随后运行

```sh
LEAN_NUM_THREADS=2 lake --no-cache --fail-fast --wfail build
```

输出 `Build completed successfully (18989 jobs).` 用时 144.7 秒，进程组每 3 秒采样一次的 PSS 峰值 1935 MiB。新项目中 252 个 Lean 源文件均有对应模块产物。按相对路径和 SHA-256 逐个比对两次构建，全部 252 份 `.olean`、252 份 `.olean.private`、252 份 `.olean.server` 和 252 份 `.ilean` 各自字节相同。原工作树的 `lake --no-cache --rehash --no-build --wfail build` 返回 `All targets up-to-date (18989 jobs).`

原有 407 项 `code/theorems.json` 的解析结果与基线相同，新增 143 项全部是 F8。第一轮的 188 个库模块未改动。两个入口只追加导入和带类型的检查。第一轮报告副本与基准 `REPORT.md` 的 Git 对象都是 `45a23108a239192c53ba2c81865bb7348fdee2cc`。

### 直接核对终定理的数学陈述

`lake env lean code/FinalCheck.lean` 在单独导入 [AlmostAll](A303656lean/AlmostAll.lean) 后运行 10 次 `#check (show ... from ...)`。包括乘法阶计数、引理 8、展开的 A2 和 POS ↔ LP、两个矩、V、NoCover 版本、统一相关误差版本与含全部三个前提的终定理。最后一次检查直接展开四段估计的区间、主项、余项、旧段及新段的阈值、例外整数的谓词、前缀和分母。这里对整个例外谓词使用与 `countOn` 相同的 `Classical.propDecidable`，使筛选项按定义相等。该文件只检查类型，没有增加定理或输入。10 项均通过。

### 完整检查结果（2026-12-27 UTC）

主工程按 [复现命令](REPORT.md#复现命令) 执行。Lean 库的最后一次更改在 `098a842ec`。[展开类型检查](code/FinalCheck.lean) 在 `c89013655` 增加，只用 `#check`，不产生新证明体。该文件又通过了源码禁用项扫描。

|检查|结果，退出码均为 0|
|---|---|
|`compare.py --check`|400 个 fibres，11816 个 slices|
|`compare_model.py --check`|353 个 counts，1904 个 terms，960 个 summands，120 个完整 profiles|
|`ps_sample.py --check`|664578 个阶，PS 界与 10 组有限尾和|
|`window_sample.py --check`|有序带符号表示、实际 domain、9 组闭窗口和 9 个模数|
|`chamizo_sample.py --check`|21504 组分段样本，15851 对实际平移|
|`sieve_sample.py --check`|三组有理筛权、素数幂等差数列、78497 个阶|
|`audit.py --check`|550 条主陈述，715 份公理列表，715 份全部重算，598.167 秒|
|`check_sources.py --core`|12 份文本来源的 908 段引用，2 份 PDF 的 332 段逐页摘录，168 个不同实例，323 个 F1–F7 声明通过隔离测试|
|`replay.py`|1812 个具名项目证明体，传递闭包中共有 48896 条定理，导出临时文件 445197688 字节|

重放覆盖全部 715 个已审计名称。唯一出现的公理为 `propext`、`Classical.choice` 和 `Quot.sound`。`leanexport` 耗时 19.8 秒，采样峰值 RSS 4214 MiB。`leanchecker-paranoid --from-export` 耗时 90.0 秒，采样峰值 1405 MiB。最终输出为 `Lean default kernel accepts the solution`。这项检查核实的是给定前提下的证明，不会使引用的全称估计或数值条件自动成立。
