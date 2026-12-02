# A common-phase selector gives a 228 ppm actual-integer exception bound

For the equation n = a² + b² + 3ᶜ + 5ᵈ in nonnegative integers, in the actual interval X < n ≤ 2X the upper limiting exception proportion is strictly below 228/10^6. In every fixed class mod 216 it is strictly below 231/10^6. This is not a finite count, an effective threshold, a zero-density result, or a pointwise proof.

The detailed proof below records the selector and tail as distinct inputs. It uses the pinned analytic transfers of #208 and #212; the numerical replay does not reprove those transfers. No stronger unweighted two-point claim is used.

### 固定输入与预期输出

- **#166 几何与有限顺序证书**固定在 `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`。脚本从该提交读取 `sf35803_rows.json.gz`、`sf35803_extension_certificate.json.gz`、`independent_extension35803_check.py` 和 `refined17_robust_independent.py`。 [冻结目录](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665)
- **真实整数转移**使用 #208 的固定版本 `44bbb5b97bad5ff75649cb48895be9ed92d0f390` 和 #212 的固定版本 `6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60`。这是解析输入，有限程序复验的是几何和数值证书。 [#208 冻结版](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390) · [#212 冻结版](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60)

| 复验项 | 精确输出 |
|---|---:|
| 条件逆矩乘积的上取整分子，分母 \(10^{40}\) | `11347356755922202906345218847573656980115` |
| 五行之后的条件逆矩因子 \(K\) | `15007470831624601/14371504259765625` |
| \(35801<p\le10^7\) 的惯性行数 | `330484` |
| 有限尾向上取整分子，分母 \(10^{24}\) | `10980334048499900119` |
| 无限阶数和上界 \(W\) | `15305854750480927/11192360000000000000` |
| 完整系数尾向上取整分子，分母 \(10^{18}\) | `272962975397210` |
| 全局、最坏格概率上界向上取整分子，分母 \(10^{18}\) | `227803047565269 230534015944024` |

最坏格恰为全部 18 个 \(r\equiv11\bmod12\) 的格。

### 最小证明

**共同目标与五行选择。** 固定低目标格 \(r\bmod216\)。36 个相位写作 \(c=c_0+2u,\ d=d_0+18v\)。所有行共用同一对 Haar 指数 \(u,v\)，不同素数的目标坐标独立。模 \(27\) 的最终 \(3^c\) 为零，保留 ternary 余量为单位或 \(9,18\bmod27\) 的相位。对高惯性素数，\(9\) 和 \(5^{18}\) 的阶均为奇数。积分 \(u\) 的二进部分时，\(9^u\) 均匀遍历固定模 \(8\) 类的提升，所以对每个相位得到精确的低核 \(\kappa=(1,2,2,0,1,2,0,0)\)。再保留 \(\kappa_\phi>0\) 的相位，记集合为 \(J_r\)。低三进 Gaussian 核为 \(4/3\)。由 #212 分裂坐标投影，真实 Gaussian 终端 \(H\) 的零事件蕴含
\[
0=H^-\ \ge\
\frac1{24}\prod_{p\equiv3(4)}(1-p^{-2})
\sum_{\phi\in J_r}\kappa_\phi S_\infty^\phi .
\]
这里 \(S_y^\phi\) 是仅按 \(7\le p\le y\) 的惯性行筛掉标签命中后，以 \(\prod(1-1/p)\) 归一化的存活质量。

前五行 \(B=(7,19,31,11,71)\) 的共同目标数为 \(M=3220063\)，指数盒为 \(315\times5\)，归一化分子为 \(2268000\)。对每个共同目标 \(t\)，选择使存活数 \(k_\phi(t)\) 最大的相位，平局取字典序首项，之后冻结。故冻结后的种子倒数期望为
\[
K_r=\frac{1575\cdot2268000}{M^2}
       \sum_{t\bmod M}\frac1{\max_{\phi\in J_r}k_\phi(t)} .
\]
程序先计算各相位的 *共同* 五维地址，再逐个目标取最大值。

**条件逆矩与完整尾。** 普通步骤中，若新行模数为 \(p\)，后验最大标签原子至多 \(1/q\)，则该步的逆矩因子至多 \(1+(p-q)/(p^2(q-1))\)。四个 pencil 步骤对每个旧纤维分别估计。任一非空行集的同时碰撞概率至多 \(1/\ell\)，因为其中任一行在至少一轴上读到阶为 \(\ell\) 的新位。至多两个零目标时使用轴与非零排除上界，三个以上零目标的概率至多 \((\sum 1/p)^3/6\)，并使用几何证书的全纤维存活下界。对归一化步长 \(R\) 应用 \(\mathbb E(1/R)=1+\mathbb E((R-1)^2/R)\)，再用 Jensen 混合旧纤维，即得程序中的四个条件因子。因子对任意旧后验成立，故可用于前五行选定的相位。条件 Jensen 将证书的 \(35803\) 端点转到 \(Y=35801\)，给出 \(\mathbb E(1/S_Y^\Phi\mid\mathcal F_B)\le K/S_B^\Phi\)。

