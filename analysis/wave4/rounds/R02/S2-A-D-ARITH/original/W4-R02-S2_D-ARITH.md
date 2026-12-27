# A303656 · Wave 4 R02 S2 · D-ARITH

## 1. 结果与范围

**PROVED（本槽候选）** 固定一轮 $\ell$，式 (1) 把该轮的倒数阶质量夹在一个明确的剩余和与这个和加显式误差之间。它分别处理大 $\ell$ 中最大阶指数可随 $H_p$ 增长的素数，以及固定小 $\ell$ 中任意大的素数。第 3 轮尤其重要。在同一奇偶类 $c=(1,0)$ 中，对所有 $\operatorname{top}(p)=3$ 的素数同时取 $z_p=0$，每个 fibre 的实际权重恰为 $1/H_p$。因此在这一轮，对四类一致的标量质量估计必须控制真实的倒数阶和。

**UNRESOLVED** 剩余和涉及两阶相近、共同指数含有大因子、两个底数在给定尺度内又没有乘法关系的素数。对指数中最大的素因子还能同时筛两条一次式。本文没有得到这个和在未截断范围上的有效数值上界。建议 D-ARITH 为 **PARTIAL**。

**PROVED（本槽候选的一个特例）** 对整个自然子族 $p=2\cdot3^r+1$（不限 $H_p$），§4 的整数计数给出 $r>n$ 的质量至多 $6/(5n^2)$。在 $X=10^7$，对所有满足 $m^8\le H$ 的第 3 轮素数，一个 217 项的精确前缀加几何级数给出宽度小于 $10^{-13}$ 的实际质量区间。条件没有给 $(p-1)/(2H)$ 施加固定上限。把所有 $p=2\cdot3^r+1$ 也并入，在同一窗口外的实际总质量仍小于 $10^{-5}$。以下讨论的是原周期环面上的单轮一阶质量。D-CRIT 的未截断 distorted second moment、一般的 (N) 与 A303656 原猜想仍开放。新证明没有独立 mathematical referee 或人工审查。

以下数值全指 $p>10^7$、$\operatorname{top}(p)=3$，各行下界均为 $L=3^{-16}+3^{-17}+3^{-30}$。行与行有交集，不能将它们的质量直接相加。

| 本轮素数条件 | 已证明的上界，或与 $L$ 的最大差值 |
|---|---:|
| $m=1$ | 上界与 $L$ 之差 $<8\cdot10^{-16}$ |
| $m^8\le H$ | 上界与 $L$ 之差 $<10^{-13}$ |
| $m^8\le H$ 或 $p=2\cdot3^r+1$ | 上界 $<10^{-5}$ |
| $(p-1)/2=3^\alpha5^\beta$ | 上界 $<131/1000$ |
| 全部 $p$ | 一致上界仍缺，精确的待估级数见 (6) |

## 2. 单轮不等式

**PROVED（命题，含以下定义）** 令 $\ell$ 为奇素数，$X\ge2$ 为实数，$K,J,\lambda$ 为整数，满足 $K\ge0$、$J\ge1$、$\lambda\ge1$。令 $V$ 为任意有限个互异素数 $p>X,\ p>3,\ p\equiv3\pmod4,\ \operatorname{top}(p)=\ell$ 的集合，且 $c\in\{0,1\}^2$。对数 $\log$ 均为自然对数，$\log_2$ 另行标出。

定义 $\operatorname{top}(p)$ 为 $\operatorname{lcm}(h_3,h_5)$ 的最大素因子，并记 $h_3=\operatorname{ord}_p9,\ h_5=\operatorname{ord}_p25$。本报告同时用到下列两个指数。

| 记号 | 定义 | 用途 |
|---|---|---|
| $H,b,D$ | $\max(h_3,h_5),\ \min(h_3,h_5),\ \operatorname{lcm}(h_3,h_5)$ | 最大阶、较小阶、共同周期 |
| $m$ | $(p-1)/(2H)$ | 按最大阶分组后的指数 |
| $I$ | $(p-1)/(2D)$ | 在平方子群内，由 $9,25$ 生成的子群的指数 |
| $e_H,v$ | $\ell/\gcd(\ell,H),\ m/e_H$ | $p=1+2He_Hv$ 中的整数参数 |

由于 $h_3,h_5\mid(p-1)/2$，$m,I$ 都是正奇数，$m=(D/H)I$。至少一阶被 $\ell$ 整除，所以 $\ell\mid Hm$，$v$ 为正整数。容许 $\ell\nmid H$。为核对 $I$ 的群论含义，对 $D$ 的每个完整素数幂 $q^a$，取达到该深度的生成元的一个阶为 $q^a$ 的幂。这些元素交换，阶两两互素，故它们的乘积阶为 $D$（一个因子可通过将乘积取其他因子阶的乘积次幂来隔离）。生成子群中每个元素又都是 $x^D=1$ 的根，至多有 $D$ 个，故该子群恰有 $D$ 个元素。记
$$
A(V)=\sum_{p\in V}\frac1{H_p},\qquad
w_p^c=\max_{z\in\mathbb F_p}\frac{|F_p^c(z)|}{h_3h_5},\qquad M_c(V)=\sum_{p\in V}w_p^c.
$$
这里的原周期 fibre 由 $3^{c_1}9^u+5^{c_2}25^v=z\pmod p$ 在 $(u,v)\in\mathbb Z/h_3\times\mathbb Z/h_5$ 中的解构成。固定一行，第二个幂遍历不重复的剩余类，和方程至多有一个解。对列也成立。因此每个 fibre 至多有 $b$ 个点，$M_c(V)\le A(V)$，对零目标同样有效。

这正是 lane 字典在原始均匀测度下给出的标量。在任意有限周期环面上，两坐标的总周期分别为相应 $h_3,h_5$ 的公倍数。映到模 $h_3,h_5$ 的每个指数对恰有相同数目的原像。按较低的 prime 坐标把这些点分组，先在新坐标中求相对计数，再用均匀测度对较低坐标平均，便得到 $|F_p^c(z_p)|/(h_3h_5)$。更高坐标不改变这个 fibre。这里的等式是对全部较低状态的平均；对给定的单个状态或由早期 targets 改变过的测度还需要别的估计。

以下参数全部显式。令 $s$ 为不超过 $\ell$ 的奇素数个数，$j(u)=\lfloor\log_2u\rfloor$。对 $j\ge1$ 置
$$
L_j=1+\lceil\log_2(j+1)\rceil,\quad T_j=\lambda(j+1)^s L_j^2,\quad
y_j=\max\{\ell,\lfloor\sqrt{j+1}\rfloor\},\quad
P_j=\prod_{\substack{3\le q\le y_j\\q\ {\rm prime}}}
 \left(1+\left\lfloor\frac{T_j-1}{j(q)}\right\rfloor\right),\quad
W_j=\frac{2^j}{\lambda(j+1)^2P_j}.
$$
记 $g(v)=1+\lfloor j(v)/2\rfloor$。这些参数可用整数位数和整除计算。令 $r_J=\lceil\log_2(J+1)\rceil$，令 $R_y(n)=\prod_{q>y}q^{v_q(n)}$，乘积只取素数。再令
$$
E_\ell=\prod_{\substack{3\le q\le\ell\\q\ {\rm prime}}}(1-q^{-1})^{-1},
\qquad a(k)=\left\lfloor\frac{k+1}{2}\right\rfloor,\qquad
B_\ell(K)=E_\ell\left[
\frac{a(K)}{\ell}+\left(1-\frac1\ell\right)a(\lfloor K/\ell\rfloor)\right].
$$

为保留实际窗口，令 $\mathcal H_\ell$ 是所有只含奇素因子 $q\le\ell$ 的正整数（含 1），$U_\ell(x)=\sum_{n\in\mathcal H_\ell,\ n\le x}1/n$。定义
$$
 B_\ell(K;X)=\sum_{\substack{1\le a\le K\\a\ {\rm odd}}}
 \frac{E_\ell-U_\ell((X-1)/(2a t_a))}{t_a},\qquad
 t_a=\frac{\ell}{\gcd(\ell,a)}.
$$
前缀 $U_\ell$ 是有限有理和。省略这个前缀给出较宽的 $B_\ell(K)$。两者在 $K=0$ 时都为零。给定整数 $k\ge0$，若 $k<\ell$，还可利用候选 $p$ 的素性。取 $t=\lceil\log_2\ell\rceil$ 和
$$
 B^*(k)=\min\left\{B_\ell(k;X),\
        \frac{k}{\ell}\left[52\bigl(1+\lceil\log_2(1+2t^2)\rceil\bigr)+8\right]\right\}.
$$
若 $k\ge\ell$，取 $B^*(k)=B_\ell(k;X)$。写 $\chi_\ell=\lceil\log_2 E_\ell\rceil$ 和 $d_\ell=2t(\chi_\ell+1)$。定义要先处理的子族 $\mathcal L$ 及其价格 $B$ 如下。

| 参数 | $p\in\mathcal L$ 的条件 | $B$ |
|---|---|---|
| $0<2K<\ell$ | $m^{d_\ell}\le K^{d_\ell}H$ | $B^*(2K)+20K/\ell$ |
| 其余情况（包括 $K=0$） | $m\le K$ | $B^*(K)$ |

第一行的指数上限随 $H$ 增长，价格至多 $\frac{K}{\ell}[104(1+\lceil\log_2(1+2t^2)\rceil)+36]$。作为 $\ell$ 的函数，每单位 $K$ 的系数为 $O((1+\log\log\ell)/\ell)$，且对 $p$ 没有上限。

再定义 $n_X=\max(\{\lambda\}\cup\{r\ge1:2\cdot5^r+1\le X,\ r\in\mathbb Z\})$。只在 $\ell=3$ 时，按唯一分解写 $(p-1)/2=d\,3^\alpha5^\beta$，其中 $(d,30)=1$，$r=\alpha+\beta$。置
$$
 w_d=\min\{w\in\mathbb Z_{\ge1}:3^{2w}\ge(2d)^3\},\qquad
 f(1)=1,\qquad f(d)=2^{j(d)}j(d)(j(d)+1)\quad(d>1).
$$
当 $r>n_X w_df(d)$ 时给该素数加上标记。其他轮不加标记。这里 $d$ 是 $p-1$ 的一个余因子，可以随 $r$ 增长。它和按阶定义的指数 $m,I$ 含义不同。

最后令 $U_j$ 为满足 $32\lambda L_j^2u^3\le2^j$ 的最大非负整数 $u$。写 $\rho(p)$ 为模 $p$ 的最短非零乘法关系长度，即在 $9^a25^b\equiv1\bmod p,\ (a,b)\in\mathbb Z^2\setminus\{(0,0)\}$ 中取 $\min\max(|a|,|b|)$。负指数取模逆元，集合非空，因为包含 $(h_3,0)$。

为使用 $p=1+2He_Hv$ 中 $v$ 的素因数，若 $v>1$，写 $Q$ 为 $v$ 的最大素因子、$a=v/Q$。定义
$$
 \eta(1)=2,\quad \eta(a)=2^{j(a)}j(a)(j(a)+1)\quad(a>1,\ a\ {\rm odd}),\qquad
 J_\ell(a)=1024E_\ell^2 (a/\varphi(a))^2+160 .
$$
约定 $\varphi(1)=1$。把 $S(V)$ 定义为 $p\notin\mathcal L,\ b<2^J$ 的倒数阶和。把 $Z(V)$ 定义为 $p\notin\mathcal L,\ b\ge2^J$ 中没有上述标记且同时满足以下条件的倒数阶和。此处 $j=j(H),\ i=j(b)$。
$$
 vT_j>Hg(v),\qquad
 H j(p)<bT_i,\qquad
 R_{y_j}(I)>W_j,\qquad \rho(p)>U_j,
$$
$$
 \text{并且当 }v>1\text{ 时，}\qquad
 \eta(a)J_\ell(a)\,Q\,T_j>H g(Q)^2. \tag{*}
$$

所有出现的倒数阶和均限制在 $p\in V$。本槽的单一估计为
$$
\boxed{\quad
 S(V)+Z(V)\ \le\ A(V)
 \le S(V)+Z(V)+B
 +\frac1\lambda\left(\frac{16E_\ell+12}{r_J}+\frac1J\right)
 +\mathbf1_{\ell=3}\,\frac{3}{n_X}.
 \quad} \tag{1}
$$

式 (1) 的误差和预算全是有理数。给定 $\lfloor X\rfloor$ 即足以处理窗口条件，(*) 可用整数分解、模幂和整数比较判定。它也容许对 $A,S,Z$ 三个和中的同一素数一致地把 $1/H_p$ 换为任意 $\gamma_p\in[0,1/H_p]$。理由是 §3–5 只对被删去的非负项使用上界，已保留的项逐个相等。取 $\gamma_p=w_p^c$ 就得到真实单类质量的同一误差。取 $K=0$ 会使 $B=0$。当 $b<2^J$ 时，$p$ 整除 $9^b-1$ 或 $25^b-1$，所以 $p<25^{2^J}$。因此 $S$ 涉及显式有限区间，$X\ge25^{2^J}$ 时它为空。若不分解整数，也可用 $S(V)\le J^s\log225/\log X$。确实，按 $b$ 分组，组内各异素数的乘积小于 $225^b$，每项 $1/H\le1/b$，而每个光滑 $b<2^J$ 的 $s$ 个素数指数各有至多 $J$ 个选择。给定 $X$ 可在这个界与实际有限计数之间选用。式 (1) 对所有有限 $V$ 统一，取上确界时两端只含非负和。

