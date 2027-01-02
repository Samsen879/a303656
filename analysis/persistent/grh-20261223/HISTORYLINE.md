# 原 (12) 中同阶零线相合大小的临界常数

## 1. 用完整历史给零型多付一档（P-GRH-109 续，PROVED）

本篇首先作纯代数与初等估计，不用 GRH。保持原 schedule C，原 parity、每颗一次指定的目标、真实新旧共同历史。只考察 [CONTROL (373)](CONTROL.md) 的首次达到场景，包含首次达到的**整轮**。允许其它所有目标同时参与。只对实际可解的零型抽取 $0\le v_p\le1$ 的份额。用 [OVERLAP §§1–2](OVERLAP.md) 的 Z 表，$b_{pt}=|\theta_p(r)\cap\theta_t(r)|$。在同一 $D=q^a r$ 内，含自项，计
$$
 C_D(\beta)=\sum_{p,t:\ D_p=D_t=D,\ b_{pt}\ge D^\beta}v_pv_t .
$$
令
$$
 \begin{split}
  l&=1-\beta,\quad \rho=(1+l)/2,\quad P=l/(1+l),\quad R=1/(1+l),\\
  m_0&=P^{-P}R^{-R},\qquad
  c_\beta^\#=-2-\log(m_0^2/\rho)=c_\beta+\log4 .
 \end{split}                                                       \tag{2435}
$$
在本篇 $c_\beta$ 是 (2413) 的常数，$B_{\rho,c}$ 也见该式，$\log$ 为自然对数。