对每个尾行，令 \(a_p=1/\max(\operatorname{ord}_p9,\operatorname{ord}_p5^{18})\)。将后验原子用先验原子除以旧存活质量上界，再用条件正交性，得到 \(\operatorname{Var}(S_\infty^\phi\mid\mathcal F_Y)\le C_* S_Y^\phi\)，其中 \(C_*=273/10^6\)。程序逐行上取整核对有限系数。对 \(p>T=10^7\)，用 \(\operatorname{ord}_p9=d\) 的奇阶分组，小阶的不同素数乘积整除 \(\Phi_d(9)\)，并且
\[
\log\Phi_d(9)\le\varphi(d)\log9+9/64.
\]
对 \(\sum_{d\le x,\ d\ {\rm odd}}\varphi(d)/d\) 作 Möbius 展开，利用奇数调和和与平方尾的积分界，得到 \(4x/\pi^2+\frac14\log x+\frac{751}{1000}\) 的上界（\(x\ge1000\)）。对权重 \(\min(1,D^2/d^2)\) 分部求和得到代码中的小阶项。大阶用 Brun–Titchmarsh 对 \((\log t)t^{-3/2}\) 分部求和，**保留负下端点** \(-16\pi(T;4,3)/(TD)\)。Rosser–Schoenfeld 的乘积界完成归一化。 [Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708) · [Rosser–Schoenfeld](https://doi.org/10.1215/ijm/1255631807)

条件 Cauchy–Schwarz 给出 \(\Pr(S_\infty^\Phi=0\mid\mathcal F_Y)\le (C_*/S_Y^\Phi)/(1+C_*/S_Y^\Phi)\)。再用凹性和条件逆矩，得到每格界 \(q_r=C_*KK_r/(1+C_*KK_r)\)，最后等权平均 216 格。

**实际整数与误差。** #208 给出真实加权计数 \(V_X\) 与 \(\pi H_{Q(X)}\) 的窗口均方误差 \(o(1)\)，其中 \(Q(X)=\operatorname{lcm}(1,\ldots,\lfloor\sqrt{\log\log X}\rfloor)\)。限制到任一固定模 \(216\) 切片至多放大 \(216+o(1)\)。实际余类到均匀余类的总变差误差是 \(O(Q(X)/X)=o(1)\)，而 \(H_{Q(X)}\) 在 Haar 空间中收敛到 \(H\)。因此闭集 \(\{0\}\) 的 Portmanteau 上界适用于每个切片。\(V_X=0\) 与布尔计数为零完全等价，包括余量为零的标签。这一步只传递零事件，无需增长模数的非加权 AP 渐近，也未给出有效有限 \(X_0\)。


### Details of the order-tail estimate

Let \(w(d)=\min(1,D^2/d^2)\), \(T=10^7,\ D=3833\), and \(d=\operatorname{ord}_p(9)\). If \(p>T\) is in the small-order part then \(1/p\le w(d)/T\). The distinct primes of order \(d\) divide \(\Phi_d(9)\), whose log is at most \(\varphi(d)\log 9+9/64\): in the cyclotomic product bound the correction by \(\sum_{j\ge1}(9^j-1)^{-1}\le9/64\). Since these orders are odd, set \(A(x)=\sum_{d\le x,\ d\ {\rm odd}}\varphi(d)/d\) and \(B(x)=\sum_{d\le x,\ d\ {\rm odd}}1/d\). Möbius expansion and counting odd multiples with error at most \(1/2\) give
\[
A(x)\le \frac{4x}{\pi^2}+\frac12B(x)+\frac{x}{2}\sum_{k>x,\ k\ {\rm odd}}k^{-2}.
\]
Here \(B(x)\le1+\frac12\log x\) by the decreasing integral over intervals of length 2; the last term is at most \(1/4+1/(2x)\) by that same integral from the first odd integer above \(x\). Thus for \(x\ge1000\), \(A(x)\le4x/\pi^2+\frac14\log x+751/1000\). Integrating \(A\) and \(B\) against \(2D^2t^{-3}\,dt\) from \(D\) to infinity gives the weighted sums against \(w\), yielding exactly the small-order expression in the checker.

For large order, comparison with \((\sqrt T/D)(\log p)/p^{3/2}\), then partial summation against \(\pi(t;4,3)\), gives a negative term \(-\log(T)\pi(T;4,3)/(TD)\). In the remaining integral the ratio \(((3/2)\log t-1)/\log(t/4)\) is at most \(115/73\) for \(t\ge T\), using \(\log T>16,\ \log4<7/5\). Integrating \(t^{-3/2}\) gives \(230/(73D)\). Below \(T\) the checker uses the larger of the two true orders, not the estimate based on 9 alone.

For a surviving set of old mass \(\mu(A)\), the next target's posterior atomic mass \(w_t\) is bounded by \(a_p/\mu(A)\), where \(a_p=1/\max(\operatorname{ord}_p9,\operatorname{ord}_p5^{18})\). Indeed, a fixed value of the other exponent has at most one matching residue class along the stronger axis, before restricting to \(A\). Hence the conditional variance increment of the normalized survival martingale is at most
\[
S_{\rm old}\frac{a_p}{\delta_{\rm old}\,p\,(1-1/p)^2}.
\]
Conditional orthogonality and the martingale mean identity give the full-tail bound by summing the coefficients. For \(p>T\), rewrite \(\delta_{\rm old}^{-1}\) as the full Mertens product below \(p\), times \(1/3\) for 2 and 3, times the product of \(1-1/q\) over previous split primes. The latter is bounded above by \(r_T\xi_Y\), since \(1-1/q=(1+1/q)^{-1}(1-1/q^2)\). The remaining factors are the explicit Mertens bound and \((T/(T-1))^2\), as in the verifier. This also shows why the infinite tail cannot be replaced by the finite table.

### Replay

Run `python3 -B verify_228.py /path/to/a303656` with NumPy installed, in a clone that contains the fixed #166 commit. It reads only the four pinned Git objects, intersects the five target exclusions in the same array, and checks all final rational inequalities before displaying the outputs. Root replay with the same frozen bytes matched all four upper ceilings and the worst-class list.
