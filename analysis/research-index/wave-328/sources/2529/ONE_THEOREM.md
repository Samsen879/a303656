# Coefficient one for two-level periodic-prefix convolutions

This general finite-additive-group theorem, sharp already in the native finite test, is used solely in two circular-prefix terms of the original whole-window proof. It does not absorb transient payments and gives no pointwise claim. Antecedent #2526 exact head 9c6256023abadb4b874075004bc69ee6884b20ba.

**系数 \(1\) 可以覆盖所有真实循环前缀，包括一轴或两轴已经走完整圈的情形。** 证明适用于任意有限加法群上的两值前缀律。将它代入冻结整窗证明后，同一起点 \(X\ge2^{2^{30}}\) 的物理矩候选上界降到 **\(13.5020091662540089\%\)**，比 \(9/8\) 版低约 **0.700555 个百分点**。两套标尺已完整重放，系数和数值以所附复验为准。

| 付款或上界分子 | 原 \(9/8\) | 系数 \(1\) |
|---|---:|---:|
| 光滑遗漏主行 | `83029278338860035` | `81861333272489094` |
| 保留导子前缀平方 | `52543370829943592` | `46705769302484277` |
| 安全矩整窗分子 | `142057755979009377` | `135052209385179120` |
| 物理矩整窗分子 | `142025638256370346` | **`135020091662540089`** |

各数均以 \(10^{18}\) 为刻度。完整 \(Q,Q_I\)、AP 余量、signed 终段、全尾付款和低段扫描沿用冻结输入。每个标签仍按原重数保留两端 \(X-\sigma,2X-\sigma\)，实际分母仍为 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。

### 首圈旧断点的修补

在旧式 (1) 的 \(r=n/m\) 处，把最后的最小值用 \(r\) 上包后，差值其实是
\[
(n-r)A,\qquad A=1/n-2+mn .
\]
对称取 \(m\ge n\)。若 \(A\ge0\)，该上包已经足够。若 \(A<0\)，则 \(1/2<n\le m\)。改用最后一个最小值的线性上包 \(r(1-m)+(1-n)\)，差值乘 \(m\) 后至多为
\[
-\big[(1-2m)(1-2n)+mn(m+n-3mn)\big].
\]
括号关于 \(m\) 凹，在 \(m=1/2,1\) 的值分别为 \(n(1-n)/4\) 和 \((1-n)(2n-1)\)，均非负。根线程给的例子中，粗上包为 \(42/125\)，保留实际最小值后为 \(21/125<1/3\)。

其余断点也通过正确差值核对。在 \(m+n\le1,\ r=1\) 可取 \(n\le m\)，故 \(n\le1/2\)，使用 \((n-r)A\le0\)。在 \(r=(1-n)/m\)，若 \(n\le1/2\) 同理；若 \(n>1/2\)，第一个最小值取 \(r/n\)，差值至多为 \((1-m)[(1-n)(2-mn)-1]/m\le0\)。交换两轴即覆盖 \(r=n/(1-m)\)。所以旧首圈系数 \(1\) 和基于它的 \(9/8\) 证书均成立。

### 新证明覆盖已完成整圈

令 \(P,Q\) 为大小 \(a,b\) 的完整支持上的均匀律，\(U,V\) 分别为两个子集上的均匀律。证明以下更一般的结论：
\[
\mu=(1-\alpha)P+\alpha U,\qquad
\nu=(1-\beta)Q+\beta V,\qquad 0\le\alpha,\beta\le1
\quad\Longrightarrow\quad
\|\mu*\nu-P*Q\|_2^2\le \|\mu-P\|_2^2+\|\nu-Q\|_2^2.
\tag{1}
\]
真实循环走 \(q\) 整圈再走比例 \(m\) 的余段时，\(\alpha=m/(q+m)\)，因此所有实际长度都落在 (1) 内。

**先证 \(\beta=1\)。** 设两个子集的相对大小为 \(m,n\)，写 \(v=1-n,\ d=1-m,\ r=a/b,\ h=\alpha\)。乘 \(ab\) 后，卷积差是把配对网格上的密度差推到加法纤维。一个纤维中每行、每列至多选一个点。按网格密度差的正负部计价，两部总质量相等，其平方交叉项非正。