**定理。** 设 $X\ge\exp(\exp(10^6))$，只在 $D>\exp(X^4)$ 取正份额。每个 $D$ 在 $q\le e^X$ 只查 $\beta=0$，在 $q>e^X$ 查 $\beta=i/\lceil\log q\rceil,\ 0\le i<\lceil\log q\rceil$。若
$$
             \boxed{\qquad C_D(\beta)\le B_{\rho,c_\beta^\#}(D)^2 ,
                    \qquad}                                        \tag{2436}
$$
则上述所有份额在原 (12) 的平方价至多 $X^{-8}$。甚至可以不用本轮的并集节省，直接给各自的原条件覆盖比例加权后相加，再平方取真实历史期望。这里仍用原来的 $\kappa_q$。$\beta=0$ 的常数为 $-2-\log4$，$\beta\to1$ 时为 $-2-\log2$，后者与 [FIRSTFACTORS (380)](FIRSTFACTORS.md) 相同。新输入在同一阶内检查；只在 **Z 表** 使用本篇的常数。并未验证无穷多个真实阶上的 (2436)。

证明的关键是给每一对一个整数 $M$，其倒数是两条低位线同时出现的概率。这样可用同一个乘性和控制初始 Haar 价格与实际历史造成的改变量。

## 2. 不同阶之间的交只用于证明

### 2.1 每对的整数

记 $Q_p=q^{v_q(D_p)}$。同一轮任意有序对 $A=(p,t)$（阶可不同）取
$$
 \begin{split}
  e&=(r_p,r_t),\quad c=|\theta_p(e)\cap\theta_t(e)|,\qquad
  M_A=r_pr_t/c,\\
  \mu_A&=v_p v_t/(Q_p Q_t M_A),\qquad
  X_A=\frac{v_p v_t}{Q_p Q_t}\,\mathbf1_{\text{两端低位线同时成立}} .
 \end{split}                                                       \tag{2437}
$$
$M_A$ 不是单颗素数的半周期。原零目标线在固定 parity 下由两个坐标的相同平移化成齐次线。这也可由平方后 $9^{2x+c_1}=25^{2y+c_2}$ 及可解符号看出。因 $D_p$ 为奇数、商群生成阶为 $D_p$，各层均为本原线。由 [ANGLES (114)](ANGLES.md) 或逐个素数幂计算，Haar 下 $\mathbf E X_A=\mu_A$。给定低位后每个终止块比例 $1/Q_p$，自配对同样取两个比例的乘积。若 $M_A=\prod \ell^{j_\ell}$，每个 $\ell$ 形成的相交事件概率恰为 $\ell^{-j_\ell}$。其支撑恰为 $[r_p,r_t]$ 的素因子。

令 $P_A^{<\ell}$ 为此前坐标取实际值、其余坐标作 Haar 平均所得的 $X_A$。写 $M_{A,-}$ 为 $M_A$ 只保留 $<\ell$ 的部分。对任意两对（可相同）有
$$
       \mathbf E_{\rm hist} P_A^{<\ell}P_B^{<\ell}
         \le\mu_A\mu_B I([M_{A,-},M_{B,-}])\,(M_{A,-},M_{B,-}).
                                                                    \tag{2438}
$$
先按 (4) 只对已出现的坐标作一次放大，再按每块交的概率至多等于较小概率估计。未出现部分已经分别平均，所以没有未来因子的 gcd。

### 2.2 给各素数任意正权

给 $\ell<q$ 的每个奇素数取 $0<y_\ell\le\ell$，完全乘性地延拓为 $y(n)$。以下恒在固定 $q$ 下，令
$$
 W_q(y)=\sum_A\mu_A y(M_A),\qquad
 L_y(d)=\sum_{u\mid d}\mu(d/u)u/y(u).
$$
后式的 $\mu$ 为 Möbius 函数。$0\le L_y(d)\le d/y(d)$，因为局部为相邻幂的差。$\lambda\mid c$ 等价于两个方向在 $\lambda$ 上相同。因此
$$
        W_q(y)=\sum_{P^+(d)<q} L_y(d)
                 \sum_\theta
                  \left(\sum_{\substack{p:\ d\mid r_p\\\theta_p(d)=\theta}}
                        \frac{v_p y(r_p)}{D_p}\right)^2 .           \tag{2439}
$$
只取奇 $d$，$P^+(1)=1$。$y_\ell$ 可以远大于 2。此处 $y(M_A)$ 按**带重数**的因子乘，这一点用于 §4 的二次项。

## 3. 两个可选择的指数

### 3.1 参数

$q\le e^X$ 用 OVERLAP §3.3 的小 top 证明，即 [PRIMEMEAN §2.3](PRIMEMEAN.md) 的全约数估计。因 $c_0^\#=-2-\log4$，即使按 (4) 放大，这部分平方价小于 $e^{-X^3/8}$。以下取 $q>e^X$，$x=\log q,\ U=\log x,\ H=x/U,\ N=\lceil x\rceil$。这里 $H$ 是实参数。固定一个网格左端 $\beta$，用 (2435) 的 $\rho,P,R$。以下 $a$ 改指实参数。任选 $h=1,2$，记
$$
 \begin{split}
 a&=\log(x/m_0),\qquad P_*=\max(P,U^{-4}),\\
 A=sx&=\log(xP_*/h)+2U/x,\qquad
 B=wx=\log(xR/h)+2U/x,\\
 L_h&= x-(1-\log h)H-100000 H/U,\qquad
 \sigma=(U+1)/x .
 \end{split}                                                       \tag{2440}
$$
故 $U-4\log U-1\le A,B\le U+1$，$0<s,w\le\sigma<1/16$。同 (2422)，
$$
 w+(l-1/N)s\ge 2\rho(a-\log h)/x .
$$
对 $t>1$ 有
$$
   2\sqrt{\rho\,t\, n_{c_\beta^\#}(t)_+}
          \le L_h+ 2\rho(a-\log h)t/x.                              \tag{2441}
$$
取 $t_*=(1+10/a)x^2/(2\rho a)$。用 (2423) 中的代入及 $\log(1+10/a)\le10/a$，
$$
  a<n_{c_\beta^\#}(t_*)\le
      2a-2+10/a-
       \frac{\log a-\log(m_0^2/(2\rho))-10/a}{2a}
          \le2a-2-400000/a .
$$
前一段配平方给 $x\,n(t_*)/(2(a-\log h))\le L_h$。后一段的导数只需查 $t_*$。如 (2423)，在该点
$$
     n/2+b+b^2/(2n)<a+2<(a-\log h)^2(1+10/a)/a,\qquad
              b=1+1/\log t_* .
$$
凹性给 (2441)。

### 3.2 乘积

令
$$
 \mathcal P_q(y;s,w)=
 \prod_{\ell<q}\frac1{(1-y_\ell\ell^{-1+s})
                   (1-y_\ell\ell^{-1+w})(1-y_\ell\ell^{-1+w-s})}.
$$
只在各因子分母的三个括号均正时使用。令
$$
     F_h=\exp(-x-(1-\log h)H-99000 H/U).
$$
在 (2436) 下有
$$
       \boxed{\qquad W_q(y)\le F_h
         \max_{\beta}\mathcal P_q(y;s,w).\qquad}                   \tag{2442}
$$
这里及以后 $\ell$ 都限奇素数，最大值只取本轮的 $N$ 个网点。

由 (2439) 在每个 $d$ 先按 $D$ 取方向列的三角不等式。列范数平方为同阶的 $\sum v_p v_t\mathbf1_{d\mid b_{pt}}$。按 $D^\beta\le b_{pt}<D^{\beta+1/N}$ 分组，如 (2418) 对各组开方再相加。固定一组，在 $D=q^j d n$ 对 $(j,n)$ 用辅助权 $q^{-j} y(n)n^{-1+s}$ 的 Cauchy。把 $r=dn$，用 $L_y(d)\le d/y(d)$，如 (2419) 得上界
$$
 \frac{\prod_{\ell<q}(1-y_\ell\ell^{-1+s})^{-1}}{q-1}
       \sum_{j,r} q^{-j} y(r)r^{-1-s}
                \sum_{\substack{p,t\text{ 在本组}\\D_p=D_t=q^j r}}
                     v_p v_t \sum_{d\mid b_{pt}} d^s .
$$
最后约数和至多 $D^{(\beta+1/N)s}\prod_{\ell^i\parallel r}\sum_{k=0}^i\ell^{-ks}$。按 (2436)、(2441) 和斜率比较，按 $D$ 引入的上界是 $e^{L_h}D^{s+w}$。对 $j$ 求和给 $(q^{1-s-w}-1)^{-1}$，对 $r$ 求和给 $\mathcal P_q$ 的后两个乘积。最后
$$
 \frac{N^2 e^{L_h}}{(q-1)(q^{1-s-w}-1)}\le F_h ,
$$
因为分母倒数不超过 $4 q^{-2}e^{2U+2}$，且 $1000 H/U>6U$。这给 (2442)。

### 3.3 可反复使用的数值界

取两个区间
$$
   \mathcal U=(q^{1/3},Q_0],\qquad
   \mathcal V=(Q_0,q),\qquad Q_0=\exp(x-128H) .
$$
以下每一项都按相同 $s,w$ 界，对所用 $h$ 的**所有**网点成立。

1. $y_\ell\le2$，且 $\ell>q^{1/3}$ 时 $y_\ell\le h$。则
$$
          \log\mathcal P_q(y;s,w)\le H+50H/U .                     \tag{2443}
$$
2. 对 $h=1$，所有 $y_\ell\le2$ 时对数不超过 $3H$；在 $\mathcal U$ 上放宽为 $y_\ell\le 2e^{64}$ 后不超过 $4H$。
3. 在第 2 项中初始各 $y_\ell\le2$ 且 $\ell\le100$ 时 $y_\ell\le1$。指定任意正奇数 $d$，$P^+(d)<q$。则
$$
   \sum_{A:\,d\mid M_A}\mu_A y(M_A)
     \le F_1 e^{3H}\prod_{\ell^j\parallel d}
                      R_\ell (y_\ell/z_\ell)^j,\qquad
   (R_\ell,z_\ell)=
       \begin{cases}
           (512,\ell^{3/4})&\ell\le100,\\
           (8,\ell^{1-\sigma}/2)&\ell>100 .
       \end{cases}                                                  \tag{2444}
$$

**数值核对。** 这里的 $U\ge e^{10^6}$，用 $e^{U/10}\ge U^{10}$，由指数第 20 项即可。由 (385) 或 (GROWTH §2) 的分部求和（端点 $e^{b/x}$ 与 $e^b/x$，误差至多端点较大者乘 24），
$$
 \begin{split}
   \sum_{\ell<q}\ell^{-1+b/x}
     &\le 24\max(2,e^b/x)+ e^{b/2}\log x+
                                    e^b(1+2/b)/b,\qquad b=A,B,2U+2,\\
   \sum_{\ell<q}\ell^{-1+2\sigma}&\le20 xH,\\
   \sum_{\ell\le q^{1/3}}\ell^{-1+2\sigma}&\le e^{(2U+2)/3}(U+12)
                                                <10^{-6}H/U,\\
   \sum_{\ell\in\mathcal U}\ell^{-1+\sigma}
     &\le 72+2\sqrt x\,U+6e^{-128}H< e^{-100}H .
 \end{split}
$$
最后一行前半积分仍止于 $x/2$，后半以 $1/t\le2/x$ 积至 $x-128H$。第三个 Euler 乘积的一次项在 $y_\ell\le2$ 时合计不超过 $2 e^{B-A}(U+12)\le 2U^4(U+12)$。三个乘积的二次及更高项共小于 200，由 $2\ell^{-1+\sigma}<.8,\ -\log(1-z)-z\le z^2/(1-z)$ 和 $\sum n^{-3/2}\le2$。

对前两个乘积的一次项，先全部取 $y_\ell=h$。写 $p_A=P_*,p_B=R$。有
$$
 h e^b=x p_b e^{2U/x},\qquad
   \sum p_b(U-b)_+\le 2,\qquad
   1/b\le 1/U+2(U-b)_+/U^2 .
$$
中式用 $p\log(1/p)\le1/e$ 及 $\sum p_b\le1+U^{-4}$。因此
$\sum h e^b(1+2/b)/b\le H+20 H/U$，其余项以及小素数多付的部分都在 $30H/U$ 内。这给 (2443)。$h=1$ 时统一将一次项乘二即可得 $3H$。在 $\mathcal U$ 的每个 $2 e^{64}\ell^{-1+\sigma}<1/2$，额外的对数不超过 $12e^{64}e^{-100}H<H$。最后，(2444) 将 $\ell\mid d$ 的 $y_\ell$ 向上换为 $z_\ell$。这些地方的三个 Euler 因子相乘，小素数不超过 $(1-3^{-1/8})^{-3}<512$，其它不超过 8。除回强制的各次幂即可。特别对 $d$ 的次数不必另加 $R_\ell$ 的幂。

## 4. 原核相对 Haar 的费用

下面按**两端的实际交**分类。所有对子都已由 (2442) 的右端控制，所以对非负项作删减时不再需要保持平方或同阶的结构。

### 4.1 先排除带重数的高层和过早的因子

$\ell>q^{1/3}$ 若有 $\ell^2\mid M_A$，对这批直接用 (4)。按 $\ell\le100$ 用 $y_\ell=1$（外付 $2^{100}$），其余用 2，(2444) 给总价
$$
     \le2^{100}F_1 e^{3H}\sum_{\ell>q^{1/3}}8(4\ell^{-1+\sigma})^2
                       \le F_1 e^{-40H}.                            \tag{2445}
$$
这里 $\sum_{n>q^{1/3}}n^{-2+2\sigma}\le4e^{-x/4}$。即使两线均只读到一次方，但方向不同使 $M_A$ 含平方，也包括在这一笔。

以下在 $\mathcal U\cup\mathcal V$ 每个素因子仅出现一次。令
$$
      k_0=\lfloor H/8\rfloor,\qquad k=\lfloor(1-2048/U)H\rfloor .
$$
若 $\mathcal U$ 中至少有 $k_0$ 个因子，仍用 (4)，在 $\mathcal U$ 上取 $y_\ell=2e^{64}$，其余取 2，按 §3.3 第 2 项，价至多 $F_1\exp(4H-64 k_0)\le F_1$。

### 4.2 从最早的 $k$ 个因子上暂去放大

对剩下的任意 $A$，取 $T_A$ 为 $M_A$ 在 $\mathcal U\cup\mathcal V$ 中最小的 $k$ 个因子，不足时取全部。对每项 $X_A$ 应用 [CONTROL (377)](CONTROL.md)。先只计该式的第一部分，即 $T_A$ 内的放大系数换成 1。若两段共有不超过 $k$ 个因子，则按 $h=1$ 用 (2443)，价至多 $F_1 e^{H+50H/U}$。若有超过 $k$ 个因子，则按 $h=2$，乘 $2^{-k}$，价至多
$$
        F_2\exp(H+50 H/U-k\log2)
               \le q^{-1}\exp(-96000 H/U).                         \tag{2446}
$$
这是 (2440) 令 $h=2$ 的用处。等号处的 $1-\log2$ 不能换回 1 而沿用同一个 Euler 上界。

### 4.3 误差项保留共同的过去

对 (377) 的 $Z_\ell$，若 $\ell\in\mathcal U$ 则其每对在 $\mathcal U\cup\mathcal V$ 且早于 $\ell$ 的因子至多 $k_0$ 个，若 $\ell\in\mathcal V$ 则至多 $k$ 个。依次将这个数记为 $b$。取
$$
     v=1/(4096\sqrt x),\qquad
     y_p=\begin{cases}
         1&p\le100,\\
         2v&q^{1/3}<p<\ell,\\
         2&\text{其余 }p<q .
      \end{cases}
$$
本段 $p$ 是低位素数。用 (2438)，其过去的放大至多按两对各自的素数支撑付 2 之积，未来用 (377) 中各自的确定性放大。$p\le100$ 合计另用 $2^{200}$。当前 $\ell$ 无需放大，但用 $y_\ell=2$ 仍上界。展开过去的 gcd，以 $\varphi$ 记 Euler 函数，得到
$$
   \mathbf E_{\rm hist} Z_\ell^2
      \le 2^{200} v^{-2b}
            \sum_{P^+(d)<\ell}\varphi(d)
                   \left(\sum_{A:\ell d\mid M_A}\mu_A y(M_A)\right)^2 .
                                                                    \tag{2447}
$$
因为 $v<1$，只对最初的限制表插入 $v^{\sum_{q^{1/3}<p<\ell}\nu_p(M_A)-b}\ge1$，此后扩回全部对子。若先放回高层就没有指数至多 $b$ 这一保证。$d$ 的素因子与当前 $\ell$ 分离，当前的强制因子可按 (2444) 单独提出。

按 (2444)，去掉当前因子后，(2447) 的约数和所给的乘积至多
$$
           \prod_{p<\ell}
             \left(1+R_p^2\sum_{j\ge1}
                              (p y_p^2/z_p^2)^j\right)\le e^{2H}.   \tag{2448}
$$
用 $\varphi(p^j)\le p^j$。$p\le100$ 的局部因子至多 $1+512^2/(\sqrt3-1)<2^{20}$。$p>100$ 的比 $4 y_p^2 p^{-1+2\sigma}<1/2$，故其对数和至多
$$
    2048\left(\sum_{p\le q^{1/3}}p^{-1+2\sigma}
                          +v^2\sum_{p<q}p^{-1+2\sigma}\right)<H
$$
由 §3.3。还可用 $v^{-2b}\le e^{U b+17 H}$。因此
$$
    \mathbf E_{\rm hist} Z_\ell^2
       \le F_1^2\, x^2\ell^{-2}\exp(U b+40 H) .
$$
确实当前因子至多 $(32\ell^{-1+\sigma})^2\le(96x/\ell)^2$，所有固定常数均已包含。在前段 $Ub\le x/8$，后段 $Ub\le x-2048H$，故
$$
  \sum_\ell\frac{I_\ell^2}{\kappa_\ell}\mathbf E Z_\ell^2
   \le 8 F_1^2 x^2\big(e^{-5x/24+40H}+e^{-(2048-128-40)H}\big)
     \le F_1^2 e^{-100H}.                                          \tag{2449}
$$
用了 $\sum_{n>t}n^{-2}\le2/t$。实际前面各轮恶化的预算系数由 (373) 和 (377) 至多为 1，所以只需再付 $F_1e^{-50H}$。没有用自己构造的历史替代原历史。

### 4.4 汇总

在每个 $q>e^X$，前两批、(2446) 的两支和 (2449) 的开方共不超过
$$
               5 q^{-1} e^{-95000 H/U} < 1/(q x^{12}).
$$
按所有整数求和小于 $X^{-10}$，加 §3.1 的小 top 上界即得 §1 定理。每个 $q$ 单独用 (373) 的总上界，只为估计各自的确定性误差上限，最终对这些上限求和。没有在原预算中重复抵扣。

## 5. 有限检查与 (12) 的接口

### 5.1 独立按坐标核实

~~~sh
python3 -I -B -S code/historyline.py | cmp - code/receipts/historyline.txt
~~~

对 10 个素数，赋 $\ell^s,\ell^w,y_\ell$ 独立有理值，取 8 个截断，核 (2442) 后两因子的三角展开共 960 次。核 (2441) 所需 $U$ 幂次比较、两段乘积和 (2449) 的数值余量。$U\ge e^{10^6}$ 仅用来使 $\log a$ 足够大及控制其余显式幂次，没有数值枚举到该范围。

取 $7\le p\le1400$ 的真惰性素数，$5\le q\le23,\ r\le60$，parity 10，$3^D=-1\bmod p$ 的行。整表同时平移到齐次坐标，在各低位素数幂上枚举第一条线和第二条线的交集。139 个有序对全部吻合 (2437) 的每个局部概率，80 个 $M_A$ 严格大于 $[r_p,r_t]$。7 个 top 各取 4 组 $y$，核 (2439) 逐对和与方向平方和相等。对固定当前素数，比较两对线在所有已知层上的交，直接与 (2438) 的 Haar 版比较共 5021 次。保留带重数的因子总数作为 $b$，取 $v=1/5$，以 18 组有理数和检查 (2447) 的 gcd 变换，其中 11 组有非空过去。全程使用有理数。这些小例不是对 (2436) 无穷条件的检验。

### 5.2 原剩余条件的再放宽（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [OVERLAP §5](OVERLAP.md) 第一项，两张表分开。对 Z 表取 $X=\exp(\exp(10^6))$，在 $D>\exp(X^4)$ 允许把 (2414) 改为 (2436)。A 表仍用原起点及 (2414)。**充分条件**为对每个 $c,n$ 仍能选择该节要求的份额，使新两张表及未付部分的原 (336) 同时通过。Z 表可以只取 parity 下有资格的零型。这个条件未证。

由 (373) 的首次达到构造可以使用 §§1–4，以实际取出的子集套 (2436)，每一项非负保证单调。新增两张表范数合计不超过 $2(4\exp(2^{30}))^{-4}$，同 (337) 的余量相比仍足够。其余证明照 OVERLAP §5，仍得原 (12) 的 $B_V<1/25$，从而 (N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。GRH 只在 (336) 的已有付款使用，即 [REPORT §4.1](REPORT.md) 的两族 $(Cd,C,C),(m,u,w),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w),(\ell d,\ell,1),(u,u,1)$ 及交换两根指数，另用第一族 $(1,1,1)$，参数范围同该节。未对真实重数的普遍上界增加任何零点假设。