特别取 $J=1,K=0$。两个阶都是大于 1 的奇数，因为 $p>3$ 不能整除 $9-1=8$ 或 $25-1=24$。所以 $S(V)=B=0$。从指定的 $X$ 起，对每个有限 $V$，删去上述标记后，$Z(V)$ 与 $A(V)$ 的**差至多 $(16E_\ell+13)/\lambda+\mathbf1_{\ell=3}\,3/n_X$**。对全体素数理解为被略去的非负项之和。给定精度 $\varepsilon>0$，取整数 $\lambda\ge(16E_\ell+16)/\varepsilon$ 即可，因为 $n_X\ge\lambda\ge1$。增大 $\lambda$ 放宽 (*)，同时把更多有限形状留给 $Z$，实际全轮质量不会因此减小。

下表给出 (1) 中每项误差的来源。证明允许在各行分别放宽计数范围。

| 剔除条件 | 整个单轮的倒数阶预算 |
|---|---:|
| $p\in\mathcal L$ | $B$ |
| $vT_j\le H g(v)$ | $(16E_\ell+2)/(\lambda r_J)$ |
| $v>1$ 且 $\eta(a)J_\ell(a)QT_j\le H g(Q)^2$ | $1/(\lambda r_J)$ |
| $Hj(p)\ge bT_i$ | $8/(\lambda r_J)$ |
| 在上述与 $p$ 大小有关的条件处理后，$R_{y_j}(I)\le W_j$ | $1/(\lambda J)$ |
| $\rho(p)\le U_j$ | $1/(\lambda r_J)$ |
| 第 3 轮，$r>n_X w_df(d)$ | $3/n_X$ |

含壳指标的各行是在 $b\ge2^J$ 后应用。$S$ 与 $Z$ 两项保留在两侧。

## 3. 大 top，与最大阶一起增长的指数

**PROVED（大 top 中不限制指数的部分）** 固定正整数 $T$。对于至少一阶等于 $a\ell$、$a\le T$ 的素数，按这个阶分组。$a$ 是奇数，每个这样的 $p$ 都整除 $(9^{a\ell}-1)(25^{a\ell}-1)$，有 $p\ge2a\ell+1$ 和 $H\ge a\ell$。故同一 $a$ 中的质量至多 $\log_2 225/\log_2(2a\ell+1)$。两阶都满足时可在上界中重复计数，于是这一部分的总质量至多
$$
 \frac{8a(T)}{1+j(\ell)},\qquad a(T)=\lfloor(T+1)/2\rfloor .
$$
此处不限制 $p,m,I$ 的上限。尤其 $H\le T\ell$ 的本轮素数全部在内，因为至少有一个阶被 $\ell$ 整除。取 $T=\lfloor\sqrt{1+j(\ell)}\rfloor$ 就得到随 top 衰减的完全显式预算。它与后面的指数条件互补，可直接用于 (1) 留在 $S+Z$ 中的相应素数。

同样，不论 $\ell$ 是否整除较小阶，对 $b\le T$ 的全部素数，用 $H\ge\ell,\ p\ge2\ell+1$ 按 $b$ 分组，得到上界 $8a(T)^2/[\ell(1+j(\ell))]$，因为所有不超过 $T$ 的正奇数之和为 $a(T)^2$。例如 $T=\lfloor\sqrt\ell\rfloor$ 也给出衰减。对式 (1) 的有限项 $S$ 可取 $T=2^J-1$，再与 §2 的窗口上界取小值。

**PROVED（式 (1) 的有界指数项）** 先固定一个正奇数 $m\le K$。因 $\ell\mid Hm$，有 $H=t_m n$，其中 $n\in\mathcal H_\ell$。又 $p>X$ 强制 $n>(X-1)/(2mt_m)$。每个 $n$ 至多给出一个 $p=1+2mt_mn$。故在每个 $m$ 上把 $1/H$ 相加，再把 $m$ 相加，得 $B_\ell(K;X)$。这个尾数可通过有限前缀和 Euler product 精确计算，无需知道所列候选哪些为素数。

固定 $H\in\mathcal H_\ell$，每个 $m$ 只给出一个候选 $p=1+2Hm$。当 $\ell\mid H$，正奇数 $m\le K$ 共有 $a(K)$ 个。当 $\ell\nmid H$，必须有 $\ell\mid m$，共有 $a(\lfloor K/\ell\rfloor)$ 个。由有限个几何级数的乘积，
$$
 \sum_{H\in\mathcal H_\ell}H^{-1}=E_\ell,\qquad
 \sum_{H\in\mathcal H_\ell,\ \ell\mid H}H^{-1}=E_\ell/\ell.
$$
故 $m\le K$ 的全部贡献至多 $B_\ell(K)$，对 $p$ 没有上限要求。遗漏 $\ell\nmid H$ 这支会漏计真实素数，§8 的 $p=271$ 就在这支。

特别地，$\ell>K$ 时此项至多 $a(K)e^3(1+\log\ell)/\ell$。为核对常数，置 $\delta=1/\log\ell$，$E_\ell(u)=\prod_{3\le q\le\ell,\ q\ {\rm prime}}(1-q^{-u})^{-1}$。展开 $-\log(1-x)$ 并用 $1-e^{-x}\le x$ 可得
$$
 \log\frac{E_\ell(1)}{E_\ell(1+\delta)}
 \le \delta\sum_{3\le q\le\ell,\ q\ {\rm prime}}\frac{\log q}{q-1}
 \le\frac{3\delta}{\ell}\log(\ell!)\le3.
$$
中间一步用 $q/(q-1)\le3/2$，$\lfloor\ell/q\rfloor\ge\ell/(2q)$，并将每个 $q$ 对 $\ell!$ 的贡献至少计 $\lfloor\ell/q\rfloor$ 次。最后 $E_\ell(1+\delta)\le\sum_{n\ge1}n^{-1-\delta}\le1+1/\delta$。这给出了大 $\ell$ 时的实际衰减，适用范围是 $m\le K$。任意大指数的同轮素数仍由 (*) 等项处理。

**PROVED（$B^*(K)$ 的大 top 改进）** 设 $1\le K<\ell$。此时 $\ell\mid H$。每个正奇数 $m\le K$ 只需考虑 $H=\ell n,\ n\in\mathcal H_\ell$ 与 $p=1+2m\ell n$。取 $t=\lceil\log_2\ell\rceil,\ Y=2^{2t^2},\ \delta=1/(2t)$。当 $n>Y$，对应的 $n$ 的倒数和至多 $2^{-t}E_\ell(1-\delta)\le8$。为验证常数，对 $1-\delta\le u\le1$ 和奇素数 $q\le\ell$ 有 $q^\delta\le\sqrt2<3/2$，故 $q^u-1\ge2q/3-1\ge(q-1)/2$。因此
$$
 \log\frac{E_\ell(1-\delta)}{E_\ell(1)}
 =\int_{1-\delta}^1\sum_q\frac{\log q}{q^u-1}\,du
 \le2\delta\sum_q\frac{\log q}{q-1}\le6\delta\log\ell\le3\log2 .
$$
这里的两个和只取 $3\le q\le\ell$ 的奇素数。又 $E_\ell\le\prod_{a=2}^\ell a/(a-1)=\ell\le2^t$，$Y^{-\delta}=2^{-t}$。这就证明了上述尾界。

当 $n\le Y$，舍去 $n$ 的光滑限制，但保留 $1+An$ 为素数，其中 $A=2m\ell$，$C=A/\varphi(A)\le3m/\varphi(m)$。§5 证明对所有实数 $x\ge1$，这些 $1\le n\le x$ 的个数 $D_A(x)$ 至多 $(8C+4)x/(1+\log x)$。于是逐项积分 $1/n=1/Y+\int_n^Y x^{-2}\,dx$ 得
$$
 \sum_{\substack{n\le Y\\1+An\ {\rm prime}}}\frac1n
 =\frac{D_A(Y)}Y+\int_1^Y\frac{D_A(x)}{x^2}\,dx
 \le(8C+4)\bigl[1+\log(1+\log Y)\bigr].
$$
括号至多为 $1+\lceil\log_2(1+2t^2)\rceil$。为对 $m$ 求和，展开
$m/\varphi(m)=\sum_{d\mid m}\mu^2(d)/\varphi(d)$。正奇数 $m\le K$ 中，任意奇数 $d$ 的倍数至多 $K/d$ 个。因此
$$
 \sum_{\substack{m\le K\\m\ {\rm odd}}}m/\varphi(m)
 \le K\prod_{q\ge3,\ q\ {\rm prime}}(1+1/[q(q-1)])
 \le K\exp\left(\sum_{a=3}^{\infty}\frac1{a(a-1)}\right)
 =K e^{1/2}<2K .
$$
所以 $\sum_m(8C+4)\le52K$。将每个 $m$ 的 $n>Y$ 部分再计至多 8，最后乘以 $1/\ell$，得到 $B^*(K)$ 中第二个可选有理上界。$Y$ 只用于证明，计算该上界只需 $\ell$ 的位数。

**PROVED（为何也能处理无界的 $m$）** 当 $0<2K<\ell$，令 $Y_1=2^{d_\ell}$。若 $H\le Y_1$，则 $m\le K H^{1/d_\ell}\le2K$，上段已给出 $B^*(2K)$。对于 $H>Y_1$，给定 $H$ 时的 $m$ 个数至多 $KH^{1/d_\ell}$。若 $\ell\nmid H$，因 $\ell\mid m$，至多 $KH^{1/d_\ell}/\ell$。写 $\delta_0=1/(2t)$。在 $H>Y_1$ 上可用
$$
 H^{-1+1/d_\ell}\le 2^{-\chi_\ell}H^{-1+\delta_0},
 \qquad d_\ell\delta_0-1=\chi_\ell .
$$
对 $\ell\mid H$ 的光滑 $H$ 求和，得到 $\ell^{-1+\delta_0}E_\ell(1-\delta_0)$。对另一组放宽到所有光滑 $H$，系数为 $1/\ell$。因 $\ell^{\delta_0}\le\sqrt2$、$E_\ell(1-\delta_0)\le8E_\ell$ 且 $2^{-\chi_\ell}E_\ell\le1$，$H>Y_1$ 的总量至多 $8(1+\sqrt2)K/\ell<20K/\ell$。两段相加得表中的 $B$。此处 $m$ 的整除分支按真实较大阶选择，$H$ 的所有大小都已覆盖。对于 $m\le K$，在任一奇偶类还有 $w_p^c\ge1/p\ge1/[(2K+1)H]$，因为所有 $p$ 个 targets 的 fibre 质量之和为 1。故在此有界指数子族上，倒数阶亦给出与实际质量相差至多固定因子的算术尺度。

上面的无界指数子族本身还有有效的无限余量。对任意整数 $u\ge1$，只枚举 $H\le 2^{u d_\ell}$ 的 $\mathcal L$ 素数。令 $F_u$ 为所加的确切质量，$F_\infty$ 为该子族的全部质量。将同一证明中的 $2^{-\chi_\ell}$ 换成 $2^{-u\chi_\ell}$ 即得
$$
 0\le F_\infty-F_u\le\frac{20K E_\ell}{\ell\,2^{u\chi_\ell}}\quad(0<2K<\ell).
$$
其中 $\chi_\ell\ge1$，所以可用指定有理误差反解出 $u$。有限部分可逐个取光滑 $H\le Y=2^{u d_\ell}$、正奇数 $m\le K\,2^u$，检验 $1+2Hm>X$ 的素性、两阶和 top。最多 $Y K2^u$ 对，逐候选试除至 $\sqrt{1+2YK2^u}$ 并用 $(p-1)/2$ 的已分解因子剥离验证阶就足够。这个复杂度只用于说明可计算性。§8 对 $\ell=3,K=1$ 用更小的独立前缀和更紧的级数代入 (1) 的 $B$。

在冻结窗口 $X=10^7$，$\ell=3,\ m=1$ 要求 $H=3^r$ 且 $p=2\cdot3^r+1$。$2\cdot3^{14}+1\le10^7<2\cdot3^{15}+1$，所以 $B_3(1;10^7)=\sum_{r\ge15}3^{-r}=1/(2\cdot3^{14})$。§8 保留实际素性和两阶后，给出更精确的有理区间。

## 4. 固定小 top，可以有效求和的部分

**PROVED（壳内的光滑整数）** 对每个 $j\ge1$，在 $[2^j,2^{j+1})$ 中的 $\mathcal H_\ell$ 元素至多 $(j+1)^{s-1}$ 个。先选除 3 外各素数的指数。每个指数在 $0,\ldots,j$ 内。固定这些指数后至多有一个 3 的幂能把乘积放在这段长度比为 2 的区间中。为估算随后的级数，写 $n=j+1$，按 $2^{r-1}<n\le2^r$ 分组，每组至多有 $2^{r-1}$ 个整数，每个 $1/n<2^{1-r}$。故
$$
 \sum_{h\in\mathcal H_\ell,\ h\ge2^J}\frac1{T_{j(h)}}
 \le\frac1\lambda\sum_{j\ge J}\frac1{(j+1)L_j^2}
 \le\frac1\lambda\sum_{r\ge r_J}(r+1)^{-2}
 \le\frac1{\lambda r_J}. \tag{2}
$$
末步用 $(r+1)^{-2}\le1/r-1/(r+1)$ 作望远镜求和。

