# Exact exclusion union for the frozen H91 integer window and finite prime panel

同一窗口 \(0\le k<10^{12}\)、同一 \(65{,}000\) 惰性素数面板，**被排除的整数恰有 \(119394004187\) 个**。两条计算独立核对了四阶矩 \(S_4=6797767\)。只使用前四阶矩与可证上限 \(t(k)\le8\)，最优整数矩界已经把排除数收紧到
\[
[119393876988,\ 119397275863].
\]
再保留四重根地址覆盖中的实际重数，就得到上面的精确计数。 [冻结 H91 评价器](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## 两条四阶证书

令 \(U_i(k)\) 是第 \(i\) 个组件的障碍指标，\(t(k)=\sum_i U_i(k)\)，\(S_j=\sum_k\binom{t(k)}j\)。

**带符号计算。** 按组件顺序展开。若前两个因子的 CRT 圆柱在窗口中只落到一个整数 \(k\)，其余两因子的贡献就是 \(\binom{\sum_{\ell>j}U_\ell(k)}2\)。若合并第三个因子后成为单点，剩余贡献是 \(\sum_{\ell>j}U_\ell(k)\)。只有仍含多个整数的三重圆柱需要继续做第四次 CRT。实际合并了 10,975 个两项单点和 377,551 个三项单点，余下 1,184,337 个多点三项。这条计算独立得到 \(S_4=6797767\)。

**正根地址覆盖。** \(U_i(k)=1\) 必须至少命中该组件的一个实际根地址 \(s\bmod T_p\)。故 \(t(k)\ge4\) 的整数都被四个不同组件的正根地址交集覆盖。无需枚举带符号高位项的四重笛卡儿积。用两对 CRT 合并枚举这个覆盖，共产生 6,809,847 次整数出现，去重后为 6,308,807 个整数。再用已认证的奇赋值圆柱逐点读 \(t(k)\)，得到全部高重数：

| \(t\) | 4 | 5 | 6 | 7 | 8 |
|---:|---:|---:|---:|---:|---:|
| 整数个数 | 6,180,347 | 118,039 | 1,759 | 22 | 1 |

覆盖外 \(t\le3\)，因此这同时证明了 \(t\) 的确切最大值为 8。唯一达到最大值的是 \(k=648098657296\)。我另用原 Pell 评价器核对了八个不同组件。在其中各有一个行列式赋值为一的素数，分别是 \(823,45307,3547,6163,15139,23059,53359,62639\)。

高重数表给出 \(S_4=6797767\)，也给出三阶容斥多计的精确修正
\[
\sum_{t\ge4}\binom{t-1}{3}N_t=6670568.
\]
从上一轮的三阶上界 \(119400674755\) 减去该修正，得到精确排除数。

## 只用矩与上限时，界还能有多紧

四阶 Bonferroni 下界是 \(119393876988\)。因为 \(4\le t\le8\) 时
\[
\binom{t-1}{3}=\frac4t\binom t4,
\]
上界可从三阶和中至少扣除 \(S_4/2\)。整数性还能多扣八个整数。具体地，令修正量为 \(D\)。在 \(t=4,\ldots,8\)，每项对 \(S_4\) 的贡献为 \(1,5,15,35,70\)，对 \(2D-S_4\) 的贡献为 \(1,3,5,5,0\)。本次 \(S_4\equiv67\bmod70\)，在这个剩余类上最小非负费用为 17，由两个 \(t=4\)、两个 \(t=6\) 和一个 \(t=7\) 实现。因此 \(D\ge3398892\)。

这两个矩界都是可达的。将下列两行分别作为 \(N_4,\ldots,N_8\)，再用 \(S_3,S_2,S_1,S_0\) 三角回代，低重数均为非负整数：

| 矩证书 | \(N_4\) | \(N_5\) | \(N_6\) | \(N_7\) | \(N_8\) |
|---|---:|---:|---:|---:|---:|
| 下界 | 6797767 | 0 | 0 | 0 | 0 |
| 上界 | 2 | 0 | 2 | 1 | 97110 |

因此，要比该区间更紧，确实需要四阶矩及上限之外的信息。正根地址覆盖提供了这些信息。

## 分开复验

下面两段可分别接在上一轮组件复验之后运行。共同输入为 `components, rows, roots_log, H, join, count, mul, digest`。脚本首先固定原根地址和组件账本；评价器仍是[冻结提交 `97e5359…`](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane) 中的 `verify.py`。

带符号四阶计算仅需标准库：


## Reproduce both routes

Place `components.py` from [#1466](https://github.com/Samsen879/a303656/blob/9959032c076ba07d869c5467e8a0f8cfc20c8b8c/analysis/h91-component-third-moment-exclusion-window/components.py), and `moments.py` plus `verify.py` from [#1463](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window), beside these scripts. Run `python -I -B fourth.py` and `python -I -B cover.py` (NumPy only for the latter). Both root replays passed. The count applies only to these actual primes and this finite window.
