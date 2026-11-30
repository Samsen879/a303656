# Uniform pair-order interaction bound extends the entry exponent to every gamma below one

This strengthens the conditional entry equivalence in [#1198](https://github.com/Samsen879/a303656/pull/1198) using true pair-order decoupling. The threshold concerns the seed-conditioned shared Haar model, not the actual integer transfer. No claim is made that actual Haar sample paths enter the qualifying small-ball region infinitely often.

**跨组误差可以做到 \(O((1+\log Y)^3/(sY))\)，一致于最终截止 \(Z\)。** 这里 \(s\) 是固定实际前缀后，活指数集合在原 Haar 空间中的质量。这个二阶界比此前整个尾部的 \(Y^{-1/2}\) 界多一个 \(Y^{-1/2}\) 因子。结合单行投影，得到如下正质量结论：

> 对任意固定 \(0<\beta<1\)，当 \(Y\) 充分大且实际活指数质量 \(s\ge Y^{-\beta}\) 时，归一化的后续存活量 \(R_{Y,Z}\) 以至少 \(e^{-12000}/4\) 的条件概率超过 \(1/2\)。结论对所有 \(Z\ge Y\) 一致，也适用于 Haar 极限。

常数保守。实质是允许活指数质量小到任意固定幂 \(Y^{-\beta}\)、\(\beta<1\)。这里固定原生相位，所有行继续读取同一对 Haar 指数，未来目标在实际不同素数上独立。 [原五行种子](https://github.com/Samsen879/a303656/pull/367)

### 1. 两枚素数的联合阶预算

写 \(r_p=\operatorname{ord}_p9\)。对实际素数段 \(P<p\le2P\)，令
\[
S_d(P)=\sum_{\substack{P<p\le2P\\d\mid r_p}}\frac1{p r_p}.
\]
在 \(r_p\le\lfloor\sqrt{P\log P}\rfloor\) 的部分，阶为 \(j\) 的素数之积整除 \(9^j-1\)，故至多有 \(j\log9/\log P\) 个。对更大的阶，用 \(p\equiv1\bmod d\) 计数。两部分给出
\[
S_d(P)\le\frac{6}{d\sqrt{P\log P}}\qquad(P\ge9).
\]
因此有精确分解
\[
\sum_{\substack{P<p\le2P\\Q<q\le2Q}}
\frac1{pq\,\operatorname{lcm}(r_p,r_q)}
=\sum_d\varphi(d)S_d(P)S_d(Q)
\le\frac{72}{\sqrt{PQ}}.
\]
等式来自 \(\gcd(r_p,r_q)=\sum_{d\mid r_p,\ d\mid r_q}\varphi(d)\)。不等式先在同段用 \(\varphi(d)\le d\)，再对两段用 Cauchy–Schwarz。它允许大量公共阶因子，也适用于任意素数子集。

### 2. 从阶预算到跨组误差

将未来素数任意分组。设 \(R_b\) 是只读第 \(b\) 组的归一化存活量，令 \(M=1+\sum_b(R_b-1)\)。则
\[
\boxed{\quad E(R_{Y,Z}-M)^2
\ll \frac{(1+\log Y)^3}{sY}.\quad}
\]
以下证明也覆盖最细的单行分组。

展开各行的中心化存活因子。不同素数集合的项在目标空间正交，所以 \(R_{Y,Z}-M\) 的平方范数只含跨组项。在同一对活指数地址上，设 \(I_p\) 是第 \(p\) 行读取相等的指示，\(\gamma_p=p/(p-1)^2\)。逐目标积分后，中心化行的二地址因子为 \(\gamma_p(I_p-1/p)\)。在每个跨组项中标记一对跨组素数 \(p,q\)，以 \(I_p+1/p\) 和 \(I_q+1/q\) 控制标记因子。其余因子求和后的上界是
\[
\prod_{\ell\ne p,q}\bigl(1+\gamma_\ell(I_\ell+1/\ell)\bigr)
\le C\prod_{\ell\ne p,q}(1+\gamma_\ell I_\ell),
\]
因为 \(\sum_\ell\gamma_\ell/\ell<\infty\)。

若要求两地址在模平方自由 \(m\) 的全部行上碰撞，固定其中一个地址及另一地址的第二指数，第一指数至多落在一个模 \(\operatorname{ord}_m9\) 的类中。条件于真实活指数事件只损失 \(1/s\)。对剩余正乘积展开，再用上一轮的阶预算
\[
\prod_{r_\ell\le t}(1+\gamma_\ell)\ll (1+\log t)^3
\]
并按阶积分。这个预算来自低阶素数整除 \(\prod_{j\le t}(9^j-1)\)，以及对小素数倒数和的阶乘估计。由此，带两个碰撞标记的期望至多为
\[
\frac{C(1+\log r_{pq})^3}{s\,r_{pq}},
\qquad r_{pq}=\operatorname{lcm}(r_p,r_q).
\]
单标记和零标记分别使用 \(r_p\) 和 1。对双标记按 \(P=2^jY,\ Q=2^kY\) 应用上节预算，乘对数三次后仍可几何求和，得到 \(O((1+\log Y)^3/(sY))\)。标记中的 \(1/p,1/q\) 项分别是 \(O((1+\log Y)^3/(sY^{3/2}))\) 和 \(O(1/(sY^2))\)。整个估计没有使用截止 \(Z\) 上的存活量最大值。

### 3. 怎样得到正质量

取单行分组。记 \(w_{p,t}\) 为当前真实后验在第 \(p\) 行目标 \(t\) 上的读取质量。单行增量是
\[
R_p-1=\frac{1/p-w_{p,t}}{1-1/p}.
\]
这些增量在未来目标空间独立，但它们的 \(w_{p,t}\) 都来自同一个活指数集合。

对 \(Y<p\le Y^3\)，要求目标避开质量超过 \(\varepsilon=10^{-3}\) 的读取。每行至多有 \(1/\varepsilon\) 个这样的目标。由 \(\sum_{Y<p\le Y^3}1/p\le6\)，当 \(Y\ge2000\) 时，这个共同事件的概率至少为 \(\theta=e^{-12000}\)。条件于该事件，单行增量的均值非负，方差至多 \(3\varepsilon/p\)，故近段方差至多 \(18\varepsilon\)。

对 \(p>Y^3\)，用真实边际原子界 \(w_{p,t}\le1/(s r_p)\)。第一节的 \(S_1\) 估计给出远段单行方差和
\[
\ll\frac1{s\sqrt{Y^3\log(Y^3)}}.
\]
在 \(s\ge Y^{-\beta}\)、\(\beta<1\) 时，该项一致趋零。因此在避开大原子的事件上，\(M>3/4\) 的条件概率至少为 \(1/2\)。跨组误差又给
\[
\Pr(|R-M|\ge1/4)\le16E(R-M)^2=o(1).
\]
对充分大的 \(Y\)，相减得到 \(\Pr(R>1/2)\ge\theta/4\)。单行方差和与跨组平方误差的估计也给出所用的 \(L^2\) 极限。

**对进入门的影响。** 对原五行种子过程，固定到 \(Y\) 的真实目标后，原 Haar 活质量为 \(s_Y=s_0\delta_YR_Y\)，其中 \(\delta_Y^{-1}\ll(1+\log Y)^{7/3}\)。因此若固定任意 \(0<\gamma<1\)，在无穷多个二进截止有 \(R_Y\ge Y^{-\gamma}\)，可选 \(\gamma<\beta<1\) 并应用上述正概率门。条件正性概率收敛到正性事件的指示，故得到
\[
\{R_\infty>0\}
=\{R_{2^j}\ge2^{-\gamma j}\text{ 无穷多次}\}
\quad\text{a.s.}
\]
这把此前由二阶尾单独得到的 \(\gamma<1/2\) 门扩展到 \(\gamma<1\)。**仍需证明真实路径确实反复进入。** 未据此宣称 Haar 极限几乎处处为正，也未作实际整数转移。

### 精确算术复验

下面复验实际惯性素数阶的除数能量，独立比较逐素数对与除数分组。它检验第一节恒等式，增长段定理由上面的统一证明给出。

The [exact native arithmetic controls](verify.js) run with `node verify.js`.

实跑输出 `68 125`，两段内及跨段能量乘 \(10^{12}\) 后向下取整为 `173012 45922 80952`。未写入 GitHub。
