# Bound the Haar martingale tail in actual activation order

在原目标律下，越过 \(Y^{-\beta}\) 门槛的风险可以定量控制。对每个 \(0<\beta<1/2\)，若路径在截止 \(Y\) 回到 \(F_Y\ge Y^{-\beta}\)，则此后任何时候再跌到当前质量一半的条件概率至多
\[
O\!\left(Y^{\beta-1/2}\frac{\log\log(3Y)}{\sqrt{\log Y}}\right).
\]
这对实际释放次序成立，包括 \(p\le Y\) 但尚未释放的行。反过来，零极限路径在原目标律下满足更强的**最终低质量结论**
\[
F_Y=o\!\left(\frac{\log\log(3Y)}{\sqrt{Y\log Y}}\right).
\]
所以它在任何固定 \(\beta<1/2\) 的门槛下最终一直停留。尚不能排除这种路径。

### 真实释放次序的条件尾

沿用种子 `566731091`、相位 \((0,5)\)、父纤维 \(u=315i,\ v=5j\)。固定任一正活质量的有限目标前缀，记其质量为 \(s_0\)。其后目标余数在原律 \(\mathbb P\) 下独立均匀，指数始终共享。令 \(F_Y\) 为完整活质量除以 \(s_0\) 及已揭示行的因子 \(\prod(1-1/p)\)。同激活点的行采用任一固定次序，\(\mathcal F_Y\) 含该点的全部行。

写 \(Y(p)\) 为实际激活点，\(\Delta_p\) 为 \(p\) 揭示前的归一化因子乘积，\(D_p=\max(\operatorname{ord}_p3^{630},\operatorname{ord}_p5^{90})\)。定义确定性尾
\[
T(Y)=\frac1{s_0}\sum_{Y(p)>Y}\frac{p}{(p-1)^2\Delta_pD_p}.
\]
给定旧历史，真实后验的命中概率满足
\[
\max_t w_p(t)\le\frac1{s_0\Delta_p F_{p-}D_p}.
\]
这是未筛盒中较长轴的单射上界，再除以真实旧活质量。由 \(w_p(N_p)\) 的条件均值为 \(1/p\) 及 \(\sum_t w_p(t)^2\le\max_t w_p(t)\)，得
\[
\mathbb E[(F_p-F_{p-})^2\mid\mathcal F_{p-}]
\le \frac{pF_{p-}}{s_0(p-1)^2\Delta_pD_p}.
\]
旧质量为零时该步增量也为零。鞅差正交性和 \(\mathbb E[F_{p-}\mid\mathcal F_Y]=F_Y\) 因而给出
\[
\boxed{\mathbb E[(F_\infty-F_Y)^2\mid\mathcal F_Y]\le F_YT(Y).}
\tag{1}
\]

这里尾量确实按**激活点**衰减：
\[
T(Y)\ll_{s_0}\frac{\log\log(3Y)}{\sqrt{Y\log Y}}.
\tag{2}
\]
其算术预算分三部分。

- **\(p>Y\)**。在 \(X<p\le2X\)，\(D_p\le d\) 的行至多 \(O(d^2/\log X)\)，因为这些素数都整除 \(\prod_{j\le d}(3^{630j}-1)\)。在 \(\sqrt X\) 两侧分组得 \(\sum 1/D_p\ll\sqrt X/\log X\)。此外 \(\Delta_p^{-1}\ll\sqrt{\log p}\)。后一界可取 \(s=1+1/\log(p^2)\)，用 \(\zeta(s)/L(s,\chi_4)\) 的 Euler 积控制惯性素数积的平方，再用 \(\sum_{q\le p^2}(\log q)/q\ll\log p\) 把有限积移到 \(s=1\)。这里用到 \(Y(p)\le p^2\)。该部分为 \(O((Y\log Y)^{-1/2})\)。
- **\(p\le Y<Y(p)\)，见证为 \(\ell^{e+1}>Y,\ e\ge2\)**。某条原阶含 \(\ell^e\)，所以 \(D_p\ge\ell^e/315>Y^{2/3}/315\)，且 \(p>\sqrt Y\)。该部分为 \(O(Y^{-2/3}\sqrt{\log Y})\)。
- **余下延迟行由 \(\ell^2>Y\) 见证**。此时 \(p\equiv1\pmod\ell\) 且 \(D_p\ge\ell/315\)。Brun–Titchmarsh 和分部求和给出 \(\sum_{p\le Y,\ p\equiv1(\ell)}1/p\ll (1+\log\log(3Y))/\ell\)。对 \(\ell>\sqrt Y\) 求和，使用 \(\sum_\ell\ell^{-2}\ll1/(\sqrt Y\log Y)\)，再乘 \(\sqrt{\log Y}\) 即得 (2)。 [Montgomery–Vaughan 的 Brun–Titchmarsh 界](https://doi.org/10.1112/S0025579300004708)

这些估计也证明了 \(L^2\) 收敛，故 (1) 的极限取法成立。

### 跌破、恢复和严格正概率

对任何 \(F_Y>0\) 的历史，Doob 不等式及 (1) 给出
\[
\mathbb P\!\left(\inf_{W\ge Y}F_W\le \theta F_Y\mid\mathcal F_Y\right)
\le \frac{T(Y)}{(1-\theta)^2 F_Y},
\qquad 0<\theta<1 .
\]
同样的界适用于有限停止截止，按停止值分解即可。在低质量一侧，非负鞅最大不等式给出
\[
\mathbb P\!\left(\sup_{Y\le W\le 2Y}F_W\ge (2Y)^{-\beta}\mid\mathcal F_Y\right)
\le 2^\beta\varepsilon
\quad\text{若 }F_Y\le\varepsilon Y^{-\beta}.
\]
因此在半个数量级的质量亏损之后，想在下一二进窗内重新达到门槛，有一个线性恢复概率预算。

对终局，条件 Cauchy–Schwarz 给出严格正的下界
\[
\boxed{\mathbb P(F_\infty>0\mid\mathcal F_Y)\ge \frac{F_Y}{F_Y+T(Y)}.}
\]
令 \(r_Y=\mathbb P(F_\infty=0\mid\mathcal F_Y)\)。在零极限事件上 \(r_Y\to1\)，而上式给出 \(F_Y/T(Y)\le (1-r_Y)/r_Y\)；已经灭绝的路径也满足所需结论。结合 (2) 即得到开头的最终低质量结论。

以上概率均在**原目标律**下。按活质量加权的目标律在极限上的密度为 \(F_\infty\)，所以该律自动不给零极限事件质量。当前仍缺少对原律下最终低质量路径的排除，也没有得到正概率完整灭绝的反控。

### 原生增量复验

在 \(199\) 之前的完整面板上固定模 \(11\) 旧目标 \((N_{23},N_{67})=(0,0)\)，其余旧行固定于有活点的目标。其余行读的是分离坐标，不改变此块的相对增量。模 \(11\) 块有 \(100\) 个活格。实际目标 \(141\) 使归一化质量乘 \(9751/9900\)，而目标 \(0\) 不击中，质量乘 \(199/198\)。在原律下逐目标平均，相对增量均值为零，二阶矩为 \(4067/98010000\)。



Replay: `python3 -I -S -B verify.py`. The Brun-Titchmarsh argument for delayed prime digits is essential to the displayed activation-order bound; this is still a fixed-fiber Haar result, not an integer or whole-path positivity theorem.
