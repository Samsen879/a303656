**在原生分裂／惯性伴随素数对的有符号差中，高轴素性的完整 Vaughan 第一型项为 \(O_A((\log X)^{-A})\)，对任意固定 \(A>0\) 成立。** 这里 \(\ell,r,q\) 始终是真素数，两个商用真实 \(b(m)b(a)\)，并保留 \(g=1\) 和实际窗口。因而这项有符号差可以归约到一个明确的第二型和。它的符号仍未确定。

### 精确的有符号量

沿用 #553 的两个定向标签块、切片 \(4\bmod216\)、空掩码及上一轮的紧因子盒。写
\[
qa\ell r=mp+h,\qquad h=(t-s)/4,\qquad L=\log X.
\]
两枚大素数满足 \(r>\ell>Y\ge X^{5/12}\)，而 \(m\ll X^{1/3}\)。实际支撑和 \(b(a)=1\) 强制 \(\ell r\equiv1\bmod4\)，故用 \(\chi_4(\ell)\) 作符号，恰好是分裂伴随计数减去惯性校正计数。 [#553 的原支撑和标签归一化](https://github.com/Samsen879/a303656/pull/553/files)

将高轴素性及其对数硬权写成 \(\Lambda(P)/L\)，其中 \(P=(qa\ell r-h)/m\) 是落在原高带的正整数。高次素数幂的额外项为 \(o(L^{-A})\)：高带中这些幂的倒数和为 \(X^{-1/3+o(1)}\)，逐目标的因子分解重数至多 \(X^{o(1)}\)。设 \(U_0=X^{1/80}\)，定义第一型权
\[
T_{\rm I}(P)=
\sum_{\substack{d\mid P\\d\le U_0}}\mu(d)\log(P/d)
-\!\!\sum_{\substack{de\mid P\\d,e\le U_0}}\mu(d)\Lambda(e).
\]
**定理是**：在上述真实有符号和中，以 \(T_{\rm I}(P)/L\) 代替高轴权，所得原归一化值为 \(O_A(L^{-A})\)。每个除子分支的长度至多 \(X^{1/40}\)。 [Vaughan 的素数和分解方法](https://doi.org/10.4064/aa-37-1-111-115)

### 为什么移动模数可以聚合

固定实际 \(q,a,t,s\)，对 \(m,\ell,r\) 分别取二进区间，尺度记为 \(M,U,V\)。忽略 \(q\mid h\) 的原余量共根例外只花 \(O(LX^{-1/10})\)；其余命中满足 \((m,qa)=1\)。对一个第一型除子 \(d\)，令 \(g=\gcd(d,qa)\)。若 \(g\nmid h\)，分支为空；否则写 \(d=ge\)，要求
\[
(qa/g)\ell r\equiv h/g\pmod{me}.
\]
这里 \((qa/g,me)=1\)，且 \(q\nmid h\) 使 \(g\mid a\)。原目标支撑与空掩码则是 \(qa\ell r\) 的固定低模条件。合并后，\(\ell r\) 读模 \(N=\operatorname{lcm}(me,D_0)\) 的有限个类，其中 \(D_0\) 固定。由于
\[
N\ll X^{43/120}<\min(\ell,r),
\]
所有非单位类都是空的，诱导字符读 \(\ell,r\) 时也不会因额外素因子而改值。

对一个完整的 \((\ell,r)\) 小矩形，字符展开把素数和分成
\[
\sum_{\ell}\chi_4(\ell)\chi(\ell),
\qquad
\sum_r\chi(r),
\]
可附加原推导中的对数权。聚合所有 \(m,e\) 后，本原导子 \(c\) 的系数绝对和满足
\[
\sum_{\substack{m\asymp M,\ e\le X^{1/40}\\
                 c\mid\operatorname{lcm}(me,D_0)}}
\frac{\tau(e)^K L^K}{\varphi(\operatorname{lcm}(me,D_0))}
\ll_K \frac{L^{O_K(1)}\tau(c)^{O_K(1)}}{c}.
\]
这是把 \(c/\gcd(c,D_0)\) 的素数幂分配给 \(m,e\)，然后分别作倍数倒数和。它允许同一导子被多个实际商和除子占用，也允许任意真实 \(b(m)\) 及互素选择。

对 \(c\asymp C>L^B\)，两次乘法大筛和 Cauchy–Schwarz 给出相对于 \(UV\) 的上界
\[
L^{O(1)}C^{1/20}
\left(\frac1C+\frac1{\sqrt U}+\frac1{\sqrt V}
                     +\frac{C}{\sqrt{UV}}\right).
\]
由于 \(C\ll X^{43/120}\)、\(U,V\gg X^{5/12}\)，后三项有幂节省，首项由充分大的固定 \(B\) 支付。对 \(c\le L^B\)，两条字符 \(\chi\) 和 \(\chi\chi_4\) 至少一条非主，固定对数幂模的 Siegel–Walfisz 界给任意对数节省。这个步骤使用的是真正的两个低轴素数和，未作单位密度替换。 [Bombieri 的乘法大筛](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

### 实际端点与剩余第二型

原 \(n\) 窗和高带在固定 \(m,q,a\) 后，对 \(\ell r\) 给出一个**实际乘积区间**。把物理二进盒的两边各分成 \(L^B\) 段，可以逐 \(m,d\) 纳入完全落在区间内的小矩形。两条端点双曲线只穿过 \(O(L^B)\) 格。对这些边缘格去掉符号：非主字符仍用上述大筛，主字符的体积只占 \(O(L^{-B})\)，乘除子倒数预算后仍可付任意对数节省。故端点无需平移或换成独立窗口。

第一型的 \(\log(P/d)\) 可拆成两条素数轴上的对数及外层常数，因为 \(qa\ell r\asymp X,\ h\ll X^{3/4}\)，拆分误差为 \(O(X^{-1/4})\)。最后，非互素除子的外层成本也可付掉：
\[
\sum_a\frac{b(a)}a\sum_{g\mid(a,h)}\tau(g)^K
\ll \sqrt L\prod_{\nu\mid h}(1+O_K(1/\nu)).
\]
对惯性 \(\nu\)，\(g\mid a\) 时须把所要求的奇赋值提高到偶值，再除去对应因子。右侧乘积在实际共享标签差上的平均有界。这样恢复了第一型中全部 \(d\)，没有留下 \(d\) 与 \(qa\) 共因子的缺口。 [#553 的共享标签差阶数平均](https://github.com/Samsen879/a303656/pull/553/files)

因此，原有符号差等于同一窗口、同一硬权下，以
\[
(\mu_{>U_0}*\Lambda_{>U_0}*1)(P)/L
\]
作高轴权的有符号和，加上 \(O_A(L^{-A})\)。这精确隔离了剩余输入：高轴的两个较大 Vaughan 因子需要与低轴真实素数对联合控制。此次没有估计该第二型和的符号，也没有改动真布尔全局上界。

Run `python -I -S check.py`. The exact control checks divided progressions and fixed local signed cancellation; the actual Type I assertion uses the separate large-sieve/Siegel–Walfisz proof, not the finite control. Type II remains open.
