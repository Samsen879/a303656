# Bound real same-target cross cancellation between two selected signed boxes

**原来的四惰性素数负块，无法抵消原来两惰性素数正块的全部二阶质量。** 我在同一实际目标窗上给出了交叉配对上界，保留完整四素数乘积和原对数权。这个结论针对两个指定块，其他有符号余项仍可能提供补偿。

沿用 \(X<n\le2X\)、\(n\equiv11\bmod216\)、\(n\equiv a\bmod7\) 的实际均匀平均，以及前轮的 \(2J\) 个原生标签。记 \(L=\log X\)、\(k_0=1/(6\log3)\)，故 \(2J/L\to k_0\)。令 \(P_X\) 为两惰性素数正块的标签和，\(N_X\) 为四惰性素数负块的绝对值标签和，两者都除以 \(\sqrt{2L}\)。各块要求余下商无惰性素因子。原指数盒为
\[
\mathcal B_2=[.18,.22]\times[.54,.58],\qquad
\mathcal B_4=[.182,.189]\times[.190,.197]\times[.198,.205]\times[.206,.213].
\]
则每个固定目标单元都有
\[
\boxed{\displaystyle
\limsup_X 2\mathbb E(P_XN_X)\le k_0^2\frac{209}{30\,000\,000},
\qquad
\liminf_X\mathbb E(P_X-N_X)^2
\ge k_0^2\frac{4999}{1\,920\,000\,000}>0.}
\]

### 真实交叉配对上界

固定一条正标签 \(s\)、一条负标签 \(t\)，再固定负侧四素数乘积 \(Q=\prod_{i=1}^4q_i\)。写 \(h=(t-s)/9\)、\(\sigma=\log Q/L\)。目标窗上负余量为 \(QB\)，正余量为 \(QB+h\)。原同余条件把 \(B\) 限制在模 \(168\) 的一个地址，实际两端点为
\[
\frac{X-t}{9Q}<B\le\frac{2X-t}{9Q}.
\]
因此进程长度参数是 \(H=X/(1512Q)\)。同一标签上的正负块互斥，且这些标签没有异标签等值，所以只需 \(h\ne0\)。

取筛水平 \(R=\sqrt H/L\)。所有筛素数 \(11\le p<R\)、\(p\equiv3\bmod4\) 都低于两个盒的最小素数，并且 \(p\nmid168Q\)。真实交叉命中必避开 \(QB(QB+h)=0\bmod p\)，在进程指标上坏根数为 \(2-\mathbf1_{p\mid h}\)。Selberg 上界筛给 \((H+O(1)+R^2)/V_h(R)\)，其中 \(V_h\) 的平方自由局部权为 \(\nu_p/(p-\nu_p)\)；实际端点保留在 \(H+O(1)\) 中。把两根降为一根时，筛分母至多损失因子 \((p-1)/(p-2)\)。这也适用于截断和，因为按是否含 \(p\) 分组，含 \(p\) 部分的内和至多等于不含 \(p\) 部分的内和。于是交叉命中数一致地至多
\[
(1+o(1))\frac{2H\,W(h)}{A\,L(1-\sigma)},\qquad
W(h)=\prod_{\substack{p\mid h\\p\equiv3(4),\ p\ge11}}\frac{p-1}{p-2}.
\]
这里全两根分母满足 \(V_0(R)\sim A\log R\)。其欧拉积与 \(\zeta(1+s)\) 比较给出
\[
A=\frac{4K^2}{\pi}\frac5{21}
\prod_{p\equiv3(4)}\frac{(p-1)^2}{p(p-2)}
>\frac3{20}.
\]
因 \(\sigma\le.804\)，水平和渐近误差对所有这些乘积一致。[Nowak，Selberg 筛 Lemma 1](https://arxiv.org/abs/math/0410010)

**真实标签平均中的 \(W(h)\) 可显式控制。** 展开 \(W(h)=\sum_{d\mid h}\omega_d\)，其中 \(\omega_d=\prod_{p\mid d}(p-2)^{-1}\)，支撑为上述素数的平方自由积。固定一条标签指数和两条 \(5\)-指数，另一指数满足 \(d\mid h\) 的比例至多 \(1/\operatorname{ord}_d(3^6)+1/J\)。端点部分为 \(O(\sqrt L/J)\)，因为 \(|h|\ll\sqrt X\) 且 \(\sum_{d\le y}\omega_d\ll\sqrt{\log y}\)。由 \(\operatorname{ord}_d(3^6)\ge\log d/\log729\)，得到
\[
\limsup_X\frac{1}{(2J)^2}\sum_{s\ne t}W((t-s)/9)
\le 1+\log729\int_0^\infty
 \left[\prod_p(1+\omega_p p^{-v})-1\right]dv<10.
\]
为给出可审计的常数，记方括号内乘积为 \(F(v)\)。对 \(0<v\le1/4\)，欧拉恒等式、\(L(1+v,\chi_4)\ge2/3\)、\(\prod_{p\equiv3(4)}(1-p^{-2-2v})^{-1}\le3/2\)，以及删去 \(3,7\)，给 \(F(v)\le\sqrt{\zeta(1+v)}\)。正规因子的上界为 \(1.24\cdot .75\cdot .92\sqrt{.58(3/2)/(2/3)}<1\)。故此段积分小于 \(.87\)。对 \(v\ge1/4\)，按所有 \(p=11,15,19,\ldots\) 放大求和，得
\[
\log F(v)\le .74\,11^{-(v-1/4)}.
\]
用 \(e^x-1\le1.5x\)（\(0\le x\le .74\)），尾积分小于 \(.465\)。这给出所用的 \(10\)。

正权至多 \(.44\)，负权为 \(4\sigma-3\)。现在对完整四素数乘积求调和和，四个素数各给 \(1/2\)。所以
\[
\limsup_X\frac{2\mathbb E(P_XN_X)}{k_0^2}
\le \frac{2\cdot10\cdot .44}{16(3/20)}
\int_{\mathcal B_4}\frac{4\sigma-3}{1-\sigma}\prod_i\frac{du_i}{u_i}
<\frac{209}{30\,000\,000}.
\]
这一步只放宽了正侧的两大素因子要求，保留其小惰性素数避根条件。交叉上界来自同一目标上的双根筛。

最后，前轮实际商计数给出 \(\lim \mathbb E P_X/k_0=(7C_f/(8\sqrt2))I_2\)，其中 \(C_f\ge1/2\)，且
\[
I_2=\int_{\mathcal B_2}\frac{2u}{\sqrt{1-u-v}}\frac{du\,dv}{uv}>1/100.
\]
Jensen 只用于给正块的自项下界 \(k_0^2(49/5\,120\,000)\)。减去已经独立估计的交叉上界，舍去非负的 \(\mathbb E N_X^2\)，得到所报余量。

### 同址复验

原生交叉项确有命中。以下在同一个 \(n\) 上同时验证两侧分解、真素性、原指数门和严格余量。

Replay the same-target exact box and constant controls with `python3 -I -S -B verify.py`.

输出为 `3206 53418242299661`、`62174 53418242293109` 和 `4999/1920000000`。全程只读。此界给出了两个原盒之间的实际补偿上限，完整有符号残差及真布尔二阶主项仍待解决。

This is only the pair of specified exponent boxes from #1332. Remaining signed boxes may still cancel this residual. It is not a lower bound for the full Boolean-versus-signed residual of #1329.
