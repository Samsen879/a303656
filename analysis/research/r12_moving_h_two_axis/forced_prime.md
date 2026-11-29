# Uniform forced-prime quotient estimate

**独立复核通过。** 强制 \(p\mid k\) 的商均值可以对移动 \(h\) 一致控制，而且固定小素数的节省可以加强。最短的证明先在 \(k=pn\) 上精确消去振幅中的 \(p\)，再处理硬截断。这样，\(1/p\) 来自实际的整数区间 \(n\le4K/p\)，不用在双除数卷积中重新计入强制素数。

## 一致引理

固定 \(Y\ge2\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)，\(s_k=\prod_{p\mid k,\,p\in\mathcal P}p\)，以及
\[
 S(h)=\sum_{\substack{r\mid h\\r\in\mathcal P}}\frac1r,\qquad
 B_h(k)=4^{\omega((s_k,h))}
     \prod_{r\mid s_k}\left(1+\frac3{r-1}\right).
\]
设 \(A_R\) 是标准最优单根 Selberg 振幅，\(W_R=A_R^2\)，\(L=\log(4K)\)。固定 \(0<\theta_0\le\theta_1<\infty\) 与 \(0<\eta<\min(1,\theta_0)\)。对 \(K^{\theta_0}\le R\le K^{\theta_1}\)、\(p\in\mathcal P,\ p\le K^\eta\)，以及任意真实区间 \(I=(u,v]\subset(0,4K]\)，有
\[
\boxed{\displaystyle
 \sum_{\substack{k\in I\\p\mid k}} B_h(k)W_R(k)
 \ll e^{CS(h)}\frac{K}{p\sqrt L}
 \left[\left(\frac{\log p}{L}\right)^{1/16}
                    +\frac{\log L}{L}\right].}
\tag{1}
\]
常数独立于 \(h,p,u,v\)。无强制素数时有 \(\sum_{k\in I}B_h(k)W_R(k)\ll e^{CS(h)}K/\sqrt L\)。在任意固定 \(h\le K^B\) 范围内，\(e^{CS(h)}\) 至多是 \(\log L\) 的固定幂。引理本身是上界；双轴矩形的绝对误差见下文。

### 1. 精确移除强制素数

用 \(w(d)=\prod_{r\mid d}(r-1)^{-1}\)、\(V(R)=\sum_{d\le R}w(d)\)，其中 \(w\) 仅支持由 \(\mathcal P\) 组成的平方自由数。设 \(H_r(n)=1-r\mathbf1_{r\mid n}\)，\(H_d=\prod_{r\mid d}H_r\)。最优振幅满足 \(V(R)A_R=\sum_{d\le R}w(d)H_d\)。

当 \(k=pn\)，\(w(p)H_p(pn)=-1\)。将含 \(p\) 的项与对应的无 \(p\) 项配对，得到
\[
\boxed{\displaystyle
 V(R)A_R(pn)=\sum_{\substack{R/p<d\le R\\p\nmid d}}w(d)H_d(n).}
\tag{2}
\]
这里 \(n\) 可以再被 \(p\) 整除。壳层左端严格，等于 \(R/p\) 的项已经抵消。

令 \(U_p(z)=\sum_{d\le e^z,\,p\nmid d} w(d)\)，并设 \(c_n(m)\) 只支持 \(s_n/p^{\mathbf1_{p\mid n}}\) 的素因子，素数幂处为 \(c_n(r^j)=(-1/(r-1))^j\)。对 (2) 用局部 Euler 逆因子，得到精确硬截断卷积
\[
 V(R)A_R(pn)=\sum_m c_n(m)\sum_{\substack{d\mid s_n\\p\nmid d}}\mu(d)
 \left[U_p\!\left(\log\frac R{md}\right)
       -U_p\!\left(\log\frac R{pmd}\right)\right].
\tag{3}
\]
两个内截断都已排除 \(p\)。

### 2. 硬截断的全部尾项

