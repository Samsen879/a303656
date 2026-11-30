# Eliminate five native-index Pell norm boxes with a rational real-height window

两个原生范数盒的模 \(5^8\) 基线已原样重跑并封存。**新的有理实高度门在两个盒的全部 3,473 组中，每组只留下一个 Pell 指数，而且所需的种子横坐标区间都不含整数。** 因此这次排除在枚举 Pell 种子和计算模 \(5^8\) 之前就完成了。原生指数仍是 \(J=78013467072450\)。

### 去掉 \(3M\) 的有理门

设 \(q=5^J\)、\(B=de^2\)、\(X=Bq+C\)。对同一个 \((B,\delta)\) 组保留全部实际有向 \(C\)，其中 \(\delta^2=AB-C^2>0\)。令 \(\rho=1/q\)，取其有理包络 \([\rho_-,\rho_+]\)。复验在 \(J>96\) 时用 \([0,5^{-96}]\)，其余情况用精确值。

以四个端点积夹住 \(T=2B+2C\rho\)，得到 \(0<L\le T\le U_0\)。于是
\[
V=\frac{X+\sqrt{X^2+\delta^2}}q
 =T+\frac{\delta^2\rho^2}
 {\sqrt{(B+C\rho)^2+\delta^2\rho^2}+B+C\rho}
 \in \left[L,U_0+\frac{\delta^2\rho_+^2}{L}\right]=[L,U].
\]
这一步使用实际 \(C\) 的符号和范围。用居中 Pell 种子 \(\delta/\sqrt\epsilon\le\theta_0<\delta\sqrt\epsilon\) 后，指数落入
\[
\frac{J\log5+\log(L/\delta)}{\log\epsilon}-\frac12
\ \le n\le\
\frac{J\log5+\log(U/\delta)}{\log\epsilon}+\frac12 .
\]
精确实区间的长度是 \(1+\log(U/L)/\log\epsilon\)。特别地，\(U/L<\epsilon\) 时至多有两个整数指数。程序仍对对数向外夹逼，只对中心 \(2B/\delta\) 使用级数，两端修正用 \(1-1/x\le\log x\le x-1\)。

对留下的每个 \(n\)，用定向二进舍入求 \(a\le\epsilon^n/5^J\le b\)。令 \(g=L/b,\ h=U/a\)。由于 \(\theta_0\in[g,h]\) 且种子范数为 \(-\delta^2\)，**整数种子横坐标必须落入**
\[
\left[
\left\lceil\frac{g-\delta^2/g}{2}\right\rceil,\
\left\lfloor\frac{h-\delta^2/h}{2}\right\rfloor
\right].
\]
这个终门只用有理运算。每个指数需要 \(O(\log(n+J+2))\) 次尾数乘法，复验用 192 位尾数，把二进指数单独保存。区间非空时，仍须核对实际种子和对应的 \(C\)。区间宽度可直接用 \((h-g)(1+\delta^2/(gh))/2\) 估计后续核验量。

### 原生与迁移复验

| 系数盒 | \((B,\delta)\) 组 | 不同有向 \(C\) 条目 | 原生指数下的整数种子横坐标 | \(q=5\) 独立平方数目 |
|---|---:|---:|---:|---:|
| 原 \(2\le A,B\le100\) | 954 | 2,312 | 0 | — |
| 原 \(B=661,\ \|a\|_\infty\le512\) | 2,519 | 3,307 | 0 | — |
| \(B=101,\ b=10+i,\ \|a\|_\infty\le32\) | 351 | 3,959 | 0 | 117 |
| \(B=197,\ b=14+i,\ \|a\|_\infty\le32\) | 479 | 3,970 | 0 | 94 |
| \(B=257,\ b=16+i,\ \|a\|_\infty\le32\) | 543 | 3,976 | 0 | 90 |

三个迁移盒与两个基线均不重叠。迁移盒保留全部非平方 \(N(a)\)、非共线输入。每盒在原生指数上逐组验得整数横坐标为空。在 \(q=5\) 的独立核验中，先直接用 `isqrt` 生成完整平方集合，再用逐个 \(Y_0\) 扫描的种子表和有理门重建，**逐项集合相等**。例如 \(B=101,\ a=-26+2i\) 恢复 \(24^2+7^2=25^2\)，而 \(a=1+i\) 给 \(51^2+6^2=2637\)，严格夹在 \(51^2\) 与 \(52^2\) 之间。

旧原生深度八反控 \((B,\delta,C)=(661,7590,558)\) 仍保留指数 \(1453471151205\)。新门把该组所需的 \(X_0\) 严格夹在 \(-91038935855.688\) 与 \(-91038935855.687\) 之间，因而在实整数门即被排除。


