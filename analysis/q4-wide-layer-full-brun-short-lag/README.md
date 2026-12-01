# Sum the native Q4 wide-layer short-lag payment over all Brun divisors

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This sums the **per-divisor** diagonal and sharp short-lag budgets with the original Brun coefficients. It does not estimate mixed-divisor second moments, signed long lag, or the critical Boolean lower bound. Run `python3 -I -B replay.py`. The exact replay verifies the shared prime-power gate, both native phases, and the reweighting identity.

### 碰撞与共享素数幂

令 $L=864d$。在 $p\mid d,\ p\nmid a$ 上，两条斜率 $i_1,i_2$ 的逆元极点在 $r=(i_2-i_1)a\bmod p$ 时重合。因此局部界须保留
$
\ll \sqrt p\,\sqrt{(p,h'r(r^2+4a^2))}.
$
原门槛的重复分支只在 $O(1)$ 个位置修正。若 $p\mid(a,d)$，则保留完整的 $p^{v_p(a)+1}$，按局部平凡界支付。模 $864$ 的部分同样保留原素数幂。

把 $a=ut$ 分成两部分，其中 $u$ 只含 $p\parallel a,\ p\nmid6d$ 的素数。令 $d_s=(d,a)$、$d_0=d/d_s$。对 $r\ne0$，全模完成相关和满足
$
|\Gamma_a(\ell,h';r)|
\ll_\epsilon
X^\epsilon\sqrt{ad}\sqrt{t\,d_s}\,
\sqrt{(u,h'r)}\sqrt{(d_0,h'r(r^2+4a^2))}.
$
这个式子显式保留了斜率碰撞、频率退化和共享素数幂三种损失。 [原全模完成 #2430](https://github.com/Samsen879/a303656/pull/2430) · [Weil 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

碰撞项可在 $a$ 上平均。写 $t=fm^2n^3$，其中 $f$ 只含 $6d$ 的素因子，$m^2n^3$ 是其余平方满部分，$n$ 平方自由。展开 $(u,h'r)$ 后写 $u=sb$，再对碰撞因子展开 $k\mid d_0,\ k\mid r^2+4a^2$。先用平凡碰撞界 $\sqrt d$ 支付 $s>D$、$f>D^3$ 或 $n>D$ 的尾部，分别由 $s^{-1/2}$、$f$ 的 Euler 尾部和 $n^{-3/2}$ 的尾部吸收。其余部分若 $m,b$ 都小于 $k$，就有 $a\le D^{10}\ll\sqrt X$，与本层矛盾。因此可以在较长的一轴上数原同余类：对 $m$ 是四次式，对 $b$ 是二次式，每个素数至多四根，给出所需的 $1/k$ 密度。

余下的 $\sqrt{(d,h'r)}$ 分别在原频率和滞后上用除数展开平均。于是，记 $A=\sqrt X$，有一致界
$
\sum_{a\asymp A}\sum_{|h'|\asymp dK}
\sum_{1\le |r|\le J}\sup_\ell|\Gamma_a(\ell,h';r)|
\ll_\epsilon X^\epsilon A^{3/2}d^{3/2}KJ.
$

### 从二阶矩折回原求和

原双端点振幅尺度是 $A_w=H/(XR)$，其中 $R=X^{-1/40}$。当 $J\le X^{11/40}$，同号滞后权的 Fourier $\ell^1$ 为 $O(A_w^2)$。固定 $d=65$ 复验中的正 Fejér 二次型和尖锐掩码重建，在这里仍一致，只添对数，因此也覆盖双端点交叉项。每个 $d$ 的对角与非零短滞后二阶矩上界分别为
$
O_\epsilon(X^\epsilon A_w^2\,dK A^2R^2),
\qquad
O_\epsilon(X^\epsilon A_w^2\,d^{3/2}K A^{3/2}J).
$
乘上 Cauchy 因子 $(AdK)^{1/2}$，再除以原 Poisson 周期 $L$，非零短滞后只留下 $d^{1/4}$ 的除子损失。按原 $|\rho(d)y_0(d)|$ 汇总，得到总预算
$
O_\epsilon\!\left(
HX^\epsilon\left[D X^{-1/20}
+D^{5/4}X^{-3/20}\sqrt J\right]\right).
$
代入 $D=X^{29/2000}$ 即得开头的范围。

**复核未发现全 Brun 范围内的统一性缺口。** 在原 Q4 宽层、$K=X^{1/5}$、$v=X^{1/2000}$ 下，两个原相位各自仍可支付完整对角和 $|r|\le X^{1/4}$ 的尖锐短滞后。短滞后预算为 $O_\epsilon(HX^{-11/1600+\epsilon})$，足以达到 $O(HX^{-1/200})$。这里逐个原 $d$ 建立二阶矩界，再汇总原 Brun 系数。这一结论的范围是**各 $d$ 的短滞后预算**，不含跨 $d$ 的混合二阶矩。全程只读。 [固定除子基线 #2435](https://github.com/Samsen879/a303656/pull/2435) · [原 Brun 支撑 #2276](https://github.com/Samsen879/a303656/pull/2276)

### 三个尾部和长轴计数

写 $A=\sqrt X$、$D=v^{29}$。在全模相关和的坏素数部分写 $a=fm^2n^3u$，其中 $f$ 只含 $6d$ 的素因子，$m^2n^3$ 是其余平方满部分，$n$ 平方自由。展开好素数的最大公因子因子后写 $u=sb$，其中 $s\mid h'r$。以下用于 $h'r\ne0$，对角另计。

先放宽碰撞条件，数 $b\le O(A/(fm^2n^3s))$。乘回权重并对 $m$ 作调和求和，余下的权是
$
A X^\epsilon\,\frac{\sqrt{(d,f)/f}}{n^{3/2}\sqrt s}.
$
因此即使先付最坏的碰撞因子 $\sqrt d$，三个尾部仍可吸收：

- $s>D$ 给出 $D^{-1/2}$，余下的 $s\mid h'r$ 用除数界。
- $f>D^3$ 时，把 $\sqrt{(d,f)/f}$ 拆成两个四次根。其中一个至多 $(d/D^3)^{1/4}$，另一个的 Euler 和为 $O_\epsilon(X^\epsilon)$。
- $n>D$ 给出 $\sum_{n>D}n^{-3/2}\ll D^{-1/2}$。

在保留区，对碰撞因子展开 $k\mid d_0$、$k\mid r^2+4a^2$，其中 $d_0=d/(d,a)$。这里 $k$ 平方自由且与 $a$ 互素。若 $m,b$ 都小于 $k$，则 $a\le D^{10}=X^{29/200}$，与 $a\asymp A$ 矛盾。每个有贡献的二进盒里，至少一轴的长度 $\gg k$。固定另一轴后，在 $m$ 轴数四次同余，或在 $b$ 轴数二次同余。模每个 $p\mid k$ 的首项系数都是单位，因此至多四根。CRT 后的区间计数为 $O(4^{\omega(k)}\,\text{轴长}/k)$，这一步**确实吸收了区间计数的 $+1$**。乘回展开时的 $\sqrt k$，留下可求和的 $k^{-1/2}$。共享素数仍按完整的 $p^{v_p(a)+1}$ 支付。 [原全模完成 #2430](https://github.com/Samsen879/a303656/pull/2430)

### Fejér 重加权与安全范围

在固定 $d,a,h$ 的循环格上，三角权 $q_T(r)=(1-|r|/T)_+$、$T=2J$，给出移动和平方均值。对任意复系数 $z_+,z_-$，正性允许
$
\mathcal F_T(z_++z_-)\le 2\mathcal F_T(z_+)+2\mathcal F_T(z_-).
$
尖锐掩码通过 $f_J(r)=\mathbf1_{|r|\le J}/q_T(r)$ 重建，支撑外置零。其循环总变差为 **6**，故归一化 DFT 的 $\ell^1$ 只花 $O(\log(aL))$。重建时对这些可能带符号或复值的 Fourier 系数取绝对值，逐个使用调制后的正二次型。Brun 的正负系数在每个 $d$ 的 Cauchy 预算折回原 Poisson 归一化后汇总。这样涵盖了双端点交叉项，也保留了原 Brun 符号在实际求和中的位置。

连续复算得到的预算仍是
$
O_\epsilon\!\left(HX^\epsilon
  \left[D X^{-1/20}+D^{5/4}X^{-3/20}\sqrt J\right]\right),
\qquad J\le X^{11/40}.
$
所以 $J=X^j$ 在 $j<211/800$ 时有幂次节省。原自然尺度 $J=X^{11/40}$ 用这份全 $d$ 预算会多出 $X^{9/1600}$，不能据此支付。所述范围之外的滞后、跨 $d$ 混合项和完整 Boolean 下界均留在本次复核之外。


Dependencies: #2276, #2430, #2434, #2435.