**PROVED（第一类，等差数列）** 固定较大阶 $H$。考虑 $vT_{j(H)}\le Hg(v)$。由 $1/2<\log2$ 可得 $g(v)\le1+\log v$，所以每个这样的 $v$ 都满足 $v/(1+\log v)\le H/T_{j(H)}$。函数 $t/(1+\log t)$ 在 $[1,\infty)$ 严格递增。因 $H<2^{j+1}$ 且 $j\ge1$，有 $T_j\ge1+\log H$。因为 $L_j\ge2$ 且 $1+(j+1)\log2\le2(j+1)$。所以这些 $v$ 全部不超过 $H$。若有这样的整数，令 $L$ 为其中最大者。上筛允许放宽到 $1,\dots,L$，无需假设离散函数 $v/g(v)$ 单调。按 §5 的自足筛估计，数列 $1+2He_H v$ 在 $1\le v\le L$ 中的素数个数至多
$$
 (16E_\ell+2)\frac{L}{1+\log L}\le(16E_\ell+2)\frac{H}{T_{j(H)}} .
$$
原问题的阶条件只会减少候选数。除以 $H$，对 $H\ge2^J$ 用 (2)。

**PROVED（同一等差数列中的两个素数条件）** 若 $v>1$，再按 $a=v/Q$ 分组。固定 $H,a$，素数 $Q$ 和 $1+(2He_Ha)Q$ 必须同时为素数。§5 给出对所有整数 $L\ge1$ 的计数界 $J_\ell(a)L/(1+\log L)^2$，因为 $C(2He_Ha)\le2E_\ell\,a/\varphi(a)$。若 (*) 最后一项失败，取满足 $\eta(a)J_\ell(a)Q T_j\le H g(Q)^2$ 的最大素数 $Q=L$，无解时费用为零。这样的 $Q$ 有限，因为 $Q/(1+\log Q)^2\to\infty$。又 $g(L)\le1+\log L$，故相应 prime 个数至多 $H/[\eta(a) T_j]$。在 $[2^u,2^{u+1})$ 中至多有 $2^{u-1}$ 个正奇数（$u\ge1$），所以
$$
 \sum_{a\ {\rm odd}}\eta(a)^{-1}\le\tfrac12+\tfrac12\sum_{u\ge1}\frac1{u(u+1)}=1 .
$$
先对 $a$，再对 $H$ 用 (2)，这一额外剔除的费用至多 $1/(\lambda r_J)$。这里可以丢弃 $Q$ 必须是最大素因子的限制来作上界。

此项确实延伸到 $p$ 超过 $H^2$ 的范围。例如当 $\ell=3,\ v=Q$ 为素数时，固定 $\lambda$，取
$$
 H\le Q\le\frac{H(j+1)}{32 J_3(1)\lambda L_j^2}.
$$
因 $g(Q)\ge j/2$、$(j+1)^2\le4j^2$，这些素数都被这一步计费。右端与 $H$ 之比随 $j$ 趋于无穷。这个窗口不需要对成对素数的分布作下界假设。

**PROVED（第二类，过大的素数或过于悬殊的两阶）** 这次按较小阶 $b$ 分组。若 $Hj(p)\ge bT_{j(b)}$，则 $1/H\le j(p)/(bT_{j(b)})\le\log_2 p/(bT_{j(b)})$。具有同一 $b$ 的各异素数都整除 $(9^b-1)(25^b-1)$，故它们的二进对数和小于 $b\log_2 225$。对 $b\ge2^J$ 使用 (2)，总付费至多 $(\log_2 225)/(\lambda r_J)<8/(\lambda r_J)$。这里换用较小阶很重要。留下的每个素数都满足 $j(p)<T_{j(H)}$，即 $p<2^{T_{j(H)}}$，并且
$$
 \frac{H}{b}<\frac{T_{j(b)}}{j(p)}\le \lambda(j(b)+1)^{s-1} L_{j(b)}^2 . \tag{3}
$$
最后一步来自 $p\ge2H+1>2^{j(b)+1}$。特别是 $s=1$ 时，两阶之比也受显式限制。

**PROVED（第三类，共同指数的大素因子部分较小）** 只看剩下的素数，固定 $j=j(H)$。奇数 $N=(p-1)/2=DI$。$D$ 的所有素因子都不超过 $\ell\le y_j$，所以 $R_{y_j}(N)=R_{y_j}(I)$。又 $N<p<2^{T_j}$。对 $q\le y_j$ 的奇素数，若 $q^a\mid N$，则整数 $a j(q)\le\log_2 N<T_j$。故 $a$ 至多有 $1+\lfloor(T_j-1)/j(q)\rfloor$ 个选择。于是 $N/R_{y_j}(N)$ 至多可取 $P_j$ 个值。若 $R_{y_j}(I)\le W_j$，剩余整数至多有 $\lfloor W_j\rfloor$ 个值。每个 $N$ 只产生一个 $p$，故整个壳至多有 $P_j\lfloor W_j\rfloor\le 2^j/[\lambda(j+1)^2]$ 个素数。$W_j<1$ 时这个集合为空。每个素数的权重至多 $2^{-j}$，总和至多 $\lambda^{-1}\sum_{j\ge J}(j+1)^{-2}\le1/(\lambda J)$。这一步对整个壳计数一次。

**PROVED（第四类，两底有短乘法关系）** 固定整个壳 $2^j\le H<2^{j+1}$，置 $U=U_j$。当 $U=0$ 时没有非零关系。否则，在 $\max(|a|,|b|)\le U$ 的非零整数对中只取每对相反向量的一个代表，共 $2U(U+1)\le4U^2$ 个。对于每个代表，令
$$
 D_{a,b}=\left|9^{\max(a,0)}25^{\max(b,0)}
           -9^{\max(-a,0)}25^{\max(-b,0)}\right|.
$$
由整数唯一分解，$1\le D_{a,b}<225^U$。若 $\rho(p)\le U$，该素数至少整除这些整数之一。于是这些不同素数的 $\log_2 p$ 的和小于 $4U^2\,U\log_2 225<32U^3$。每个 $p\ge2H+1>2^{j+1}$，故此壳的倒数阶和至多 $32U^3/[2^j(j+1)]\le1/[\lambda(j+1)L_j^2]$。按 (2) 的二进分组，总量至多 $1/(\lambda r_J)$。这一步合并整个壳，只对每个整数关系的素因子付一次费，无需枚举实际关系或对离散对数作随机假设。

这一检验留下的困难可以用相同周期的例子定位。对实际群 $L$，将 $0\le a,b\le\lfloor\sqrt D\rfloor$ 的指数对映入 $L$，因对数多于 $D$ 得 $\rho(p)\le\lfloor\sqrt D\rfloor$。这个只使用群阶的推理达不到所需的立方根尺度。例如取 $s=3^n,\ n\ge1$，抽象循环群 $\mathbb Z/s^2\mathbb Z$ 的两个元素 $1,1+s$ 都有完整阶 $s^2$，其最短关系的最大坐标绝对值恰为 $s-1$。关系 $(1,s-1)$ 达到它。若 $|i|,|j|\le s-2$ 且 $i+(1+s)j=0\bmod s^2$，则 $i+j=hs$，其中 $h\in\{-1,0,1\}$，且 $j\equiv-h\bmod s$。在指定范围内只能 $j=-h$，进而 $i=h(s+1)$ 迫使 $h=i=j=0$。即使两阶完全相等，仍须使用底数确为 $9,25$ 的算术信息才能改进这个保证。此处的抽象生成元没有被用作实际惰性素数的反例。

**PROVED（第 3 轮，可单独计费的实际素数形状）** 设 $p=2d\,3^\alpha5^\beta+1$ 是本轮素数，$(d,30)=1$，$r=\alpha+\beta\ge1$。子群 $L=\langle9,25\rangle$ 的阶为 $D=H$，因为两阶都是 3 的幂。对 $t=3,5$，令 $h$ 为 $t^2$ 的奇阶，则 $t^h=\pm1$，且 $(t^2)^{(h+1)/2}=\pm t$。因此可以各选一个符号使 $3,5$ 带符号后属于 $L$。又 $2d\equiv-3^{-\alpha}5^{-\beta}\pmod p$，所以也能给 $2d$ 选择这样的符号。

下面数带正负指数的乘积，同时控制分子和分母。取权重 $w=(2w_d/3,1,3/2)$，对 $x\in\mathbb R^3$ 写 $P(x)=\sum_{i=1}^3w_i\max(x_i,0)$，令
$$
 C_r=\{x:\ P(x)\le r/2,\ P(-x)\le r/2\}.
$$
在 $C_r$ 的任意同一平移中，取两个不同的整数格点 $z,z'$。差向量 $v=z-z'$ 满足 $P(v),P(-v)\le r$，因为正部满足三角不等式。把 $(2d)^{v_1}3^{v_2}5^{v_3}$ 写为既约正分数 $A/B$。因 $(2d)^3\le3^{2w_d},\ 5^2<3^3$，有 $A,B\le3^r\le(p-1)/2$。若 $A=B$，对 2 取赋值先得 $v_1=0$，对 3、5 取赋值又得 $v_2=v_3=0$，与两点不同矛盾。两者的差为非零且绝对值小于 $p$，其和至多 $p-1$，故 $A\not\equiv\pm B\bmod p$。所以这两个格点在选定符号的三个生成元下映到 $L$ 中不同的元素。每个平移中的整点数至多为 $H$。

把这个整点数对平移参数 $u\in[0,1)^3$ 积分，得到 $\operatorname{vol}(C_r)$。确实，计数函数为 $\sum_{z\in\mathbb Z^3}1_{C_r}(z-u)$，积分展开后，各 $z-[0,1)^3$ 几乎处处不交并覆盖 $\mathbb R^3$，且 $C_r$ 有界。具有 $a$ 个正坐标的一个卦限中，体积为 $(r/2)^3/[w_d\,a!(3-a)!]$，来自两个单纯形的体积相乘及 $\prod_iw_i=w_d$。坐标平面体积为零。故
$$
 H\ge\operatorname{vol}(C_r)
 =\frac{(r/2)^3}{w_d}\sum_{a=0}^3\frac{\binom3a}{a!(3-a)!}
 =\frac{5r^3}{12w_d}.
$$
这是对真实周期的下界，全程允许 $H$ 严格小于 $(p-1)/2$。

第 3 轮有 $3\mid D\mid(p-1)/2$，所以 $\alpha\ge1$。固定 $d,r$ 时至多有 $r$ 对 $(\alpha,\beta)$，每对至多产生一个素数。对 $r>n_Xw_df(d)$ 求和，用 $\sum_{r>N}r^{-2}\le1/N$，此 $d$ 的总贡献至多 $12/[5n_X f(d)]$。$d=1$ 给出 $12/(5n_X)$。其他允许的 $d$ 都是至少 7 的奇数。对 $j\ge2$，在壳 $[2^j,2^{j+1})$ 中至多有 $2^{j-1}$ 个奇数，所以
$$
 \sum_{\substack{d>1\\(d,30)=1}}\frac1{f(d)}
 \le\frac12\sum_{j\ge2}\frac1{j(j+1)}=\frac14.
$$
全部被标记素数合计至多 $3/n_X$。例如当 $d=1$，未标记的整数对至多 $n_X(n_X+1)/2$ 个，当 $d$ 固定时也只有有限个。随着 $d$ 增大，$w_df(d)=O(d(1+\log d)^3)$，判据本身全用整数，因而允许余因子随 $r$ 增大。它没有假定这些形状成为素数的频率。

特别地，对 $p=2\cdot3^r+1$，每个 $r$ 只有一个候选，整数 $n\ge1$ 时 $r>n$ 的质量至多 $(12/5)\sum_{r>n}r^{-3}\le6/(5n^2)$。在 $X=10^7$ 可直接取 $n=14$。§8 从这个起点核验少量指定的指数，再将未检验的全部指数用同余筛和上述可求和界处理。

同一个 packing 还可直接按实际窗口求和，省去对有限混合指数对的枚举。设 $d$ 固定，$Y=\log((X-1)/2)>\log15$，$A_0=\log3,\ B_0=\log5$，$U=\log d+\alpha A_0+\beta B_0$。在上面已证明的体积公式中，把三个权重换为 $\log(2d),A_0,B_0$，把 $r$ 换为 $U$；分子、分母均不超过 $e^U=(p-1)/2$。故 $1/H\le 12\log(2d)A_0 B_0/(5U^3)$。当 $\alpha,\beta\ge1$，每一对指数占据互不重叠的矩形
$$
 ((\alpha-1)A_0,\alpha A_0]\ \times\ ((\beta-1)B_0,\beta B_0].
$$
其中 $t=\log d+x+y$ 满足 $Y-\log15<t\le U$。用 $t^{-3}$ 在这些矩形上的积分放大 $A_0B_0/U^3$，全象限在高度 $t$ 的积分密度为 $\max(t-\log d,0)\le t$。因此固定 $d$ 的全部混合指数质量至多 $12\log(2d)/[5(Y-\log15)]$。$\beta=0$ 的部分同理用一维区间，$t>Y-\log3$，另加 $6\log(2d)\log5/[5(Y-\log3)^2]$ 已够。两个公式均对任意大的 $p$ 有效。

在冻结窗口可用 §8 的更强纯幂界；该界直接使用前面的 $H\ge5r^3/12$、有限阶证书和未检验余类上的积分。因为 $(10^7-1)^3>30^3\,2^{55}$，固定 $d=1$ 的混合指数部分小于 $36/275$。加上纯幂部分，**所有** $p>10^7,\ \operatorname{top}(p)=3,\ (p-1)/2=3^\alpha5^\beta$ 的实际 $c=(1,0)$ 质量小于 $36/275+10^{-5}<131/1000$。这个区间包含全部 $\alpha,\beta$；$10^{-5}$ 单独适用于 §8 所列的较小并集。