## Sharper bounds and a gapped signed-label control



令 \(q=5^J\)、\(x=B+C/q>0\)、\(t=\delta^2/q^2\)，并设
\[
V=x+\sqrt{x^2+t}.
\]
由有理化和 \(\sqrt{x^2+t}\le x+t/(2x)\)，直接得
\[
2x+\frac{t}{2x+t/(2x)}
\le V\le
2x+\frac{t}{2x}.
\]
给定 \(x\in[x_-,x_+]\)、\(t\in[t_-,t_+]\)，在两个对应角点用下界与上界，得到 \([L,U]\)。这里可用 \(q^{-1}\in[0,5^{-K}]\) 构造端点，\(K\ge J\) 时也可用精确 \(5^{-J}\)。两个单点夹逼之差至多 \(t^2/(8x^3)\)。再由 \(V\) 对 \(x,t\) 的偏导上界 \(2,\ 1/(2x_-)\)，得到
\[
U-L\le 2(x_+-x_-)+\frac{t_+-t_-}{2x_-}
             +\frac{t_+^2}{4x_-^3}.
\]
当 \(q^{-1}\) 精确时，第三项是四次量级，旧窗中未扣掉的平方根修正则是二次量级。

下面给出一个只依赖端点、指数上界和位数的候选计数。设 \(\epsilon=p+r\sqrt d>1\)、\(s=\lceil\sqrt{2p}\rceil\)、\(R=U/L\)。先以有理对数夹逼得到一个含 \(H\) 个整数指数的区间，最大非负指数为 \(N\)。其未加数值外扩的长度为 \(1+\log R/\log\epsilon\)，同时所有真实指数满足
\[
n\le 3J+\max(0,\lceil\log_2(U/\delta)\rceil)+2.
\]
对 \(w\ge2\) 位定向尾数，置 \(M=4N+2J+4\)、\(\gamma=4M2^{-w}\)。若 \(\gamma<1\)，则整个组的规范种子横坐标候选数至多
\[
\boxed{\displaystyle
H\left(1+\left\lfloor
\delta s\left(1-\frac{1-\gamma}{R}\right)
\right\rfloor\right).}
\]

证明如下。一次定向舍入的乘性误差由 \(1+4\cdot2^{-w}\) 及其倒数包住，初始单位的根式夹逼与尾数归一合计也在这个界内。把二进幂展开成乘法树，每侧的 \(\epsilon^n/5^J\) 至多累计 \(2n+J+2\) 个这样的因子。两侧的比值至多 \((1+4\cdot2^{-w})^M\le(1-\gamma)^{-1}\)，末步用二项式系数上界 \(\binom Mi\le M^i\)。因此反推出的正实种子区间 \([g,h]\) 有 \(h/g\le R/(1-\gamma)\)。将其与 \([\delta/s,\delta s]\) 相交后，横坐标函数 \(f(z)=(z-\delta^2/z)/2\) 的跨度满足
\[
f(h)-f(g)=\frac{h+\delta^2/g}{2}(1-g/h)
 \le\delta s\left(1-\frac{1-\gamma}{R}\right).
\]
特别地，右侧小于 1 即保证每个指数至多检查一个整数横坐标。该上界仍允许区间命中而实际标签失败，也没有声称固定 \(w\) 对任意 \(J\) 足够。

### \(B=401\) 的实际标签缺口

以下代码调用已解包的 `rational.py`。它直接检查三个高斯范数，只把两条外侧标签交给窗口算法。中间标签是已知平方，用来核验为何必须保留实际有向 \(C\)。




两个横坐标恰是规范化区间的端点 \(\pm\delta\sqrt{(p-1)/2}\)。对应的实种子区间取 \([\delta/\sqrt\epsilon,\delta\sqrt\epsilon)\)，所以只保留负端点。这个控制验证了两侧夹逼、半开端点去重和最终标签判定三个步骤。五盒原结论及原生三标签的普通高度问题都维持原来的量词。
## Reproduce

Run `python -I -B baseline.py`, `python -B rational.py`, and `python -B b401_control.py`. These three commands were independently replayed from the frozen sources. `baseline.py` SHA-256 `2152bce7c47836052497d05160114300b55559f5c94403ce6796e77096e48170`; `rational.py` SHA-256 `a86efe9e39b67e4fddc83acbf9af74e7dbf5cc34c7f03e408b64f6400b8b4907`. Nonnegative exponent truncation in the replay applies to these parameter windows; the general outward interval itself controls either sign. Does not solve the original three-tag ordinary-height case.
