# A303656 审计续跑 · 第三轮

## #345 平面账本

本轮在 q8_ninth.py 中触及墙钟上限，已经完成下表七个阶段。完整的 121 行账本仍沿用发布版的固定 SHA。带符号的 q=4 第十一层和跨图拼接尚未到达。首次未完成及后续阶段依次为 `q8_ninth.py, q8_tenth.py, q4-eleventh, cross-chart-ledger, index1-controls`。

阶段调用保留固定源码的数学运算、既有内部钩子与全部断言，在顶层插入计时边界。载入前核对 18 个输入对象的 Git blob。进程退出 `124`，`wall=660.009 user=240.296 sys=0.150`。预算为 540 CPU 秒与 660 墙钟秒。#217 的 `final_cpp_canonical.json` 用于选取原种子，仍是字节固定的上游输入，其目录生成过程在本次复验范围之外。首轮与第二轮的 #693、#354 已完成结果仍由各自原回执支撑。

| 完成阶段 | 墙钟秒 | CPU 秒 |
|---|---:|---:|
| original-depth-5-and-6 | 101.263 | 29.636 |
| bridge.py | 18.556 | 5.437 |
| close_remaining.py | 100.573 | 28.736 |
| slice_transition.py | 99.844 | 27.891 |
| eighth_transition.py | 67.713 | 29.740 |
| native_transition.py | 80.648 | 35.532 |
| q4_tenth.py | 130.085 | 57.214 |

本轮在固定源上使用带计时边界的本地顶层运行器，墙钟上限 660 秒；本发布只附阶段回执和算术对照。阶段逐条记录在 `345/replay/stages.jsonl`。固定源码对应关系与机器验证结果见 `source-map.json` 和 `manifest.json`。 [#345 固定证书](https://github.com/Samsen879/a303656/blob/ec9f9f22838c46022cca6ce7fab209d5952a445a/analysis/r12_index76_literal_first_failure/README.md)

## 新范围变化

- **Boolean 目标核。** #790 的式 (4) 曾提出充分条件 `Σ|K_X|² = o(X M_X⁴/L^(3/2))`。#792 对每个固定 `Q` 取遗漏的惯性素数 ℓ，得到 `Σ|K_X|² ≳ℓ X M_X⁴/L`，故这个固定模假设已被否证。原文还给出增长模的必要条件。在 Q≤X^(1/2) 时，欲满足该小 o 界，最终必须纳入所有 7≤ℓ≤L^(1/40) 的惯性素数。结论沿用实际切换带 X^(2/3)<p≤X^(3/4)。核保留完整实际窗中的中心化项，包括 `u≤0` 行。独立算出 `ρ₇=5/27`、测试矩因子 `−8/1323`，以及归一化真实 Boolean 投影贡献 `K_LR²(1/√3−1/2)/3969`。该贡献是选定投影的主项，尚未控制相消后的全残余。#794 把障碍推到每个固定的遗漏素数平方自由导子，任意固定交互阶截断仍留下同尺度范数障碍。共享指数的 `d=7·19` 能量是独立边际积的 `12303/200` 倍，已另算。固定面板按先取窗口极限的顺序记账，#553 的 π/2 比值缺口仍开放。 [#790 固定原文](https://github.com/Samsen879/a303656/blob/1d8c37787b75439d50004eb399ffbb46aec6ff05/analysis/boolean-mid-prime-target-kernel/README.md) · [#792 固定原文](https://github.com/Samsen879/a303656/blob/94ad50fe622390a783fe3c0c47fa6c35f33ca0a4/analysis/boolean-mid-prime-omitted-prime-projection/README.md) · [#794 固定原文](https://github.com/Samsen879/a303656/blob/7bdeb5acec76c6d2ab1c3e18aa2e168e62bfbc11/analysis/boolean-mid-prime-all-fixed-mixed-conductors/README.md) · [Balog–Wooley 的单位进程估计，引理 2.1](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf#page=4)
- **三标签真实高度。** #793 把 #788 的选定规则相位扩展到相同短窗 `|s|≤T/√δ` 下的全部八个 5-adic 相位。范围是 `H<n≤2H`、`g=5^ν | p`、`0<|p|≤2√δ` 的候选整数对 `(s,k)`。六个二次相位为 `O(g^(1/3))`，两个三次相位在短实区间剪裁后合计 `O(g^(33/100))`，因此全八相位合计 `O(g^(1/3))`。五个 `k≡0` 相位用 `z=k/625`，有效精度是 `ν−4`。三次计数的主指数比较恰在临界等号，严格实界使用深度中的 `+5` 和取整。已用截断多项式穷举独立核对八个系数行，并通过原两组模幂对照。该界在加六处物理读数之前成立，给出候选计数上界。普通高度三真范数见证仍开放。#788 的选定规则相位另有整个真实高度窗的 `O(g^(7/18)+(log g)g^(1/3))` 计数。#788 在固定 `p=46g` 时另有读数与因子门给出的 `|q−46g|≥32,599,088`。 [#788 固定原文](https://github.com/Samsen879/a303656/blob/ef36010563602c700a1837b3ea691c1c38037287/analysis/marked-triple-single-depth-determinant/single_depth_determinant.md) · [#793 固定原文](https://github.com/Samsen879/a303656/blob/19b2b3787c92f6e3585fc74d2d2a85c93271ee3e/analysis/marked-triple-eight-phase-determinant/README.md)
- **Pell-29 移动斜率。** 在较新的受保护进程，#789 最深 47 盘内每个固定斜率通过 47-adic 平方测试的自然密度为 `1/96`。#791 合并 223 后，两盘的固定斜率联合局部密度均为 `223/43008`。在 `a=N/1820²`、`0<N<1800·1820²` 的指定类中，恰有两个分子，各有真实指数通过 47 和 223。59 在全进程给定常非平方余数 37、23，排除这两条整数图。固定斜率的局部密度并未覆盖逐指数选择的斜率，其他参数类与受保护的整数 `+13` 仍开放。 [#789 固定原文](https://github.com/Samsen879/a303656/blob/954408349d219eb5a7072b12f2ee1e9c612b57e8/analysis/pell29-moving13-depth47/README.md) · [#791 固定原文](https://github.com/Samsen879/a303656/blob/3622d3783ed597ed450bf432796bbf93b114674d/analysis/pell29-moving13-joint47-223/README.md)

七个固定头的原脚本均退出 0。另写的算术交叉检查核对 #792 的系数、#794 的混合能量、#793 的八相位系数及剪裁指数、#791 的 CRT 分子唯一性。运行记录与各源码 blob 见清单。#367 的例外比例上界无更新。