加上 §3 与有限部分 $S(V)$，即得 (1)。左界来自两个互不相交的子集。只需逐次删去已经计费的素数，也可在每条上界中放宽集合，整个证明不用对可能发散的量相减。

**PROVED（如何读 (*) 的共同指数条件）** $W_j$ 的全部参数可直接计算。例如取 $\lambda=1$，令 $u=j+1$，若
$$
 u\ge\max\{\ell^2,\,2,\,[8(s+5)/\log2]^4\},
$$
则 $W_j\ge 2^{j/2}$。确实有 $y_j\le\sqrt u$，且 $L_j\le u$，因为对整数 $u\ge2$ 有 $2^{u-1}\ge u$。故 $T_j\le u^{s+2}$，而 $P_j$ 的每个因子至多为 $T_j$。从而 $\log(u^2 P_j)\le(s+5)\sqrt u\log u\le2(s+5)u^{3/4}\le j\log2/2$。倒数第二步可由最大化 $\log u/u^{1/4}$ 得到，其最大值为 $4/e<2$。在这些壳中，(*) 要求共同指数 $I$ 中由 $q>y_j$ 组成的部分大于 $2^{j/2}$。阈值有效，数值很粗。实际使用 (1) 时可保留 $W_j$ 原式。

这也给出式 (1) 一个完全无条件的适用范围。固定整数 $Y\ge2$，只考虑 $I$ 的所有素因子不超过 $Y$ 的素数（允许 $I=1$）。在 $\lambda=1,K=0$ 时，取 $J+1\ge\max\{Y^2,\ell^2,2,[8(s+5)/\log2]^4\}$。则每个 $j\ge J$ 都有 $y_j\ge Y$ 且 $W_j\ge1$，所以 $R_{y_j}(I)=1$，剩余集合 $Z$ 为空。若再有 $X\ge25^{2^J}$，则 $S(V)=0$，整段 $p>X$ 的该子族直接受 (1) 的显式误差控制。对 $I$ 的数值大小没有上限。这只是说明单轮质量界覆盖了哪些素数，不涉及 covering。

## 5. 等差数列估计的初等证明

**PROVED（式 (1) 所用的 upper-bound sieve）** 取 $a=2He_H$ 与整数 $1\le L\le H$。记 $C=a/\varphi(a)=\prod_{q\mid a}(1-1/q)^{-1}\le2E_\ell$。我们需要的素数计数上界为 $(8C+2)L/(1+\log L)$。若 $L<3$，整数个数本身已给出此界。以下设 $L\ge3$。

置 $z=L^{1/4}$，$\mathcal D$ 为 $d\le z$ 中与 $a$ 互素的 squarefree 正整数。写 $\mu$ 为 Möbius 函数，$\varphi$ 为 Euler totient。设
$$
 G=\sum_{d\in\mathcal D}\frac1{\varphi(d)},\qquad
 Y_r=\frac{\mu(r)}{G\varphi(r)},\qquad
 \lambda_d=d\sum_{r\in\mathcal D:\ d\mid r}\mu(r/d)Y_r.
$$
有 $\lambda_1=1$。固定 $d\in\mathcal D$，写
$$
 G_d=\sum_{\substack{s'\le z/d\\(s',ad)=1}}
          \frac{\mu^2(s')}{\varphi(s')}.
$$
令 $r=ds'$ 展开可得 $|\lambda_d|=dG_d/(\varphi(d)G)$。对上述 squarefree $s'$ 与每个 $t\mid d$，整数 $ts'\in\mathcal D$ 且互异。对 $t$ 求和给出 $\prod_{q\mid d}(1+1/(q-1))=d/\varphi(d)$，故 $G\ge dG_d/\varphi(d)$，从而 $|\lambda_d|\le1$。

反演给出 $\sum_{d\in\mathcal D:\ r\mid d}\lambda_d/d=Y_r$。展开两重和后，内和是 $\sum_{d:\ r\mid d\mid k}\mu(k/d)$，当 $k=r$ 时为 1，其他时候为 0，这也直接证明了反演。利用 $\sum_{r\mid n}\varphi(r)=n$ 得
$$
 \sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
 =\sum_{r\in\mathcal D}\varphi(r)
     \left(\sum_{d\in\mathcal D:\ r\mid d}\frac{\lambda_d}{d}\right)^2
 =\frac1G. \tag{4}
$$
所用 totient 恒等式可按 $1,\ldots,n$ 与 $n$ 的公因数分组得到。

每个被计数的素数 $1+av$ 都大于 $z$，故 $\sum_{d\in\mathcal D:\ d\mid1+av}\lambda_d=1$。对 $1\le v\le L$ 的此和平方求和，即得素数个数的上界。因 $([d,e],a)=1$，同余条件只选出一个模 $[d,e]$ 的类，计数与 $L/[d,e]$ 的误差至多 1。于是上界至多 $L/G+(\sum|\lambda_d|)^2\le L/G+\sqrt L$。

为从下方控制 $G$，将 $n\le z$ 分解为仅含 $q\mid a$ 的素因子部分和与 $a$ 互素的部分。前者的倒数和放宽到无穷，恰为 $C$。后者按不同素因子的乘积 $d$ 分组，每组全部可能正整数的倒数和为 $\prod_{q\mid d}1/(q-1)=1/\varphi(d)$。所以
$$
 CG\ge\sum_{n\le z}\frac1n\ge\log(\lfloor z\rfloor+1)\ge\tfrac14\log L .
$$
用 $\log L\le\sqrt L$ 及 $1+\log L\le2\log L$（$L\ge3$），得到
$$
 L/G+\sqrt L\le (4C+1)L/\log L
 \le(8C+2)L/(1+\log L).
$$
§3 还使用对任意步长 $A\ge1$、任意实数 $x\ge1$ 的粗版本。将上面的 $a,L$ 换成 $A,\lfloor x\rfloor$，并去掉 $L\le H$ 的要求。此时可能有 $1+Av\le z$ 的小素数，它们至多 $z$ 个，对其余素数保持平方和上界。因此当 $L\ge3$，得到 $L/G+\sqrt L+L^{1/4}\le(4C+2)L/\log L\le(8C+4)L/(1+\log L)$，这里 $C=A/\varphi(A)$。$1\le L<3$ 用整数个数。函数 $x/(1+\log x)$ 递增，故此界也对实数 $x$ 成立。这给出了完成算术估计所需的全部筛证明，无须外引 Brun–Titchmarsh 的常数或适用区间。

**PROVED（两条一次式的上筛）** 对偶数 $A\ge2$，取 $C=A/\varphi(A)$。对每个整数 $L\ge1$，区间 $1\le n\le L$ 内同时使 $n,1+An$ 为素数的整数至多
$$
 (256C^2+160)\frac{L}{(1+\log L)^2}.
$$
$L\le2$ 用整数个数。对于 $L\ge3$ 仍用 $z=L^{1/4}$，令 $\mathcal D$ 为 $d\le z$ 中与 $A$ 互素的 squarefree 正整数。每个 $q\nmid A$ 有两个不同的禁余类 $0,-A^{-1}\bmod q$，对应 $q\mid n(1+An)$。在 $\mathcal D$ 的素因子上设 $g_0(q)=2/q,\ h_0(q)=2/(q-2)$，按乘法性扩张到 squarefree 数，且两者在 1 处取 1。因 $2\mid A$，分母为正。置 $G=\sum_{r\in\mathcal D}h_0(r)$，$Y_r=\mu(r)h_0(r)/G$ 与
$$
 \lambda_d=g_0(d)^{-1}\sum_{d\mid r,\ r\in\mathcal D}\mu(r/d)Y_r.
$$
有 $\lambda_1=1$，$\sum_{r\mid d}\lambda_dg_0(d)=Y_r$，此式对 $d\in\mathcal D$ 求和。写 $r=ds$ 并对每个 $t\mid d$ 计入 $ts\in\mathcal D$，用 $\prod_{q\mid d}(1+h_0(q))=h_0(d)/g_0(d)$，与一维证明相同地得到 $|\lambda_d|\le1$。又 $g_0([d,e])=g_0(d)g_0(e)\sum_{r\mid(d,e)}h_0(r)^{-1}$，逐素因子即可核对。故 $\sum_{d,e}\lambda_d\lambda_e g_0([d,e])=\sum_rY_r^2/h_0(r)=1/G$。

对 $n>z$ 的两个素数，平方筛权的值为 1。中国剩余定理给出模 $[d,e]$ 恰有 $2^{\omega([d,e])}$ 个禁余类的组合；这里 $\omega$ 计不同素因子。各类在 $[1,L]$ 的计数误差至多 1，故平方和主项为 $L/G$，误差至多 $(\sum_{d\in\mathcal D}2^{\omega(d)})^2\le z^2(1+\log z)^2$。末步用因子计数 $\sum_{n\le z}\tau(n)=\sum_{u\le z}\lfloor z/u\rfloor\le z(1+\log z)$。对原先 $n\le z$ 的小素数再加 $z$。

对所有 $u,v\le\sqrt z$ 且 $(uv,A)=1$，按 $d=\operatorname{rad}(uv)\le z$ 分组。按每个素数的两个非负指数求几何和，至少有一个指数为正时的权重为 $(1-1/q)^{-2}-1=(2q-1)/(q-1)^2\le 2/(q-2)$。因此
$$
 G\ge\left(\sum_{\substack{u\le\sqrt z\\(u,A)=1}}\frac1u\right)^2
   \ge\frac{(\log z)^2}{4C^2}.
$$
最后一步将任意 $u\le\sqrt z$ 分成只含 $A$ 的素因子的部分与互素部分，并将前者放宽到全部，其倒数和为 $C$。置 $t=\log L,\ x=t/4$。平方和的主项至多 $64C^2 L/t^2$。误差 $z^2(1+\log z)^2$ 除以 $L/t^2$ 为 $16[(x+x^2)e^{-x}]^2\le36$，因为 $xe^{-x}\le1/e<1/2$ 与 $x^2e^{-x}\le4/e^2<1$。$z$ 项的比值为 $t^2e^{-3t/4}<1$，由最大化该函数可见。由 $1+t\le2t$，合计不超过所述有理常数的界。这也说明两素数检验如何在同一轮提供了另一项可求和的费用。

## 6. 最弱的算术输入与第 3 轮的取等

**PROVED（倒数阶权重的准确接口）** 定义 $C_{\ell,X}(t)$ 为 $p>X,\ \operatorname{top}(p)=\ell,\ H_p\le t$ 的惰性素数个数。这个整数对每个有限 $t$ 都有限，因为 $p\mid 9^{h_3}-1$ 且 $p<9^{H_p}$。每个 $H\ge1$ 满足 $\int_H^\infty t^{-2}\,dt=1/H$，所以
$$
 \sup_{V\ {\rm finite}} A(V)=\int_1^\infty C_{\ell,X}(t)\,\frac{dt}{t^2}. \tag{5}
$$
可先对有限集逐项积分，再让有限集递增穷尽所有相应素数。两边均为非负量的单调极限，允许取 $+\infty$。在给定 $X$ 和指定预算下，一个可核验的该积分上界就够了，不需要逐壳渐近公式或逐素数下界。对所有 $X$ 和所有精度给出收敛模数，是更强的要求。一般 $\ell$ 时 (5) 准确对应 $1/H$ 包络，某些类的真实权重可更小。

式 (1) 允许只对 (*) 的素数供给新的算术输入。固定 $c$ 时各个 $z_p$ 可独立指定，所以 $M_c(V)$ 确是这些单素数质量之和对所有固定目标选择的上确界。在第 3 轮，形如 $2\cdot3^\alpha5^\beta+1$ 的未标记候选只有上文所列的有限个。令 $N_j^*$ 为 $p>X$ 在其余定义不变时落入 (*) 且 $2^j\le H<2^{j+1}$ 的素数个数，包含 $p\notin\mathcal L,\ b\ge2^J$ 与未标记条件。则
$$
 \sum_{j\ge J}\frac{N_j^*}{2^{j+1}}
 \ \le\ \sup_V Z(V)\ \le\
 \sum_{j\ge J}\frac{N_j^*}{2^j}.
$$
若需要避免因子 2，可在 (5) 中只计这些素数，得到精确的 $\sup_V Z(V)$。只需一条从指定外窗口开始的有效加权总量界。它与显式误差及 $S$ 合计后，才能与拟使用的单轮预算比较。

**PROVED（固定参数后，哪些项可算到任意精度）** 取 $K=0,J=1$。写 $Z_\lambda$ 为此时的剩余和。$\lambda$ 增大时，$T_j,n_X$ 不减，$W_j,U_j$ 不增，故对任意固定素数，进入剩余集合后就一直保留。由 (1)，$0\le A(V)-Z_\lambda(V)\le(16E_\ell+16)/\lambda$。因此对指定预算 $T$，若能对所有整数 $\lambda\ge1$ 和全部有限 $V$ 证明 $Z_\lambda(V)\le T$，就有 $A(V)\le T$，反向由非负性立即成立。只有一次估计时，使用 (1) 的显式余量即可。

甚至可以固定一个 $\lambda$，把该次已经剔除的项算到任意精度。令 $h,l\ge2,\ n\ge1$ 为整数，取一个新的 prime cutoff
$$
 P\ \ge\ \max\{X,\ 25^{2^h},\ 1+2^{l+1}5^n\}.
