# Upper bridge for actual two-square indicators on split-prime rectangles

**得到一个真实双指示的上界桥。** 在两条辅助素数都取 \(1\bmod4\) 的矩形上，第二轴可以保留完整的两平方 \(0/1\) 指示。第一轴按规范惯性平方部分逐层恢复，只对每层余商使用 Selberg 权重。这个上界本身有精确渐近，惯性因子为
\[
\prod_{p\equiv3(4)}\sum_{j=0}^{v_p(h)}p^{-j}.
\]
结论适用于固定 \(h>0\)，包括原生 \(3/5\) 位移。它没有给出真实双指示的匹配下界。

## 定理

令 \(b(n)=\mathbf1_{\{n=x^2+y^2\}}\) 对正整数取布尔值，令 \(f(n)\) 指示 \(n\) 没有任何 \(3\bmod4\) 素因子。写 \(\mathcal I=\{p:p\equiv3\bmod4\}\)，并让 \(m\) 只取由 \(\mathcal I\) 组成的正整数，包含 \(1\)。

取固定指数
\[
 E=X^\beta,\quad D=X^\alpha,\quad K=X/E,\quad R=X^\gamma,
 \qquad
 0<1-\beta<\alpha,\quad 0<\gamma<\alpha,
\]
以及固定 \(\delta>0\)，满足 \(\alpha+2\gamma+2\delta<\beta/2\)、\(2\delta<1-\beta\)。例如可取 \((\beta,\alpha,\gamma,\delta)=(4/5,1/4,1/20,1/100)\)。令 \(W_R\) 为对全部 \(\mathcal I\) 取的标准最优单根 Selberg 平方，\(V(R)=\sum_{r\le R}w(r)\)，其中 \(w(r)=\prod_{p\mid r}(p-1)^{-1}\) 只支持惯性平方自由数。

考虑实际集合
\[
\mathcal R_h^+=
 \{(d,e,n):D<d\le2D,\ E<e\le2E,\ d,e\text{ 为 }1\bmod4\text{ 素数},
       \ X<n\le2X,\ d\mid n,\ e\mid n+h\}.
\]
在其上记
\[
 M_b=\sum b(n+h),\quad M_{bb}=\sum b(n)b(n+h),\quad
 M_*=\sum b(n+h)
       \sum_{\substack{m\le X^\delta\\m^2\mid n}}W_R(n/m^2).
\]
则对每个固定 \(h>0\)，
\[
\boxed{\displaystyle
 \lim_{X\to\infty}\frac{V(R)M_*}{M_b}
   =\prod_{p\in\mathcal I}\sum_{j=0}^{v_p(h)}p^{-j},
 \qquad
 \limsup_{X\to\infty}\frac{V(R)M_{bb}}{M_b}
   \le\prod_{p\in\mathcal I}\sum_{j=0}^{v_p(h)}p^{-j}.}
\tag{1}
\]

## 证明

### 保留整数端点并合并平方层

正两平方数有唯一分解 \(n=m^2j\)，其中 \(m\) 由惯性素数组成且 \(f(j)=1\)。因此
\[
 b(n)=\sum_{m^2\mid n} f(n/m^2).
\]
在这一唯一项上 \(W_R(j)=1\)。规范 \(m>X^\delta\) 的真整数贡献至多 \(O(X^{1-\delta})\)，因为每个 \(n\) 在两个素数区间里各有 \(O(1)\) 个可能的除数，且 \(\sum_{m>X^\delta}X/m^2\ll X^{1-\delta}\)。所以 \(M_{bb}\le M_*+O(X^{1-\delta})\)。

换元 \(n+h=ek\)。由于 \(e\equiv1\bmod4\)，两平方判据给出精确等式 \(b(ek)=b(k)\)。展开 \(W_R(j)=\sum_{r\mid j}\rho(r)\)，其中 \(r\le R^2\) 平方自由，\(|\rho(r)|\le3^{\omega(r)}\)。对 \(m^2r\mid ek-h\)，有效素数模数是 \(4dq\)，其中
\[
 q=\frac{m^2r}{(m^2r,k)} .
\]
不兼容或非既约的行直接为空。\(d\mid h\) 的行也为空，因为它会要求 \(d\mid k\)，而 \(k\le4K<d\)。