记 \(U(z)=V(e^z)\)，负半轴上取零。对 \(d\,w(d)\) 用 Selberg–Delange，再分部求和，得到任意固定阶的半整数幂展开。潜在的常数项为零，因为
\(\sum_d w(d)d^{-s}=c\,s^{-1/2}+O(s^{1/2})\) 在 \(s\downarrow0\) 没有常数项。用 Fourier 变换在零附近恒为 \(1\) 的实偶 Schwartz 核卷积 \(\sqrt{z_+}\)，再取有限个导数的线性组合，可构造固定实频带的 \(G\)，使 \(U-G=O_N((1+|z|)^{-N})\)，其中 \(N\) 可预先任取充分大。 [Granville–Koukoulopoulos，定理 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

对 \(U_p\) 使用同一套逆因子，
\[
G_p(z)=\sum_{j\ge0}(-1/(p-1))^jG(z-j\log p).
\]
于是 \(U_p-G_p=O_N((1+|z|)^{-N})\) **一致于 \(p\)**，因为
\(\sum_{j\ge0}(1+j\log p)^N/(p-1)^j\ll_N1\)。这一步保留了被移除素数的所有逆因子幂。

现令 \(N'=4K/p\)，将振幅误差放到 \(n\le N'\) 上估计。\(B_h(pn)\ll B_h(n)\)，而 \(\log N'\asymp L\)，两个截断对数 \(\log R,\log(R/p)\) 均 \(\gg L\)。

- **大卷积指标。** 对 \(m>N'^\delta\)，用
  \(\sum_m |c_n(m)|m^\sigma\ll C_0^{\omega(s_n)}\)，其中 \(0<\sigma<1/4\)。平方后以非负乘法函数均值界求和，得到 \(N'e^{CS(h)}\) 乘一个固定对数幂及 \(N'^{-2\delta\sigma}\)。
- **小卷积指标。** 用 \(\sum_m |c(m)|m^{-\sigma}<\infty\) 作 Cauchy，设 \(q=\operatorname{rad}(m)\)，将两个平方自由除数写成 \(ga,gb\)。实际倍数计数满足
  \[
  \sum_{\substack{n\le N'\\[q,gab]\mid n}} B_h(n)
  \ll e^{CS(h)}\frac{N'}{[q,gab]} B_h([q,gab]).
  \]
  这是 \(B_h\) 的次乘法性和其非负除数展开的直接结果。将 \(q\) 的素因子分配到 \(g,a,b\) 或外部，剥除后留下 \(1/q\) 与三个自由变量的倒数权。自由变量的单位对数箱质量为 \(O(e^{CS(h)}(1+j)^{-1/2})\)。远离任一核中心的项支付 \(L^{-N}\)。在两个核都靠近中心时，大 \(g\) 分支对 \(g\) 支付 \(L^{-1/2}\)，并留下 \(\log a-\log b\) 的可和衰减。两个箱序列的平方范数各为 \(O(e^{CS(h)}\log L)\)。小 \(g\) 分支迫使 \(a,b\) 同时在大对数箱，各付 \(L^{-1/2}\)，剩余 \(g\) 倒数和为 \(O(e^{CS(h)}\sqrt L)\)。这里 \(\delta\) 只需相对 \(\theta_0-\eta\) 足够小。
- **求和。** 四种分配及 \(B_h(q)\) 只给 \(C_1^{\omega(q)}\)，而 \(\sum_m C_1^{\omega(q)}|c(m)|m^\sigma/q\) 收敛。最后除以 \(V(R)^2\asymp L\)。

因此，以 \(G_p\) 替换 (3) 两个硬核后，振幅平方误差为
\[
 \ll e^{CS(h)}\frac{K}{p\sqrt L}\frac{\log L}{L}.
\tag{4}
\]
以上全程用真实整数倍数上界。对任意 \(I=(u,v]\)，实际变量区间是 \(u/p<n\le v/p\)，可由非负性放进同一个全区间界。

### 3. 保留强制素数的全频率积分

平滑振幅含有显式因子
\[
 \frac{1-p^{-it}}{1+p^{-it}/(p-1)}.
\]
其余因子在 \(r\mid s_n,\ r\ne p\) 上形状相同。整条 Fourier 表示可用 \(\sqrt{x_+}\) 的实积分
\[
 \sqrt{x_+}=\frac1{2\sqrt{2\pi}}\int_0^\infty
       \frac{1-\cos(tx)+\sin(tx)}{t^{3/2}}\,dt
\]
推出。常数项被 (3) 的差消去，零频附近由 \(1-p^{-it}\) 保证绝对可积。几何逆因子的绝对系数及对数矩都收敛。

设 \(\kappa=1/16\)。出现在非负乘法均值中的素数和由以下实积分控制。记 \(J(x)=|1-e^{ix}|\)，则 \(0<s\le t\) 在固定频带内时，
\[
 \frac12\int_1^L J(tx)J(sx)\frac{dx}{x}
 \le\log(1+sL)-\kappa\log(1+L\min(s,|t-s|))+O(1).
\]
在 \(x\ge1/s\) 用乘积平方差恒等式；在进一步满足 \(x\ge1/|t-s|\) 的区间，用
\((J(tx)-J(sx))^2\ge(\cos(tx)-\cos(sx))^2/4\)。后者积分的对数主项来自余弦平方，振荡余项一致为 \(O(1)\)。固定模素数定理可将积分替换成惯性素数倒数和，因为被积函数在对数坐标上一致有界且 Lipschitz。\(B_h\) 在所有这些乘法均值中只增加 \(e^{CS(h)}\)。

缩放两个频率后，令 \(a=\log p/L\)。除去 \(e^{CS(h)}K/(p\sqrt L)\) 的前因子，平方积分由下式控制：
\[
 \iint_{u,v>0}
 \frac{\min(1,au)\min(1,av)(1+\min(u,v))}
 {(uv)^{3/2}(1+\min(u,v,|u-v|))^\kappa}\,du\,dv.
\]
**直接积分给出 \(O(a^\kappa)\)**。例如 \(u\ge2v\ge2\) 时，先对 \(u\) 积分得到 \(\ll\min(v^{-1/2},\sqrt a)\)，再在 \(v=1/a\) 拆分。\(1\le v\le u\le2v\) 时，对 \(u-v\) 积分后得到
\(\ll v^{-1-\kappa}\min(1,av)^2\)；再次在 \(1/a\) 拆分。含 \(v<1\) 的部分由强制因子直接积掉。加上 (4) 即证 (1)。无强制素数时，高频块仍可积；低频固定在 \(1/L\) 以下，\(s_k>1\) 层的振幅由 \(\log p_{\min}/L\) 控制，\(s_k=1\) 层保留权重 \(1\)。

## 独立的次临界对照

固定 \(\theta_1<1/2\)，再取 \(\eta+2\theta_1<1\)。若 \(h\le K^B\)，则可完全绕开实频率证明
\[
 \sum_{\substack{k\in I\\p\mid k}} B_h(k)W_R(k)
 \ll e^{CS(h)}\frac{K}{p}\frac{1+\log p}{L^{3/2}} .
\tag{5}
\]
证明是将 \(B_h(pn)\) 在 \(p\) 之外展开为非负平方自由除数和 \(\sum_{m\mid n}b(m)\)，其中普通素数 \(b(r)=O(1/r)\)，共同素数 \(b(r)=O(1)\)。在 \(m\le K^\delta\) 上展开两份振幅，逐项使用实际地板计数。总误差为 \(K^{2\theta_1+\delta+o(1)}\)，可取 \(\delta>0\) 使其比 \(K/p\) 小固定幂。大 \(m\) 用 \(m^\sigma\) 支付，因为 \(\prod_r(1+b(r)r^{\sigma-1})=\exp(O(L^\sigma))\)，其中 \(0<\sigma<1\) 固定；再用 \(W_R\le4^{\omega(k)}=K^{o(1)}\)。

在剩余 CRT 二次型中使用 (2)。提出 \(\prod_r(1+b(r)/r)\) 后，只在一份壳层除数中出现的素数给绝对权至多 \(b(r)/r\)，两份都出现的给至多 \(w(r)+b(r)/r\)。前者的乘积有同一个 \(m^\sigma\) 尾界。故写两除数为 \(ga,gb\) 时，可限制 \(a,b\le K^{\delta'}\) 并支付幂小尾项。此时 \(g\) 落在大对数坐标、长度至多 \(\log p\) 的壳中，公共因子的倒数箱总质量为 \(\ll e^{CS(h)}(1+\log p)/\sqrt L\)。除以 \(V(R)^2\) 即得 (5)。这个对照允许共同素数集合随 \(K\) 增长，包括移动光滑 \(h\)。

## 对移动位移分解的影响

在上一轮的矩形指数条件下，(1) 保留了第一轴对数矩所需的 \(1/p\)。对 \(p>L^2\) 的共同素数，仍可用
\(\sum_{p\mid h,\,p>L^2}1/p\ll1/(L\log L)\)，超过 \(K^\eta\) 的部分用粗倍数界。对所有 \(p\le L^2\)，在比较最终 Euler 乘积时使用与 \(h\) 无关的权 \(\prod_{r\mid s_k}(1+2/(r-1))\)，(1) 给出 \(L^{-1/16}(\log L)^C\) 的归一化异常质量。第一轴系数在 \(q\le e^{\sqrt L}\) 的比较误差及其对数矩尾仍是 \(L^{-1/2}(\log L)^C\)。因此，上一轮允许的 \(1\le h\le2X\) 范围内，得到真实矩形的**统一绝对误差**
\[
 \frac{M_{12}M_0}{M_1M_2}=\mathfrak S_Y(h)+O(L^{-1/20}).
\]
此处仍使用原来的真实换元端点及素数模数重数估计。结论只涉及两个 Selberg 平方。真实两平方布尔相关常数仍未由此改变。