$$
保留原来的 $n_X$ 与原来的标记规则。$p>P$ 强制 $b>2^h$，因为 $p<25^b$。对不依赖标记的各项，§4 按相同规则从 $J=h$ 求和。对原有的被标记素数，$d\ge2^l$ 时 $\sum 1/f(d)\le1/(2l)$，来自 §4 的望远镜求和。若 $d<2^l$ 而 $r\le n$，则 $p\le1+2^{l+1}5^n$，已由 cutoff 排除。剩下的小 $d$ 每个在 $r>n$ 的全部质量至多 $12w_d/(5n)$。故被剔除素数在 $p>P$ 的总量至多
$$
 \frac1\lambda\left(\frac{16E_\ell+12}{r_h}+\frac1h\right)+
 \mathbf1_{\ell=3}\frac{12}{5}
 \left(\frac{2^l w_{2^l}}{n}+\frac1{2n_X l}\right).
$$
这里 $w_{2^l}$ 只表示 $\min\{w\ge1:3^{2w}\ge(2^{l+1})^3\}$，用于放宽所有 $d<2^l$ 的值。给定误差先取 $h,l$，再取 $n$，使上述有理数低于误差即可，最后在 $p\le P$ 的有限区间逐素数核验。输入为 $\ell,\lfloor X\rfloor,\lambda$ 与有理精度 $\varepsilon>0$，输出为前缀有理和 $F$ 及区间 $[F,F+\varepsilon]$。最多考察 $\lfloor P\rfloor$ 个候选，每个只需试除至 $\sqrt P$ 来查素性和分解 $(p-1)/2$。若要算真实 $w_p^c$，原周期环面每个至多 $P^2$ 个指数对。这个界只说明算法会终止，$P$ 可能远超实际可枚举范围。本文只实际执行 §8 列出的小型检查。

所以对一个固定 $\lambda$，完整单轮包络与剩余和相差一个可计算的非负实数。即使其中一个发散，这个说法也解释为加上一个单独定义的有限非负实数。对于实际 $w_p^c$ 同理，因为在有限区间内可精确枚举 fibre，在外区间有相同的余量上界。

**PROVED（第 3 轮的实际权重）** 取 $\ell=3$，两阶都是 3 的幂。因 3 至少整除一阶，从相应幂生成元可取一个模 $p$ 阶为 3 的元素 $r$。于是 $r^2+r+1=0$，$(2r+1)^2=-3$。模 $p$ 的非零平方构成阶为 $(p-1)/2$ 的奇阶子群。所以 $-3$ 阶为奇数，$\langle-3\rangle=\langle(-3)^2\rangle=\langle9\rangle$。在类 $c=(1,0)$、目标 $z=0$ 下，方程为
$$
       25^{v'}=-3\cdot9^{u'}.
$$
这里甚至有显式平移 $-3=9^{(h_3+1)/2}\bmod p$，因为 $-3$ 的阶等于 $h_3$，且 $(-3)^2=9$。所以右侧恰好遍历 $\langle9\rangle$。因两阶是 3 的幂，较小阶整除较大阶。由较大阶元素生成的 $H$ 个元素给出了 $x^H=1$ 的全部根，故较小子群包含于其中。两侧的交集有 $b$ 个元素，每个恰好给出一个原周期指数对。这样就有
$$
 \frac{|F_p^{(1,0)}(0)|}{h_3h_5}=\frac1H=w_p^{(1,0)}.
$$
同一个类、同一个零目标对每个素数同时有效。更一般地，任一轮中满足 $3\mid D$ 的素数也给出 $-3\in\langle9\rangle$，相同的零目标所占比例正好是 $1/D$。确实，乘法映射 $\langle9\rangle\times\langle25\rangle\to L$ 满射，每个原像的大小都是两子群交的大小，故交集大小等于 $h_3h_5/D$。这解释了大轮中可直接得到的必要算术量与 $1/H$ 上包络的差别。回到 $\ell=3$，此时 $D=H$，故 $\sup_V M_{(1,0)}(V)$ 正好是 (5) 的积分，与取四类最大值相同。在这一轮，改进非零目标的 character-sum estimate 无法消去 (*) 的实际倒数阶贡献。这个等式相加的是各素数的 fibre 质量。不同 fibre 的交集会影响并集，(N) 还要求一个共同避点。

**PROVED（一般轮可选用的算术权重）** 若关心指定的 $c$，可在 (1) 保留项中减少对非零 targets 的放宽。设 $i_3=(p-1)/h_3,\ i_5=(p-1)/h_5$，$l=\gcd(i_3,i_5)$，$t_1=i_3+i_5+l-3,\ t_2=i_3i_5-1-t_1$。记 $\delta_p(c)=1$ 当且仅当 $3^{c_1}5^{c_2}$ 为模 $p$ 的非平方，否则为 0。由 §4 的符号选择，分别有符号 $\sigma_3,\sigma_5\in\{1,-1\}$ 使 $\sigma_3\,3\in\langle9\rangle,\ \sigma_5\,5\in\langle25\rangle$，其中属于平方子群的符号唯一，因为 $p\equiv3\bmod4$。因此 $-3^{c_1}/5^{c_2}\in\langle9,25\rangle$ 当且仅当 $\delta_p(c)=1$，零目标真实权重为 $\delta_p(c)/D$。于是
$$
 \max(1/p,\delta_p(c)/D)\le w_p^c\le
 \min\left\{\frac1H,\ \max\left(\frac{\delta_p(c)}D,
       \frac{p-2+t_1+t_2\sqrt p}{(p-1)^2}\right)\right\}.
$$
特别是只要 $3,5$ 中至少一个是非平方，就恰有两个类具有这个零 fibre。对四个类取平均，任何一致单轮上界都必须容纳这批素数 $\sum 1/(2D)$。左端的 $1/p$ 来自对 $p$ 个 targets 取平均。

为核对非零项，乘法群是循环群。这可用 §2 的同一论证证明：取全部元素阶的最小公倍数 $T\mid p-1$，按完整素数幂相乘得到阶为 $T$ 的元素，而全部 $p-1$ 个非零元素都是 $X^T-1$ 的根，故 $T=p-1$。对乘法子群 $B$ 的陪集 $aB$，其指示函数在 $x\ne0$ 处为 $[\mathbb F_p^\times:B]^{-1}\sum_{\chi|_B=1}\chi(x/a)$，因为在生成元坐标中这是全体相应单位根的几何和。将包括平凡角色在内的角色在 0 处定义为 0。对 $z\ne0$ 展开 $x+y=z$，所得 Jacobi sums $J(\chi,\psi)=\sum_x\chi(x)\psi(1-x)$ 前的相位绝对值均为 1，且统一除以 $i_3i_5$。双平凡项是 $p-2$。恰一角色平凡时绝对值为 1，两非平凡但互逆时也为 1，因为 $x/(1-x)$ 遍历所有非零元中除 $-1$ 外的元素。这两种情形共 $t_1$ 项。其他 $t_2$ 项绝对值为 $\sqrt p$。确实，对非平凡 $\chi$ 取 Gauss sum $G(\chi)=\sum_x\chi(x)e^{2\pi i x/p}$，在模平方中置 $x=uy$，内和 $\sum_{y\ne0}e^{2\pi i(u-1)y/p}$ 在 $u=1$ 时为 $p-1$，否则为 $-1$。由 $\sum\chi=0$ 得 $|G(\chi)|^2=p$。将 $G(\chi)G(\psi)$ 按两个自变量之和分组，对 $\chi\psi$ 非平凡得到 $G(\chi)G(\psi)=J(\chi,\psi)G(\chi\psi)$。最后除以 $h_3h_5$ 即得上式。对 $\ell=3,c=(1,0)$，已给出的零项始终取等，故这个改进仍留下完整的 (6)。

**PROVED（任意 top 的有序 primitive 计数）** 对整数 $a,b\ge1$ 写 $G(a,b)=\gcd(9^a-1,25^b-1)$。令 $R$ 是所有 $G(a/q,b)$（素数 $q\mid a$）与 $G(a,b/q)$（素数 $q\mid b$）的乘积，空积取 1。从 $G(a,b)$ 出发，只要当前整数与 $R$ 的 gcd 大于 1，就除以此 gcd，记最后剩下的正整数为 $P(a,b)$。每次有效除法至少除以 2，所以构造有限。这里要除尽旧素因子的全部幂。

对每个惰性素数，$p\mid P(a,b)$ 当且仅当 $(h_3,h_5)=(a,b)$。事实上 $p\mid G(a,b)$ 当且仅当 $h_3\mid a,h_5\mid b$。若 $h_3$ 是 $a$ 的真因子，取一个素数 $q\mid a/h_3$，就有 $p\mid G(a/q,b)$；第二个坐标相同。反向也如此，故两个准确阶的素数恰好保留下来。因而令 $\omega_X(n)$ 为 $n$ 的不同素因子中满足 $p>\max(3,X),\ p\equiv3\bmod4$ 的个数，则 (5) 中的整数是
$$
 C_{\ell,X}(t)=
 \sum_{\substack{a,b\in\mathcal H_\ell,\ \max(a,b)\le t\\
                  \ell\mid\operatorname{lcm}(a,b)}} \omega_X(P(a,b)).
$$
各有序对的惰性素因子互不相交。若针对 (*)，只在 $\omega_X$ 中再检验相应条件。这样可把所缺的输入完全表为一组分明的整数因子计数，而且权重始终是 $1/\max(a,b)$。作为可选的更强输入，每个桶可用 $\log P(a,b)/\log\max\{X,\,2\operatorname{lcm}(a,b)+1\}$ 放宽，因为每个被计入的 $p$ 至少为 $2\operatorname{lcm}(a,b)+1$。此处只是交付接口，并没有假定这个更强的级数可求和。

**PROVED（第 3 轮的 primitive 计数简式）** 对 $k\ge0$ 定义
$$
 G_k=\gcd(9^{3^k}-1,25^{3^k}-1),\qquad G_0=8,\qquad Q_k=G_k/G_{k-1}\quad(k\ge1).
$$
有 $G_{k-1}\mid G_k$。若素数 $q\mid G_{k-1}$，则 $q\ne3$，对 $u=9,25$ 与 $n=3^{k-1}$ 均有 $(u^{3n}-1)/(u^n-1)=u^{2n}+u^n+1\equiv3\pmod q$。所以两边的 $q$ 进赋值都保持不变，$q\nmid Q_k$。惰性素数 $p$ 首次进入 $G_k$ 当且仅当两阶均整除 $3^k$ 且至少一阶没有整除 $3^{k-1}$。于是
$$
 \sup_V M_{(1,0)}(V)\ \big|_{\ell=3}
   =\sum_{k\ge1}3^{-k}
      \#\{p>\max(3,X):\ p\ {\rm prime},\ p\equiv3\bmod4,\ p\mid Q_k\}. \tag{6}
$$
这是对共同 gcd 序列中首次出现的**不同**素数计数。另一底的阶可以较小，同一个 $p$ 也只计一次。单底的一条 primitive divisor 存在性结论无法供给 (6) 中的上界。公式 (6) 没有要求构造或分解大整数 $G_{16}$。

## 7. 有效性、文献边界与审查状态

**PROVED（为什么不能拼接一个未知起点）** 给定窗口 $p\le X$ 的精确枚举，任何只在 $p>P_0$ 成立、而 $P_0$ 没有可计算上界的估计，都可能留下 $X<p\le P_0$ 的正贡献。若定理的起点规定在阶参数 $k$ 而非 $p$ 上，就需要对所有较低阶但 $p>X$ 的素数另给上界。式 (6) 说明这些项采用何种权重。在 $X=10^7$ 时，§8 的三个具体素数已经迫使整个第 3 轮窗口外的实际质量至少为 $L=6377293/205891132094649>3\cdot10^{-8}$。确定 $P_0$ 或 $k_0$、给出一个独立覆盖所有中间值的显式估计、直接界住 (5)，都是可以闭合这段缺口的办法。对每个给定有限范围都能枚举，并不提供超出该范围的统一误差。

即使解决了起点，还要检查衰减强度。例如，仅把 $\log G_k=o(3^k)$ 当作给定信息时，因惰性 $p\mid Q_k$ 要求 $p\ge2\cdot3^k+1$，对 (6) 的第 $k$ 项用乘积取对数的办法只给出 $o(1/k)$。数列 $1/[k\log(k+1)]$ 满足这一量级但其和发散，后者可用 $\int dx/(x\log x)$ 比较。这说明该推导缺少可求和的速率，不涉及真实 $Q_k$ 的发散性。弱衰减与起点的不可计算性是两个不同的障碍。未知的例外位置本身可以有别的处理方式。在第 $k$ 个纯 3 阶桶，§6 已证 $-3\in\langle9\rangle$，故 $(-3)^{3^k}\equiv1\bmod p$，各相关惰性素数均整除 $(3^{3^k}+1)/2<3^{3^k}$。同时 $p\ge2\cdot3^k+1$，所以这个桶的质量小于 $1/k$。固定非负整数 $L$。若对 $k>L$ 的例外桶有一个有效个数上限 $e$，即使不知道它们的位置，仍可用 $e/(L+1)$ 给它们合计付费。若只有逐段例外个数，例如 $2^j\le k<2^{j+1}$ 中至多 $e_j$ 个，则该段的例外质量至多 $2^{-j}e_j$，一个有效的 $\sum_{j\ge J}2^{-j}e_j$ 上界也足够。冻结材料没有提供这样的个数界。仅有“最终成立”这一信息无法确定这笔费用。