固定 \(k,q\) 后，\(p\mid q\) 处的 \(v_p(m^2r)\) 由 \(q,k\) 唯一决定。其余 \(p\mid k\) 处只有 \(0\le v_p(m^2r)\le v_p(k)\) 可选。由于 \(v_p(m^2r)=2v_p(m)+\mathbf1_{p\mid r}\)，每个这样的指数都唯一编码 \(m,r\) 的指数。故同一模数的总绝对系数至多 \(3^{\omega(q)}\tau(k)^2\)。这允许一次应用 Bombieri–Vinogradov 处理全部 \(m\le X^\delta\)。具体地，最大端点误差 \(\mathcal E_q\) 上的 \(3^{\omega(q)}\) 可由 Cauchy、无权定理和 \(\mathcal E_q\ll E/\varphi(q)\) 吸收。外层 \(\sum_{k\le4K}\tau(k)^2\) 只增加固定对数幂。模数上限 \(O(DX^{2\delta}R^2)\) 比 \(E^{1/2}\) 小一个固定幂。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313)

定义整数余商上的归一化单位平均
\[
 G_{m,h}(k)=V(R)\mathbb E_u\left[
  \mathbf1_{m^2\mid uk-h}\,W_R((uk-h)/m^2)\right],
\]
其中 \(u\) 在所涉素数幂的单位类上作 CRT 均匀平均。于是对任意固定 \(A\)，
\[
 M_*=\frac1{2V(R)}\sum_{d\nmid h}\frac1{d-1}
   \int_E^{2E}\ \sum_{\substack{(X+h)/t<k\le(2X+h)/t}}
 b(k)\sum_{m\le X^\delta}G_{m,h}(k)\,\frac{dt}{\log t}
 +O_A(X/\log^A X).
\tag{2}
\]
\(M_b\) 有相同的积分，去掉 \(V(R)^{-1}\) 和 \(m\) 权重即可。

### 平方层的尾可以一致求和