若 \(h\le v\)，只有 \(V\) 的列可能产生正项。正质量为 \(v\)，按 \(b\) 归一化的单纤维正、负容量分别至多为 \(rv/n,r\)。所以 \(a\|\mu*V-P*Q\|_2^2\le rv/n\)，已经由第二轴付款覆盖。

若 \(h>v\)，正质量为 \(e=mv+hd\)，令 \(k=(h-v)/n\in[0,1]\)。按 \(b\) 归一化，正负的单纤维容量分别至多为
\[
P_r=\frac{e}{mn}\min(rm,n),\qquad
N_r=\min(r,v)+k\min((r-v)_+,rd,n).
\]
正项只能来自两个子集的交格。负项中，\(V\) 外的列每格权 1，\(V\) 内且 \(U\) 外的格权 \(k\le1\)。把权 1 的列先用足，余下的行容量就是负部式中的 \((r-v)_+\)。因此只需证
\[
h^2d/m+rv/n-e(P_r+N_r)\ge0 .
\tag{2}
\]

这是 \(r\) 的分段线性式。除 \(0,+\infty\) 外，断点只有 \(v,n/m\)，以及 \(v\le m\) 时的 \(v/m,n/d\)，或 \(v\ge m\) 时的 \(1\)。在相应参数区间代入正确分支，得到下方驱动中的 16 行。每行乘正因子 \(mnd(1+m)^4\)，再把三个参数区间映射到单位立方，得到多项式。驱动精确核查了 **1,652 个 Bernstein 系数**，全部非负。此处是有限代数证书，不是对连续参数取样。

**再沿共同振幅缩放。** 记 \(s=\max(\alpha,\beta)>0\)，\((u,w)=(\alpha/s,\beta/s)\)。令
\[
A=(U-P)*Q,\quad B=P*(V-Q),\quad C=(U-P)*(V-Q).
\]
沿这条射线，平方误差除以 \(s^2\) 后是 \(\|uA+wB+suwC\|_2^2\)，关于 \(s\in[0,1]\) 凸。在 \(s=1\)，至少一轴是均匀子集，已由边界证明覆盖。在 \(s=0\)，完整加法纤维上的条件 Jensen 和两个中心化输入的零交叉矩给出 \(u^2\|U-P\|_2^2+w^2\|V-Q\|_2^2\) 的上界。两端均付清，乘回 \(s^2\) 即得 (1)。

因此首圈切换可直接按每个 \(X\) 的真实长度处理。原非单位瞬态混合继续单列付款，周期分解始终在完整导子上进行。整窗只将光滑遗漏循环项的 \(9/8\) 换成 \(1\)、保留前缀循环项的 \(9\Phi/16\) 换成 \(\Phi/2\)。精确原生复验另有 **21,932** 个前缀对，包括整圈后余段，最大平方比为 1。通用结论来自上面的纤维与代数证明。参见定理索引 #787 的 Wave 308。



### Coverage of the finite algebraic certificate

Write d=1−m and n=1−v. In the negative capacity, for r≤v the value is r. For r>v, if v≤m, the three possible minimum terms are r−v, rd and n in that order, transitioning at r=v/m and r=n/d. If v≥m, only r−v and n occur, transitioning at r=1. The positive capacity changes at r=n/m. This gives exactly the five breakpoint types used by the driver. Within the n/m type, r≤v precisely at v≥1/(1+m); when r>v, compare m and v to 1/2 and use v=1−m for the remaining transition. The rows cover both sides of each closed transition. For m=1 or n=1 an input equals its full law and Young suffices; h=v is the common boundary of the two sign cases. At r=0 the gap (2) is nonnegative, and its eventual slope is v/n≥0. These cuts prove that the Bernstein certificate covers the continuous domain, not just selected samples.

Exact replay:

    python3 -B replay_L20_one.py --certificate
    python3 -I -B replay_L20_one.py --native replay_L20_fibers.py replay_L20_cycle.py
    python3 -I -B replay_L20_one.py replay_L20_fibers.py replay_L20_cycle.py replay_L20_ranked.py replay_L20_prefix.py replay_L20.py /path/to/research-index