还可把“缺少可求和性”核对到与本轮相同的同余形式。固定 $k\ge16,\ H=3^k$，取 $r_k=\lfloor H/[k(1+j(k))]\rfloor$ 个整数 $1+2H(6i+1)$，$1\le i\le r_k$。它们全是 $3\bmod4$，并且各数减 1 后的 3-adic valuation 均为 $k$，故不同 $k$ 的整数互异。它们至多为 $H^2$，因为 $k(1+j(k))\ge80$ 与 $1+2H+12H^2/80\le H^2$。故这些整数之积的自然对数除以 $H$ 至多 $2\log3/(1+j(k))$，甚至给出了趋零的有效速率。可是 $\sum r_k/H$ 发散：每项至少 $1/[k(1+j(k))]-3^{-k}$，在 $2^s\le k<2^{s+1}$ 上，前一项合计至少 $1/[2(s+1)]$。这是对“乘积大小与同余限制”这一推导的检验。构造的是整数候选，没有要求它们为素数或整除实际 $Q_k$；正是这些额外条件需要新的算术信息。

可用更弱的分组条件来描述缺少的衰减。记 $u_k=3^{-k}\log Q_k$，$s_j=2^{-j}\sum_{2^j\le k<2^{j+1}}u_k$。由 $p>3^k$，只用整数大小给 (6) 的 $k\ge2^J$ 项作上界时，所得上界至多 $(\log3)^{-1}\sum_{j\ge J}s_j$，因为 $1/k\le2^{-j}$。所以一个带有效误差的 $\sum s_j$ 估计已足以容许稀疏的大值。它比直接控制实际不同惰性素因子的加权数更强，后者可丢弃高次幂和所有非惰性素因子。这里给出的是对所需输入的说明，冻结材料没有给出这一级数的有效余量。

一般轮若把相等指数的 gcd 估计施在 $D=\operatorname{lcm}(h_3,h_5)$ 上，归一化后还会出现 $D/H$。