令 \(P_{p,j}(k)=\Pr_u(p^j\mid uk-h)\)，并置 \(P_{p,0}=1\)。当 \(a=v_p(m)\) 时，归一化权重 \(V(R)W_R\) 在 \(p\) 处的两个局部项为
\[
 L_{a,p}=P_{p,2a},\qquad J_{a,p}=P_{p,2a}-pP_{p,2a+1}.
\]
写 \(V(R)W_R=\sum_q b_R(q)H_q\)，其中 \(H_p(n)=1-p\mathbf1_{p\mid n}\)。由 \(H_p^2=(p-1)+(2-p)H_p\) 展开最优振幅的平方，有
\[
 |b_R(q)|\le3^{\omega(q)}w(q),\qquad b_R(q)\longrightarrow w(q)
 \quad(q\text{ 固定}).
\]
后一个极限可逐项从 \(V_{(q)}(R/C)/V(R)\to\prod_{p\mid q}(1-1/p)\) 得到。 [Granville–Koukoulopoulos，定理 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

对 \(p\mid m\)，有 \(|J_{a,p}|\le(p-1)L_{a,p}\) 及
\(L_{a,p}\le (p/(p-1))(p^{2a},k)/p^{2a}\)。对 \(p\nmid m\)，绝对展开的普通素数因子在 \(p\nmid k\) 时为 \(1+O(p^{-2})\)，在 \(p\mid k\) 时为 \(1+O(p^{-1})\)。固定 \(h\) 的共同根可并入常数。记 \(B(k)=\prod_{p\in\mathcal I,\,p\mid k}(1+3/(p-1))\)，得到
\[
 0\le G_{m,h}(k)\ll_h C^{\omega(m)}B(k)\frac{(m^2,k)}{m^2}.
\tag{3}
\]
对 \(q\mid m^2\)，令 \(q^+\) 为逐素数将指数向上补成偶数后的整数。真指示满足 \(b(k)\mathbf1_{q\mid k}=b(k)\mathbf1_{q^+\mid k}\)，且 \(b(q^+j)=b(j)\)。规范平方分解和 \(f\) 的半维计数给出 \(\sum_{j\le x} b(j)B(j)\ll x/\sqrt{\log(2x)}\)。由于 \(q^+\le X^{2\delta}\)，用 \((m^2,k)=\sum_{q\mid(m^2,k)}\varphi(q)\) 在 (3) 中求和，得
\[
 \sum_{k\le4K} b(k)G_{m,h}(k)
 \ll_h \frac K{\sqrt{\log K}}\,
           \frac{C_1^{\omega(m)}\tau(m^2)}{m^2}.
\tag{4}
\]
右侧的 \(m\) 级数收敛。这个界先于取极限，覆盖 \(m\) 随 \(X\) 增长的层。

### 恢复两轴的惯性平方部分

固定 \(m,h\)，先只保留有限素数前缀，且包含所有 \(p\mid mh\)。前缀之外的绝对展开误差由
\[
 B(k)\left(\sum_{p>Z}p^{-2}
       +\sum_{\substack{p>Z\\p\mid k,\ p\in\mathcal I}}p^{-1}\right)
\]
乘一个固定常数控制。对真 \(b(k)\)，第二项按 \(p^2\mid k\) 计数，故在 \(K/\sqrt{\log K}\) 尺度上趋零。固定前缀内，直接将 \(k=\ell^2j\)、\(f(j)=1\) 代入真实商区间。对 \(\ell\le K^\epsilon\) 用半维计数，余项由 \(\sum_{\ell>K^\epsilon}\ell^{-2}\) 控制。由此得到前缀中各 \(v_p(k)=2j\) 的极限概率 \((1-p^{-2})p^{-2j}\)，且联合概率相乘。这里的乘积来自收敛的规范平方和。

在每个素数上，系数极限给出
\[
 L_{a,p}+w(p)J_{a,p}
 =\frac p{p-1}\big(P_{p,2a}-P_{p,2a+1}\big).
\]
这精确选出 \(v_p(uk-h)=2a\)。因此恢复所有 \(m\) 后，\(p\) 因子是
\[
 \frac p{p-1}\Pr\big(v_p(z-h)\text{ 偶}\mid v_p(z)\text{ 偶}\big),
 \qquad z\text{ 为 }\mathbb Z_p\text{ 的 Haar 元素}.
\]
将 \(k\) 乘均匀单位 \(u\) 正好产生这个条件分布。若 \(w=v_p(h)\)，两个赋值皆偶的无条件概率为
\[
 \frac{p-1}{p+1}\sum_{j=0}^{w}p^{-j}.
\]
当 \(w=0\)，两个奇赋值事件互斥；当 \(w=1\)，只有 \(p\nmid z\) 存活；当 \(w\ge2\)，则在 \(p^2\mid z\) 的分支除以 \(p^2\) 递推。除以单轴偶赋值概率 \(p/(p+1)\)，再乘 \(p/(p-1)\)，得到 (1) 的局部因子。交换 \(m\) 求和与极限由 (4) 保证。最后，(2) 内每个真实商区间的长度是 \(X/t\ge K/2\)，所以 \(M_b\asymp X/(\log X)^{5/2}\)，此前的绝对余项在 \(M_b/V(R)\) 尺度上消失。 [Gorodetsky，两平方判据及 Landau 渐近](https://arxiv.org/abs/2111.12662)

**数值区分。** 对原生位移 \(6=(27+5)-(1+25)\) 和 \(42=(27+25)-(9+1)\)，恢复全部第一轴平方层后，\(7\) 处的相对因子为 \(8/7\)。只保留 \(m=1\) 时则为 \(48/41\)，因为该层在 \(p\nmid h\) 和 \(p\mid h\) 时的局部因子分别为 \(1-1/[p(p-1)]\) 和 \(1+1/p\)。所以删除平方层会改变主常数。


Run `python replay.py` to reproduce the actual n, n+h sum-of-two-squares indicators by explicit integer coordinates. The local recurrence checks all inert density factors independently. The upper bound only applies to the displayed rectangle with two split auxiliary primes and no matching lower bound is implied.
