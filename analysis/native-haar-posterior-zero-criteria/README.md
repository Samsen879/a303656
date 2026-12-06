# Exact zero-event diagnostics for the shared native Haar profile

This uses the uniform local L² convergence in [#1196](https://github.com/Samsen879/a303656/pull/1196). Conditional Haar posterior is distinct from an integer sampling law. Both equivalences are qualitative; neither proves the small-ball condition or excludes finite extinction.

**共享 Haar 模型的 \(R_\infty>0\) a.s. 仍未证明，也没有找到原生正概率归零反例。** 本轮把缺口化成两个等价、可检验的条件。逐行标准是「无有限灭绝，且未加权后验碰撞预算有限」。小球标准是「真实归一化存活量在无穷多个二进截止跨过 \(Y^{-1/3}\)」。两者都保留真实共享指数。

### 低模覆盖与 224 ppm 的范围

模 216 的每个切片都有可用相位。可用相位数 \(11,13,18,20,27\) 分别出现在 \(72,36,36,36,36\) 个切片。惯性行上 \(9\) 和 \(5^{18}\) 的阶均为奇数，所以细分指数的二进坐标保留全部惯性行与五行种子的读取。在需要修正的 \(0,4\bmod8\) 残数上，固定第二指数的二进坐标，令第一指数遍历模 8，恰有一个提升分别使残数为 \(8,4\bmod64\)。这种细分至少保留 \(1/8\) 的相位质量。

上述两个模 64 残数的归一化二进平方和密度在每个深度 \(k\ge6\) 都等于 2。两个坐标必须为偶数。除以 4 后，残数分别进入 \(2,1\bmod8\)，直接数奇平方根即得密度 2，提升回原深度保持该密度。模 27 的门同时保持，因为 \(5^{18}=1\bmod27\)，而 \(3\) 的幂在该处使用最终稳定值。

五个种子行的实际阶对为 \((3,1),(9,1),(15,1),(5,5),(35,5)\)。固定任一坐标并数另一个坐标，每行拒绝质量至多为两个逆阶的较小值。并集界因此给出**任意种子目标、任意相位**的种子存活质量至少为 \(82/315\)。这解决的是低模和起始种子的覆盖。#1174 的 **224.883859964835 ppm**，以及后续两桶重放的 **224.883775765992 ppm**，是原整数转移下的总体渐近上界；它们没有把某个选定种子的 Haar 零概率压到零。 [#367 选择器与整数上界](https://github.com/Samsen879/a303656/pull/367) · [#1174 的 224 ppm 证书](https://github.com/Samsen879/a303656/pull/1174)

### 精确零事件标准

固定种子和胜出相位。对每个新增素数 \(p\)，在它的目标揭示前，记 \(w_{p,t}\) 为**当前实际活指数后验**在读取值 \(t\) 上的质量。只要尚未灭绝，归一化质量乘子是
\[
W_p=\frac{1-w_{p,N_p}}{1-1/p}.
\]
灭绝后约定 \(W_p=1\)。设
\[
\eta_p
=E[(W_p-1)^2\mid\mathcal F_{p-}]
=\frac{p}{(p-1)^2}
 \left(\sum_{t\bmod p}w_{p,t}^2-\frac1p\right)
\]
在灭绝后取零。则几乎处处有
\[
\boxed{\quad
R_\infty>0
\iff
\bigl(W_p>0\ \text{对每个 }p\bigr)
\ \text{且}\ 
\sum_p\eta_p<\infty .
\quad}
\]

证明分两向。令 \(h_p=1-E(\sqrt{W_p}\mid\mathcal F_{p-})\)。因 \(0\le W_p\le7/6\) 且条件均值为 1，
\[
2h_p=E[(\sqrt{W_p}-1)^2\mid\mathcal F_{p-}]
\asymp \eta_p .
\]
将 \(\sqrt{R_Y}\) 除以 \(\prod_{p\le Y}(1-h_p)\) 得到非负鞅，有有限的几乎处处极限。若 \(\sum\eta_p=\infty\)，分母乘积趋零，于是 \(R_\infty=0\)。反过来，在 \(\sum\eta_p<\infty\) 的路径上，按累计可预测方差截停，可得 \(\sum(W_p-1)\) 收敛且 \(\sum(W_p-1)^2<\infty\)。在没有有限零乘子的条件下，对最终接近 1 的乘子展开 \(\log W_p\)，可知乘积极限严格正。

由此可精确指出 \(L^2\) 证明剩下的缺口。它控制的是
\[
E\sum_p R_{p-}^2\eta_p=E R_\infty^2-1,
\]
而判定正性需要**未加权**的 \(\sum_p\eta_p\)。有限灭绝则要求某次真实后验集中于单一读取值，并读中该值。任何这样的可达有限分支都有正 Haar 概率，足以构成反例。本轮没有认证到这种分支。

### 更便于检验的小球等价式

令 \(\delta_Y=\prod_{p\le Y}(1-1/p)\)，乘积仅取纳入模型的行。固定一条活的前缀后，原指数空间中的存活事件质量是
\[
s_Y=s\,\delta_Y R_Y.
\]
把上一轮的二地址尾证明用于这个**真实前缀事件**。联合碰撞的阶界只需将条件密度上限换成 \(1/s_Y\)，其余推导保持成立。因此相对尾方差和条件零事件满足
\[
\Pr(R_\infty=0\mid\mathcal F_Y)
\le E\!\left[\left(\frac{R_\infty}{R_Y}-1\right)^2
                 \,\middle|\,\mathcal F_Y\right]
\ll \frac{(1+\log Y)^{16/3}}{s\sqrt Y\,R_Y}
\quad(R_Y>0).
\]
这里用了 \(\delta_Y^{-1}\ll(1+\log Y)^{7/3}\)。条件零概率几乎处处收敛到零事件的指示，所以对任意固定 \(0<\beta<1/2\)，
\[
\boxed{\quad
\{R_\infty>0\}
=\{R_{2^j}\ge2^{-\beta j}\ \text{发生无穷多次}\}
\quad\text{a.s.}
\quad}
\]
正极限自动满足右侧。在零极限上，若右侧发生无穷多次，条件零概率会沿该子序列趋零，与它趋于 1 矛盾。**因此证明原选择器下的真实指数后验几乎处处反复跨过 \(Y^{-1/3}\)，就足够了。** 低模覆盖、种子质量下界以及现有 \(L^2\) 尾都没有给出这条进入条件。这里停止在该缺口，未作实际整数 Boolean 转移。

### 标准库复验

脚本核对覆盖、实际阶、二进提升和种子 `566731091` 的一条真实五长行路径。有限路径用于校验公式。

The complete [standard-library replay](posterior_zero.py) checks the dyadic phase controls and one native surviving path.

实跑输出：

```text
coverage [(11, 72), (13, 36), (18, 36), (20, 36), (27, 36)] 114
seed mass floor 82/315
dyadic eligible checks 230400
43 9387 9261 62731364
127 9261 9155 8597651
211 9155 9116 795211
631 9116 9104 100437
883 9104 9104 2593280
budget, R 74817946 1008328078562
```