| 项目 | 本槽使用状态 |
|---|---|
| 冻结定义和既往项目结论 | ACP 定义取自 dossier §2.1 与随附 fibrekit，pin 为 4548059e32dbbec29cc6bf597bea3591698a380c。W3 的项目审查状态以 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 为准。式 (1) 没有调用 V、A2、P1、Theorem A、R(146)、Proposition H 或 S1 的条件扩展。 |
| BBMST 原文摘核 | 核对《Erdős covering systems》，arXiv:2211.01417，§2、Definition 3.1 与 Lemma 3.2。$Q=\prod_{k=1}^n S_k$ 为有限乘积，各 $S_k$ 至少两点，hyperplane 的各因子为单点或整个 $S_k$。取固定 $0<\delta\le1/2$，按 Definition 3.1 的测度，若 $\sum_{k=1}^n\mathbb E_{k-1}\alpha_k^2/[4\delta(1-\delta)]<1$，则该 hyperplane 家族不能覆盖 $Q$。此处仅辨明二阶矩接口，本文算术证明不调用这个引理。[原文 §§2–3](https://arxiv.org/pdf/2211.01417) |
| Pomerance–Shparlinski，Theorem 3 | **UNVERIFIED**。冻结 dossier §5.3 给出题名与编号，没有给出参数范围。在五篇白名单文献中逐篇查找 “Shparlinski” 与 “Smooth orders”，四篇使用 PDF 文本，2611.03290 使用 HTML 正文，均未检出该表述。原论文不在本槽白名单内。无法核验准确范围、常数或起点，故没有转述其定理，也没有把 A2 已记录的用途移用于 (1)。 |
| Bugeaud–Corvaja–Zannier | **UNVERIFIED**。在本问题只关心乘法独立的正整数 $a=9,b=25$。dossier §5.3 将相关估计记为对足够大的 $n$ 有 $\gcd(a^n-1,b^n-1)<\exp(\varepsilon n)$，并注明起点 ineffective；完整原定理假设及范围没有核验。原文不在白名单内，本文没有据此主张新的定理。上段是对这种形式能否供给所需误差的逻辑检验。 |
| Brun–Titchmarsh、primitive divisor 定理、character sums、GRH | 没有引用外部版本。§5 自证一条及两条一次式的上筛，§6 自证所用 Jacobi sum 估计、primitive 计数和零目标取等。没有提出需要 GRH 的新推论。 |

**UNRESOLVED** 可接入实际窗口的 (*) 加权计数尚缺；S1 的全局扩展依 X06 继续搁置。X06 录明 W4-R01-S1 当时为 PENDING 0/2，独立重放过该报告的若干有限检查，包括下述 $86\,093\,443$ 控制。这一回执没有给式 (1) 增加 referee 票数。

## 8. 精确控制与重放

**FINITE COMPUTATION** 素数 $p=86\,093\,443=2\cdot3^{16}+1$ 在冻结的 $10^7$ 以外。本槽逐一试除 $2,\ldots,9278=\lfloor\sqrt p\rfloor$。对 $u=9,25$，两次均得到 $u^{3^{16}}\equiv1$ 和 $u^{3^{15}}\equiv56\,412\,582\ne1\pmod p$，故两阶都等于 $43\,046\,721=3^{16}$，$\operatorname{top}(p)=3$。由 §6，同一个固定零目标的质量恰为 $1/43\,046\,721$。该素数的 $m=I=1$。它没有被填进旧面板。

**FINITE COMPUTATION（未截断子族的有限前缀）** 对 $15\le r\le30$ 的全部 16 个整数 $P=2h+1,\ h=3^r$，作如下精确检查。令 $t=9$ 或 $25$、$u=t^{h/3}\bmod P$。若 $u^3\equiv1\bmod P$ 且 $\gcd(u-1,P)=1$，则对每个素因子 $q\mid P$ 都有 $\operatorname{ord}_q(t)=h$。所以 $q\ge h+1>\sqrt{2h+1}$，$P$ 必为素数且 $m=1$。反之，若 $P$ 为素数且 $m=1$，两底至少有一个能通过该检验。对未通过的本次 13 个候选，另逐一验证 $2^{P-1}\not\equiv1\bmod P$，均为合数。计算仅涉及这 16 个指定整数，最大为 49 位二进制数。

| $r$ | $P$ | 通过的底 | $(h_3,h_5)$ |
|---:|---:|---|---|
| 16 | 86,093,443 | 9、25 | $(3^{16},3^{16})$ |
| 17 | 258,280,327 | 25 | $(3^{15},3^{17})$ |
| 30 | 411,782,264,189,299 | 9、25 | $(3^{30},3^{30})$ |

**PROVED（式 (1) 中实际形状的窗口外数值）** 记 $L=3^{-16}+3^{-17}+3^{-30}=6377293/205891132094649$。对 $r>30$，纯幂形状中的素数必须满足 $r\not\equiv3\bmod4$ 且 $r\not\equiv1\bmod6$。当 $r\equiv3\bmod4$ 时 $3^r\equiv2\bmod5$，候选数被 5 整除。第二个剩余类的候选数被 7 整除，因为 $3^6\equiv1\bmod7$ 且 $2\cdot3+1=7$。按模 12 的允许余类，首项 $u$ 分别为 $32,33,34,36,38,40,41,42$。凸性给出
$$
 \sum_{a\ge0}(u+12a)^{-3}
 \le\int_{-1/2}^\infty(u+12x)^{-3}\,dx
 =\frac1{24(u-6)^2}.
$$
这是逐个在 $[a-1/2,a+1/2]$ 上用中点处的值不超过平均值。这个估计也将用于最后一段未检验的全部指数。先考虑整个第 3 轮 $p>10^7,\ m=1$ 的实际 $c=(1,0)$ 质量 $M_{\rm unit}$。此时 $H=3^r,\ p=2\cdot3^r+1$。各允许余类的几何级数给出
$$
 L\le M_{\rm unit}\le L+
 \frac{\sum_{u\in\{32,33,34,36,38,40,41,42\}}3^{-u}}{1-3^{-12}}
 =\frac{282429056503}{9118231936698355380}. \tag{7}
$$
区间宽度为 $21529/27354695810095066140<8\cdot10^{-16}$。

**FINITE COMPUTATION（$\mathcal L$ 的窗口前缀）** 对 $\ell=3,K=1$，有 $t=2,\chi_3=1,d_\ell=8$，故 §2 的整个有界费用子族恰是 $m^8\le H$。对 $1\le k\le30,\ h=3^k$，逐个取正奇数 $m^8\le h$、$P=1+2mh>10^7$，共有 217 个 $(k,m)$，最大 $P=25\,118\,718\,115\,547\,179$（55 位）。有效素数必须有 $9^h=25^h=1\bmod P$，且两个底数的 $h/3$ 次幂不全为 1；同一个候选整数若在不同 $k$ 出现，至多能通过一个准确阶检验。在 $h$ 次幂检验中，211 对的两个底数均失败，2 对仅底数 9 通过，1 对仅底数 25 通过。通过两底并满足准确阶条件的仅 $(16,1),(17,1),(30,1)$。每个都有至少一个底数 $t$ 满足 $\gcd(t^{h/3}-1,P)=1$，并且 $(h+1)^2>P$。如同上面的素性证书，每个素因子都须大于 $\sqrt P$，故它们全部是所需素数。此次精确算术排除的是错误的阶或非素候选，无需为每个被排除者判定属于哪种情况。

**PROVED（(1) 的 $B$ 在这个窗口的值域）** 设 $M_{\rm grow}$ 为 $p>10^7,\operatorname{top}(p)=3,\ m^8\le H$ 的实际 $c=(1,0)$ 质量。每个 $k\ge31$ 至多有 $(1+3^{k/8})/2$ 个正奇数 $m$。由于 $3^{31/8}<71$ 且 $3^{1/8}<7/6$，从 $k=31$ 起按两个几何级数计得
$$
 0\le M_{\rm grow}-L\le
 \frac{3/2+71/(1-7/18)}{2\cdot3^{31}}
 =\frac{863}{9059209812164556}<10^{-13}.
$$
故此处 (1) 中 $B$ 可直接取 $280601755/9059209812164556$。这个集合包含所有 $m=1$ 的本轮素数，又容许奇余因子 $m$ 随阶无界。纯幂形状 $p=2\cdot3^r+1$ 允许 $m^8>H$，还需另外计数。

**FINITE COMPUTATION（判定有限指数属于哪个子族）** 取 $31\le r\le288$ 中满足上述模 4 和模 6 条件的全部 172 个整数。令 $P=1+2\cdot3^r$、$k=\lceil8r/9\rceil-1$。对每个 $P$ 均逐一确认 $9^{3^k},25^{3^k}$ **两个**都不等于 $1\bmod P$；逐次立方 $k$ 次与直接模幂的结果完全相符。最大模数为 458 位。此检验无需认定任何 $P$ 为素数。若 $P$ 确为素数，两阶都是 $3^r$ 的约数，因此两阶均至少为 $3^{k+1}$；特别是 $H=3^i$ 且 $i\ge k+1=\lceil8r/9\rceil$。因此 $m=3^{r-i}$ 满足 $m^8\le H$。这把这一段的全部实际素数归入刚才计费的子族；前 16 个指数中的三个命中也已归入其中。

**PROVED（合并两种已计费形状在冻结窗口外的实际质量）** 在 $r>288$ 时，按模 12 的允许余类，起点 $u$ 为 $290,292,293,294,296,297,298,300$。分别把 §4 的 $12/(5r^3)$ 和上述中点积分用于八个级数。于是，对 $p>10^7,\operatorname{top}(p)=3$，以 $M_\cup$ 表示满足 $m^8\le H$ **或** $p=2\cdot3^r+1$ 的全部实际 $c=(1,0)$ 质量，则
$$
 L\le M_\cup\le\frac{280601755}{9059209812164556}
   +\frac1{10}\sum_{b\in\{284,286,287,288,290,291,292,294\}}\frac1{b^2}
 <\frac1{100000}.
$$
这个上界约为 $9.6127593\cdot10^{-6}$。由于 §6 的同一奇偶类和同一零目标在每个素数上都达到 $1/H$，这个数也对所有四类和所有固定目标统一适用。前缀只进行必要阶检验，在论证 $r>288$ 的部分使用了全部指数均成立的 packing 不等式。这里给出的是 (1) 所处理子族的窗口外质量。

**FINITE COMPUTATION（其他控制）** 对下列六个已命名的素数，直接生成两个乘法轨道，计算 $(-3\langle9\rangle)\cap\langle25\rangle$ 的大小。此表只检查这六个输入。

| $p$ | $h_3$ | $h_5$ | $\#F_p^{(1,0)}(0)$ |
|---:|---:|---:|---:|
| 7 | 3 | 3 | 3 |
| 19 | 9 | 9 | 9 |
| 163 | 81 | 27 | 27 |
| 487 | 243 | 27 | 27 |
| 1459 | 729 | 243 | 243 |
| 39367 | 19683 | 243 | 243 |

对 $p=271$ 得 $(h_3,h_5,H,D,\ell,m,I)=(15,27,27,135,5,5,1)$。对 $k=1,2,3,4$ 的四个共同 primitive 商 $Q_k$，直接取 gcd 得 $7,19,109,163$；其中 $109\equiv1\bmod4$，由 (6) 的 inert 条件排除。对九个有序 primitive 桶 $(a,b)=(1,1),(3,3),(9,9),(3,9),(9,3),(15,27),(27,15),(81,27),(27,27)$，所得 $P(a,b)$ 依次为 $8,7,19,1,1,271,1,163,109$。这也直接区分了 $(15,27)$ 和 $(27,15)$。对三个小筛表 $(a,z)=(6,35),(10,35),(30,49)$，逐个构造全部权重（分别为 11、12、13 个），用有理数检查 $|\lambda_d|\le1$ 和 (4)。每表另在 $L=1,17,300$ 直接核对平方和的上下界。算术与比较均为整数或精确有理数。这些控制检验实现和边界情形，(1) 的无限范围来自证明。

在 $(K,J,\lambda)=(0,1,1),(0,1,256),(1,1,1),(5,1,1),(0,5,4)$、$X=2,10^7$、$\ell=3,5$ 的 20 种组合上，分类上述八个命名素数，用 Fraction 逐次验证被剔除的实际倒数阶和没有超过 (1) 的误差。双线性式筛用同样三个小筛表，各在 $L=7,53,200$ 比较实际素数对数、平方权和及精确主项加误差。对 $p=7,19,59,163,271$ 的四类与全部 targets 逐一枚举，平方消去根号后检查 §6 的非零 Jacobi bound，同时逐类核对零目标计数。其中 $p=59,\ (h_3,h_5)=(29,29)$，四类都是零目标计数为 0，另有 29 个 targets 各有 14 个点，29 个各有 15 个点。因此 $\max_c w_{59}^c=15/841<1/29$。这给出一个实际单素数，说明不能把第 3 轮的取等断言移到一般轮。对这五个素数还将长度 $0,1,2,5$ 的关系检验与枚举整方框的结果逐一对照。带符号 packing 的两次平移分别为 $(0,0,0)$、$(1/7,2/7,3/7)$，在 $p=163$ 得到 39 与 23 个互异剩余类，在 $p=86\,093\,443$ 得到 1859 与 1668 个，程序另检查七个命名输入的正卦限。每组测试都只以其指定的有限范围作为证据。

下列完整验证器仅用 Python 3.9 及以上版本的标准库。重放命令为 `python3 -IS W4-R02-S2_verify.py`。若把冻结的 `fibrekit(7).py` 路径作为最后一个参数，程序还对八个指定素数比较 `is_inert`、`periods`、`top_prime`。成功结束时打印 `PASS` 与该次实测秒数。此程序的检验对象是 §8 指定的指数对、素数和筛表，没有重算 $10^7$ 面板。

```python
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path
from time import perf_counter
import runpy
import sys


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def orbit(base, p):
    residues = set()
    x = 1
    while x not in residues:
        residues.add(x)
        x = base * x % p
    assert x == 1
    return residues


def mobius(n):
    sign = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            sign = -sign
            if n % d == 0:
                return 0
        d += 1
    return -sign if n > 1 else sign


def phi(n):
    value = n
    for q in prime_divisors(n):
        value -= value // q
    return value


def prime_divisors(n):
    divisors = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            divisors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        divisors.append(n)
    return divisors


def sieve_control(a, z):
    ds = [d for d in range(1, z + 1) if gcd(d, a) == 1 and mobius(d)]
    mass = sum(Fraction(1, phi(d)) for d in ds)
    weights = {
        d: d * sum(Fraction(mobius(r // d) * mobius(r), phi(r))
                   for r in ds if r % d == 0) / mass
        for d in ds
    }
    assert weights[1] == 1 and max(map(abs, weights.values())) == 1
    quadratic = sum(weights[d] * weights[e] / lcm(d, e)
                    for d in ds for e in ds)
    assert quadratic == 1 / mass
    for bound in (1, 17, 300):
        majorant = sum(sum(v for d, v in weights.items()
                            if (1 + a * m) % d == 0) ** 2
                       for m in range(1, bound + 1))
        prime_count = sum(1 for m in range(1, bound + 1)
                          if 1 + a * m > z and is_prime(1 + a * m))
        assert prime_count <= majorant <= bound / mass + len(ds) ** 2
    return len(ds)


def two_form_control(a, z):
    ds = [d for d in range(1, z + 1) if gcd(d, a) == 1 and mobius(d)]

    def factors(d):
        density, weight = Fraction(1), Fraction(1)
        for q in prime_divisors(d):
            density *= Fraction(2, q)
            weight *= Fraction(2, q - 2)
        return density, weight

    mass = sum(factors(r)[1] for r in ds)
    weights = {}
    for d in ds:
        total = sum(mobius(r // d) * mobius(r) * factors(r)[1] for r in ds if r % d == 0)
        weights[d] = total / (mass * factors(d)[0])
    assert weights[1] == 1 and max(map(abs, weights.values())) == 1
    quadratic = sum(weights[d] * weights[e] * factors(lcm(d, e))[0] for d in ds for e in ds)
    assert quadratic == 1 / mass
    for cutoff in (7, 53, 200):
        upper = sum(sum(w for d, w in weights.items() if n * (1 + a * n) % d == 0) ** 2
                    for n in range(1, cutoff + 1))
        count = sum(1 for n in range(1, cutoff + 1)
                    if n > z and is_prime(n) and is_prime(1 + a * n))
        error = sum(2 ** len(prime_divisors(d)) for d in ds) ** 2
        assert count <= upper <= cutoff / mass + error
    return len(ds)


def prime_list(limit):
    return [q for q in range(3, limit + 1, 2) if is_prime(q)]


def shell_budget(j, s, scale):
    return scale * (j + 1) ** s * (1 + j.bit_length()) ** 2


def factor_shape(p):
    value = (p - 1) // 2
    exponents = []
    for q in (3, 5):
        count = 0
        while value % q == 0:
            value //= q
            count += 1
        exponents.append(count)
    return value, *exponents


def shape_cutoff(cutoff, scale):
    exponent, power = 0, 1
    while 2 * (power * 5) + 1 <= cutoff:
        power *= 5
        exponent += 1
    return max(scale, exponent)


def shape_weights(d):
    width = 1
    while 3 ** (2 * width) < (2 * d) ** 3:
        width += 1
    j = d.bit_length() - 1
    density = 1 if d == 1 else 2 ** j * j * (j + 1)
    return width, density


def relation_radius(j, scale):
    allowance = 2 ** j // (32 * scale * (1 + j.bit_length()) ** 2)
    lo, hi = 0, 1
    while hi ** 3 <= allowance:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid ** 3 <= allowance:
            lo = mid
        else:
            hi = mid
    return lo


def has_short_relation(p, radius):
    if any(pow(25, v, p) == 1 for v in range(1, radius + 1)):
        return True
    axis = {pow(25, v, p) for v in range(-radius, radius + 1)}
    return any(pow(9, u, p) in axis for u in range(1, radius + 1))


def packing_control(p, h3, h5):
    d, a, b = factor_shape(p)
    assert d == 1
    r = a + b
    order = max(h3, h5)
    signs = [1 if pow(q, order, p) == 1 else -1 for q in (2, 3, 5)]
    assert all(pow(s * q, order, p) == 1 for s, q in zip(signs, (2, 3, 5)))
    residues = set()
    count = 0
    for i in range(6 * r // 4 + 1):
        for j in range((6 * r - 4 * i) // 6 + 1):
            for k in range((6 * r - 4 * i - 6 * j) // 9 + 1):
                value = ((signs[0] * 2) ** i * (signs[1] * 3) ** j
                         * (signs[2] * 5) ** k)
                assert abs(value) <= 3 ** r
                residues.add(value % p)
                count += 1
    assert len(residues) == count <= order and r ** 3 <= 6 * count
    return count


def euler_product(primes):
    value = Fraction(1)
    for q in primes:
        value *= Fraction(q, q - 1)
    return value


def height_exponent(ell):
    euler = euler_product(prime_list(ell))
    chi = 0
    while 2 ** chi < euler:
        chi += 1
    return 2 * (ell - 1).bit_length() * (chi + 1)


def classify(p, h3, h5, ell, k_cap, j_start, scale, cutoff=2):
    """Inputs are one prime and its certified periods and top."""
    big, small = max(h3, h5), min(h3, h5)
    joint = lcm(h3, h5)
    index = (p - 1) // (2 * big)
    if 0 < 2 * k_cap < ell:
        degree = height_exponent(ell)
        if index ** degree <= k_cap ** degree * big:
            return "index-sector"
    elif index <= k_cap:
        return "index-sector"
    if small < 2 ** j_start:
        return "finite-small-order"
    s = len(prime_list(ell))
    j, i = big.bit_length() - 1, small.bit_length() - 1
    budget = shell_budget(j, s, scale)
    ell_factor = ell // gcd(ell, big)
    assert index % ell_factor == 0
    v = index // ell_factor
    if v * budget <= big * (1 + (v.bit_length() - 1) // 2):
        return "progression"
    if v > 1:
        largest = max(prime_divisors(v))
        a = v // largest
        u = a.bit_length() - 1
        eta = 2 if a == 1 else 2 ** u * u * (u + 1)
        euler = euler_product(prime_list(ell))
        sieve_price = 1024 * (euler * Fraction(a, phi(a))) ** 2 + 160
        g = 1 + (largest.bit_length() - 1) // 2
        if eta * sieve_price * largest * budget <= big * g ** 2:
            return "two-prime-sieve"
    if big * (p.bit_length() - 1) >= small * shell_budget(i, s, scale):
        return "prime-product"
    smooth_limit = max(ell, isqrt(j + 1))
    rough = (p - 1) // (2 * joint)
    smooth_choices = 1
    for q in prime_list(smooth_limit):
        while rough % q == 0:
            rough //= q
        smooth_choices *= 1 + (budget - 1) // (q.bit_length() - 1)
    if rough * scale * (j + 1) ** 2 * smooth_choices <= 2 ** j:
        return "smooth-part"
    if has_short_relation(p, relation_radius(j, scale)):
        return "short-relation"
    if ell == 3:
        d, a, b = factor_shape(p)
        width, density = shape_weights(d)
        if a + b > shape_cutoff(cutoff, scale) * width * density:
            return "smooth-shape"
    return "residual"


def smooth_prefix(primes, cutoff):
    values = [1] if cutoff >= 1 else []
    for q in primes:
        expanded = []
        for n in values:
            while n <= cutoff:
                expanded.append(n)
                n *= q
        values = expanded
    return sum((Fraction(1, n) for n in values), Fraction(0))


def bounded_index(ell, k_cap, cutoff):
    primes = prime_list(ell)
    euler = euler_product(primes)
    bound = Fraction(0)
    for m in range(1, k_cap + 1, 2):
        factor = ell // gcd(ell, m)
        limit = (cutoff - 1) // (2 * m * factor)
        bound += (euler - smooth_prefix(primes, limit)) / factor
    return euler, bound


def index_price(ell, k_cap, cutoff):
    expanded = 0 < 2 * k_cap < ell
    k = 2 * k_cap if expanded else k_cap
    euler, price = bounded_index(ell, k, cutoff)
    if k < ell:
        t = (ell - 1).bit_length()
        factor = 1 + (2 * t * t).bit_length()
        price = min(price, Fraction(k * (52 * factor + 8), ell))
    if expanded:
        price += Fraction(20 * k_cap, ell)
    return euler, price


def signed_translation(p, h3, h5, numerators):
    shifts = numerators
    denominator = 7
    d, a, b = factor_shape(p)
    width, _ = shape_weights(d)
    r = a + b
    order = max(h3, h5)
    generators = [q if pow(q, order, p) == 1 else -q for q in (2 * d, 3, 5)]
    assert all(pow(q, order, p) == 1 for q in generators)
    seen = set()
    for i in range(-r - 1, r + 2):
        for j in range(-r - 1, r + 2):
            for k in range(-r - 1, r + 2):
                weighted = [w * (denominator * x - shift)
                            for w, x, shift in zip((4 * width, 6, 9), (i, j, k), shifts)]
                if max(sum(max(0, y) for y in weighted),
                       sum(max(0, -y) for y in weighted)) > denominator * 3 * r:
                    continue
                value = (pow(generators[0], i, p) * pow(generators[1], j, p)
                         * pow(generators[2], k, p)) % p
                assert value not in seen
                seen.add(value)
    assert len(seen) <= order and 5 * r ** 3 <= 12 * width * order
    return len(seen)


def power_shape_prefix():
    hits = []
    lower = Fraction(0)
    for r in range(15, 31):
        h = 3 ** r
        p = 2 * h + 1
        witnesses = []
        for base in (9, 25):
            u = pow(base, h // 3, p)
            if pow(u, 3, p) == 1 and gcd(u - 1, p) == 1:
                witnesses.append(base)
        if not witnesses:
            assert pow(2, p - 1, p) != 1
            continue
        exponents = []
        for base in (9, 25):
            e = r
            while e and pow(base, 3 ** (e - 1), p) == 1:
                e -= 1
            exponents.append(e)
        hits.append((r, witnesses, exponents))
        lower += Fraction(1, h)
    assert hits == [(16, [9, 25], [16, 16]), (17, [25], [15, 17]),
                    (30, [9, 25], [30, 30])]
    assert lower == Fraction(6377293, 205891132094649)
    starts = [u for u in range(31, 43) if u % 4 != 3 and u % 6 != 1]
    periodic_tail = sum(Fraction(1, 3 ** u) for u in starts) / (1 - Fraction(1, 3 ** 12))
    upper_unit = lower + periodic_tail
    assert periodic_tail == Fraction(21529, 27354695810095066140)
    assert upper_unit == Fraction(282429056503, 9118231936698355380)
    print("prefix", hits)
    print("unit-index interval", lower, upper_unit)


def growing_index_prefix():
    tested = 0
    hits = []
    failed = {(False, False): 0, (True, False): 0, (False, True): 0}
    largest = 0
    for k in range(1, 31):
        order = 3 ** k
        m = 1
        while m ** 8 <= order:
            p = 1 + 2 * m * order
            m += 2
            if p <= 10 ** 7:
                continue
            largest = max(largest, p)
            tested += 1
            tests = tuple(pow(t, order, p) == 1 for t in (9, 25))
            if tests != (True, True):
                failed[tests] += 1
                continue
            preceding = [pow(t, order // 3, p) for t in (9, 25)]
            if preceding == [1, 1]:
                continue
            assert (order + 1) ** 2 > p
            assert any(gcd(value - 1, p) == 1 for value in preceding)
            hits.append((k, (p - 1) // (2 * order)))
    assert tested == 217 and largest == 25118718115547179
    assert failed == {(False, False): 211, (True, False): 2, (False, True): 1}
    assert hits == [(16, 1), (17, 1), (30, 1)]
    assert 3 ** 31 < 71 ** 8 and 3 * 6 ** 8 < 7 ** 8
    tail = (Fraction(3, 2) + 71 / (1 - Fraction(7, 18))) / (2 * 3 ** 31)
    lower = sum(Fraction(1, 3 ** k) for k, m in hits)
    assert tail == Fraction(863, 9059209812164556) < Fraction(1, 10 ** 13)
    print("growing index", tested, largest.bit_length(), "bits", hits, lower, lower + tail)
    return lower + tail


def pure_or_growing(growing_upper):
    candidates = [r for r in range(31, 289) if r % 4 != 3 and r % 6 != 1]
    assert len(candidates) == 172
    for r in candidates:
        p = 2 * 3 ** r + 1
        k = (8 * r + 8) // 9 - 1
        assert 9 * k < 8 * r <= 9 * (k + 1)
        for t in (9, 25):
            residue = t
            for _ in range(k):
                residue = residue ** 3 % p
            assert residue == pow(t, 3 ** k, p) and residue != 1
    starts = [r for r in range(289, 301) if r % 4 != 3 and r % 6 != 1]
    upper = growing_upper + sum(Fraction(1, 10 * (r - 6) ** 2) for r in starts)
    assert upper < Fraction(1, 100000)
    assert (10 ** 7 - 1) ** 3 > 30 ** 3 * 2 ** 55
    assert Fraction(36, 275) + Fraction(1, 100000) < Fraction(131, 1000)
    assert max((2 * 3 ** r + 1).bit_length() for r in candidates) == 458
    print("pure or growing", len(candidates), starts, upper)


def check_character_bound(p):
    first, second = orbit(9, p), orbit(25, p)
    a, b = len(first), len(second)
    d, e = (p - 1) // a, (p - 1) // b
    units = d + e + gcd(d, e) - 3
    radicals = d * e - 1 - units
    plain = p - 2 + units
    for c1, c2 in ((0, 0), (0, 1), (1, 0), (1, 1)):
        counts = [0] * p
        for x in first:
            for y in second:
                counts[(3 ** c1 * x + 5 ** c2 * y) % p] += 1
        opposite = pow(3 ** c1 * 5 ** c2, (p - 1) // 2, p) == p - 1
        assert counts[0] == (gcd(a, b) if opposite else 0)
        excess = max(0, max(counts[1:]) * d * e - plain)
        assert excess ** 2 <= radicals ** 2 * p
        if p == 59:
            assert counts[0] == 0 and counts.count(14) == counts.count(15) == 29
    return a, b


def check_relations(p):
    for radius in (0, 1, 2, 5):
        direct = any((u != 0 or v != 0) and pow(9, u, p) * pow(25, v, p) % p == 1
                     for u in range(-radius, radius + 1)
                     for v in range(-radius, radius + 1))
        assert has_short_relation(p, radius) == direct
    for j in (1, 3, 8, 16, 25, 47):
        for scale in (1, 15):
            u = relation_radius(j, scale)
            coefficient = 32 * scale * (1 + j.bit_length()) ** 2
            assert coefficient * u ** 3 <= 2 ** j < coefficient * (u + 1) ** 3


def primitive_pair(a, b):
    def common(x, y):
        return gcd(9 ** x - 1, 25 ** y - 1)

    value = common(a, b)
    parents = 1
    for q in prime_divisors(a):
        parents *= common(a // q, b)
    for q in prime_divisors(b):
        parents *= common(a, b // q)
    while (old := gcd(value, parents)) > 1:
        value //= old
    return value


def test_split(named):
    cases = [(0, 1, 1), (0, 1, 256), (1, 1, 1), (5, 1, 1), (0, 5, 4)]
    checks = 0
    for k_cap, j_start, scale in cases:
        for cutoff in (2, 10 ** 7):
            for ell in (3, 5):
                euler, index_bound = index_price(ell, k_cap, cutoff)
                error = ((16 * euler + 12) / j_start.bit_length()
                         + Fraction(1, j_start)) / scale
                if ell == 3:
                    error += Fraction(3, shape_cutoff(cutoff, scale))
                accounted = Fraction(0)
                for p, a, b in named:
                    if p <= cutoff or (5 if p == 271 else 3) != ell:
                        continue
                    branch = classify(p, a, b, ell, k_cap, j_start, scale, cutoff)
                    if branch not in ("finite-small-order", "residual"):
                        accounted += Fraction(1, max(a, b))
                assert 0 <= accounted <= index_bound + error
                checks += 1
    assert classify(86_093_443, 3 ** 16, 3 ** 16, 3, 0, 1, 1) == "progression"
    assert classify(271, 15, 27, 5, 5, 1, 1) == "index-sector"
    assert bounded_index(3, 1, 10 ** 7)[1] == Fraction(1, 2 * 3 ** 14)
    print("finite-split", checks, "exact inequalities")


def run(reference_path=None):
    p = 86_093_443
    order = 3 ** 16
    assert isqrt(p) == 9278 and is_prime(p)
    assert p == 2 * order + 1 and p % 4 == 3
    for b in (9, 25):
        assert pow(b, order, p) == 1
        assert pow(b, order // 3, p) == 56_412_582
    print("outside", p, order, order, Fraction(1, order))

    controls = [(7, 3, 3), (19, 9, 9), (163, 81, 27), (487, 243, 27),
                (1459, 729, 243), (39367, 19683, 243)]
    for q, a, b in controls:
        assert q % 4 == 3 and is_prime(q)
        orbit3, orbit5 = orbit(9, q), orbit(25, q)
        zero = len({-3 * x % q for x in orbit3} & orbit5)
        assert (len(orbit3), len(orbit5), zero) == (a, b, min(a, b))
        print("zero", q, a, b, zero)

    assert is_prime(271) and 271 % 4 == 3
    a, b = len(orbit(9, 271)), len(orbit(25, 271))
    assert (a, b, lcm(a, b), 270 // (2 * max(a, b))) == (15, 27, 135, 5)
    print("top-not-dividing-H", 271, a, b, 5)

    last = gcd(9 - 1, 25 - 1)
    for k, expected in enumerate((7, 19, 109, 163), 1):
        h = 3 ** k
        now = gcd(9 ** h - 1, 25 ** h - 1)
        assert now % last == 0 and now // last == expected
        assert gcd(now // last, last) == 1 and is_prime(expected)
        print("primitive", k, expected, expected % 4)
        last = now

    ordered_cases = {(1, 1): 8, (3, 3): 7, (9, 9): 19, (3, 9): 1,
                     (9, 3): 1, (15, 27): 271, (27, 15): 1,
                     (81, 27): 163, (27, 27): 109}
    assert all(primitive_pair(a, b) == value for (a, b), value in ordered_cases.items())
    print("primitive ordered pairs", len(ordered_cases))

    for a, z in ((6, 35), (10, 35), (30, 49)):
        print("sieve", a, z, sieve_control(a, z))
        print("two-form sieve", a, z, two_form_control(a, z))

    named = controls + [(271, 15, 27), (p, order, order)]
    test_split(named)
    power_shape_prefix()
    pure_or_growing(growing_index_prefix())
    for small_prime in (7, 19, 59, 163, 271):
        assert is_prime(small_prime)
        check_relations(small_prime)
        print("character bounds", small_prime, check_character_bound(small_prime))
    for q, a, b in ((163, 81, 27), (p, order, order)):
        for shift in ((0, 0, 0), (1, 2, 3)):
            print("translated packing", q, shift, signed_translation(q, a, b, shift))
    packing_counts = [packing_control(q, a, b) for q, a, b in named if q != 271]
    print("signed packing", packing_counts)

    if reference_path:
        ref = runpy.run_path(str(Path(reference_path)))
        for q, a, b in named:
            assert ref["is_inert"](q) and ref["periods"](q) == (a, b)
            assert ref["top_prime"](q) == (5 if q == 271 else 3)
        print("fibrekit matched", len(named))


if __name__ == "__main__":
    start = perf_counter()
    run(sys.argv[1] if len(sys.argv) > 1 else None)
    print("PASS, elapsed_seconds", round(perf_counter() - start, 6))
```

## 9. 冻结输入、审查与计时

本槽提交一个 D-ARITH 候选命题。审查状态沿用冻结记录，W4-R01-S1 的记录为 PENDING 0/2。X06 的 founder intake 为 0e0e0d0c0b0cd9a020cc402cdb9650c1d95f4999，integration base 为 f89ccb89c7afeb5302b2cb088a0ba002c3efb2ec。本报告的同槽交叉核算没有独立 referee 身份，尚无人类数学审查。一般 (*) 项、S1 的未截断扩展、(N) 和 A303656 保持 UNRESOLVED。

| 冻结文件 | SHA-256 |
|---|---|
| 01_PROBLEM_DOSSIER(8).md | d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660 |
| A(5).md | 0575414637fffc8f810e0f67819b4d4119eb6ce6c21230119a517cb57491d3cf |
| D-CRIT-report(2).md | 030e4bbef4f2c807ecd804a430257bba011fc530db751596edb86bae165eac57 |
| X06-VERIFICATION(3).md | a91eccb48f367a3875c797953364d32b67c223d890dc3138fb2fe49500839421 |
| fibrekit(7).py | ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674 |
| prompt(8).txt | 14c97dbad9f38b2e6e08df8f3f88f597b26519bb31b222ebb8d268088c68a592 |

计时采用主会话的 UTC 墙钟。2026-12-07 08:58:07 至 10:28:13，跨度为 90 分 6 秒，涵盖数学推导、冻结来源核对、证明审查和最终验证器重放。没有以等待补时或累计并行协作时长。平台提供墙钟与程序计时，未提供可独立核验的逐分钟数学思考工时。此次工作没有触及强制时限。

=== RESULT CARD ===
Claim ID: W4-R02-S2
Lane / sub-task / target: A / A4 / D-ARITH
Headline (one sentence): 单轮质量可归约到显式剩余和，且第 3 轮在冻结窗口外满足 m⁸≤H 或 p=2·3ʳ+1 的全部实际零目标质量小于 10⁻⁵。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 按报告 §2 的定义，0≤A(V)−S(V)−Z(V)≤B+[(16Eℓ+12)/r_J+1/J]/λ+1_{ℓ=3}·3/n_X。K=0、J=1 时，对任一固定 λ，被剔除部分有可计算的收敛模数。ℓ=3、c=(1,0) 时实际质量等于 A(V)。X=10⁷ 时，m⁸≤H 子族的质量在 [6377293/205891132094649, 280601755/9059209812164556] 内，并入所有 p=2·3ʳ+1 后仍小于 10⁻⁵。
Hypotheses / conditions (verbatim): 令 $\ell$ 为奇素数，$X\ge2$ 为实数，$K,J,\lambda$ 为整数，满足 $K\ge0$、$J\ge1$、$\lambda\ge1$。令 $V$ 为任意有限个互异素数 $p>X,\ p>3,\ p\equiv3\pmod4,\ \operatorname{top}(p)=\ell$ 的集合，且 $c\in\{0,1\}^2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 定义 4548059e32dbbec29cc6bf597bea3591698a380c 和冻结 fibrekit。W4-R01-S1 与 X06 仅提供窗口和反控制的出处。证明自足，未使用外部定理或 S1 的条件扩展。
Proof location (section numbers of this report): §§2–5 给出单轮不等式、逐项预算和筛证明。§6 给出有效归约、准确阶计数及取等。§7 说明有效性缺口。§8 给出窗口实例、整数证书和完整验证器。
Most fragile step: 两条一次式的平方筛需按不同禁余类计误差。带符号 packing 需同时排除分子等于分母及其相反数的模 p 碰撞。
Numerical checks done (what, code location, result): §8 和 W4-R02-S2_verify.py。保留 86,093,443 的两个 3¹⁶ 阶；217 个指数对恰有三个命中；172 个指定指数全通过归入 m⁸≤H 的检验；另核对 16 个纯幂候选、有序 primitive 桶、两种筛权、零目标与非零目标。全部 PASS。
What this does NOT show: 一般剩余和的有效总上界、未截断 distorted second moment、(N) 和 A303656 均未解决。
Inputs still missing for the target: 对 §2 (*) 内、从给定 X 开始的不同惰性 primitive 素因子作有效加权计数，或给出能覆盖未知起点及中间例外的同等预算。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 固定 ℓ=3，将 §6 的 Q_k 限制到 (*)，证明其不同惰性素因子计数具有从 X=10⁷ 开始的可核验加权余量。
=== END CARD ===
