# 共同方向、两轴不同的因子和低位的平方部分

## 1. 一个乘积的全部约数都要绕过同一区间（P-GRH-120 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [ZEROCELLS §§1–3](ZEROCELLS.md) 的原 D-CRIT (12)、原 schedule C、同一全体新旧历史、任一固定 parity、目标每颗一次固定。只对 (961) 的可解零型，$X=2^j,\ j\ge2^{262},\ L=\lfloor\log_2 j\rfloor$。$p$ 惰性，$X<p\le 2X$，$D>300001,\ Q=q^{v_q(D)},\ r=D/Q$。令 $\lambda=\log_X$，$c=\lambda C,\ f=\lambda Q,\ k=D/(\operatorname{ord}_p9,\operatorname{ord}_p25)$。

允许在 (998) 加上 §2 中的标记，价格不变，只支付同一张表一次。前置支付的 GRH 参数完全同 ZEROCELLS。本篇额外使用 [SUBFIELD (255)](SUBFIELD.md) 首行的两族 $(Qduv^2,u',u'),\ u'\mid du$ 及 §4 的 $(Qdn,u',u'),\ u'\mid d$。这里 $d\mid r$，$uv^2\mid r/d$，$n\mid r/d$。结论是对每颗终未付者，**有同一个见证** $d$，既满足 (1003)–(1009)，又满足以下各项。

令 $z=\lambda d$，取
$$
       k_0=(k,r),\quad B=k_0/(k_0,d),\qquad
       V=\prod_{\ell\mid r/(dB)} \ell^{\lfloor v_\ell(r/(dB))/2\rfloor},
         \qquad T=B V.                                                        \tag{1010}
$$
$V$ 在此不表示对数。$B\mid r/d$。则有
$$
    \boxed{\quad t\mid T\quad\Longrightarrow\quad
      \lambda t\notin [\,a_*,b_*\,],\qquad
      a_*=.252670-z-f,\quad b_*=.247330-z .\quad}                              \tag{1011}
$$
其中 $t$ 遍历正约数。若 $a_*>b_*$ 约束为空。取 $t=1$ 含有 (1004) 的空区。$V$ 可以与 $B$ 有公因子，$B$ 只扣除一次。特别地，$v^2\mid r/d$ 都蕴涵 $v\mid T$，逐素数看 $b+\lfloor(h-b)/2\rfloor\ge\lfloor h/2\rfloor$ 即可。

### 1.1 二次或更高的 top 幂

若 $z\le .247330$，则 $z+f<.252670$。在此支有：
$$
 \boxed{\begin{split}
  v_q(D)\ge2,\quad f\ge .010680 \quad\Longrightarrow\quad
 &\lambda T<a_*,\qquad k_0<X^{.252670-f},\\
 &\lambda\operatorname{rad}(r/d)>.244659+z+f+\lambda B.
 \end{split}}                                                                 \tag{1012}
$$
$k_0$ 可直接换成 $k$，若已使用 [TOPLINES §1](TOPLINES.md) 的两轴版本（保留其另计的原额度），因为 $q\mid k$ 者已满足 $k<2^{1889}$，而 $f<.251033$。取 $v_q(D)\ge2$ 足以应用 (1012)，也可换成 $P^+(T)\le X^{f-.005340}$ 且 $f>.005340$，空乘积的最大素因子取 1。

证明是逐个乘入 $T$ 的素因子。由 $a_*>0,\ b_*-a_*=f-.005340\ge f/2$，每次至多增加 $f/2$（一般替换条件下为 $f-.005340$），不能跨越禁区，故 $\lambda T<a_*$。$k_0\le dB$ 给第二项。再用
$$
       \operatorname{rad}(r/d)\ge r/(dB V^2),\qquad
           \lambda r\ge 1-1/j-c-f,
$$
得第三项，因 $c\le .25+2^{-200}/(L+1)^2$。

### 1.2 一次 top 且 $f$ 较大

仍取 $z\le .247330$。若 $f\ge .129005$，则或者也有 (1012) 的全部右侧，或者
$$
 \boxed{\begin{gathered}
       v_q(D)=1,\qquad .247330<z+f<.252670,\qquad
       T=T_0 T_1,\quad \lambda T_0<a_*<.005340,\quad T_1>1,\\
       \ell\mid T_1,\ \ell\ {\rm prime}\quad\Longrightarrow\quad
              q X^{-.005340}<X^{.247330-z}<\ell<q .
       \end{gathered}}                                                        \tag{1013}
$$
确实 $b_*-a_*\ge a_*$，因为 $2f\ge .258010$。每颗素因子或小于 $X^{a_*}$ 或大于 $X^{b_*}$。前者的乘积 $T_0$ 仍小于 $X^{a_*}$。后一类若有，则由 (1012) 的证明及 $f\ge.129005$，必为一次 top，且 $b_*<f$。这些论证都保留严格端点。没有假设 $z>.247330$ 的另一支为空。

## 2. 多一个平方因子为何可以一起计算

在 (998) 保留已有的所有标记，并在每颗每个 $d\mid r$ 上检查 (1011)。若有违反的 $t\mid T$，取最小的一个。令 $u=(t,B)$，$v=t/u$，则 $v\mid V$，所以 $duv^2\mid r$。对有违反的颗标记 $\lfloor\log_2 t\rfloor$，没有违反的用空标记。

每个 $\ell^\beta\Vert u$ 都强制了模 $\ell^{\beta+v_\ell(d)}$ 的轴方向。因为 $u\mid B$，故 $\beta+v_\ell(d)\le v_\ell(k)$。若两底数在阶 $D$ 的群中指数为 $a,b$，则 $(a,b,D)=1$，且 $k$ 的 $\ell$ 部分恰为 $(a,D)$、$(b,D)$ 中较大的 $\ell$ 部分。故上述模数下必是其中一个坐标为零的直线。因此在已知 $\theta(d)$ 时，给定 $u$，$\theta(du)$ 最多有 $2^{\omega(u)}$ 种可能。即便 $u,d$ 不互素，仍只需在 $\ell$ 部分向上指定一次，不能把模 $u$ 与模 $d$ 当作独立坐标。

若某终表见证有违反者，(998) 对应整组 $N$ 人都有违反者，取值记为 $t'=u'v'$（本段的撇号表示组员取值），都在 $[Y,2Y),\ Y=2^{\lfloor\log_2 t\rfloor}$。对每种 $t',u',v'$ 和可能的本原线，使用 (255) 同 (1008)，模数 $Qdu'(v')^2$、循环根分母 $du'$。按 (253)，GRH 只要求这模数下两族、两个根分母相等且都除 $du'$。若模数大于 $X$，人数为零。其余次数为 $\varphi(Qdu'(v')^2)du'\le X^2$。每种人数至多
$$
             \frac{2jX}{Qd^2(t')^2}+14\sqrt X .                                 \tag{1014}
$$
这里多出的一个 $v'$ 只来自模数，未声称其方向已知。不同的可能数至多
$$
  \sum_{Y\le t'<2Y}\ \sum_{u'\mid t'}2^{\omega(u')}
   \le \sum_{t'\le\min(2Y,X)} \tau_3(t')\le 2Y j^2 .
$$
第一步只需 $2^{\omega(u')}\le\tau(u')$，后一步为有序乘积的调和和。于是
$$
               dN\le 4j^3X/(QdY)+28j^2Yd\sqrt X .
$$
同 (1006) 取至少占一半的项，有
$$
 \lambda t<3c-.5-\alpha+H\mu+3\xi-z-f
      \qquad\text{或}\qquad
 \lambda t>1-3c+\alpha-H\mu-3\xi-z .
$$
$\alpha,H,\mu,\xi$ 同 ZEROCELLS §3。代其端点与 (1011) 被违反矛盾。证明只需对一个违反者分档，因此结论是该颗的全部约数，而新增标记只有 $j+2$ 种。

## 3. 每个小素数可指定不止两条方向

还可以每窗、每 $(q,Q,d,\theta(d))$、每个奇素数 $l<q$ 指定至多 256 个本原整数对。可以参考初始表的实际方向，但必须在删除前固定，依赖 $d$ 时也要全组共用。要求包含两个坐标轴。令 $K$ 为以下整数，对应 (758) 的低位版本，
$$
  K=\prod_{l\mid r} l^{\max_{(i,w)\ \text{已指定}}
                       v_l(D/\operatorname{ord}_p(9^i 25^w))}.
$$
因 $K\mid r$ 且 $k_0\mid K$，用 $K$ 替代 (1010)–(1013) 中 $k_0$ 后，(1011)、(1012) 的右侧、(1013) 均可用。这里不要求 TOPLINES (759) 对可随 $d$ 改变的方向付款。确实，$l^{v_l(d)+v_l(u)}$ 下至多有 256 种直线，因为 $v_l(u)>0$ 时，模该幂的原始方向必须含一对指定的本原向量（第二坐标取负）。将上段的 $2^{\omega(u')}$ 换成 $256^{\omega(u')}\le\tau_{256}(u')$，三因子换为 257 因子，$j^2$ 换成 $j^{256}$。仍有 $(300\log_2 j+100)/j<\xi/2$，故端点不变。给 (998) 只做一次标记，$K$ 取含两轴的版本；因 (1010) 的 $T$ 随 $k_0$ 整除增大也按整除增大，低位两轴的 (1011) 自动保持。

## 4. 只知道模数，没有指定更高位方向时

### 4.1 对任意给定分配的限制

对每个 $(q,Q,d,\theta(d))$ 还可在删前给定任意非负实数 $P_n$，$1\le n\le X$，总和 $\le1$。它们可以使用初始表的实际统计。设 $\omega(n)=-\lambda P_n$，此处不表示不同素因子数；对 $P_n=0$ 取正无穷。增加本节标记后，原来同一个 $d$ 对所有 $n\mid r/d$ 都须满足
$$
 \boxed{\begin{array}{rl}
       f+\lambda n-\omega(n)&<.252670,\\
       z+\omega(n)\le .247330\quad\Longrightarrow\quad
       z+f+\lambda n-\omega(n)&<.252670 .
       \end{array}}                                                            \tag{1015}
$$
即使 $z>.247330$，第一条也适用。

若某式不满足，取最小的违反者 $n$，标记违反哪一式（第一式优先）及 $\lfloor\log_2 n\rfloor,\ \lfloor-\log_2P_n\rfloor$，否则用空标记。只要违反就有 $\omega(n)<1$，标记有限。记 $Y,Z$ 为分别由这两个下取整给出的二次幂。组内各颗均有相同标记，可能的 $n'$ 至多 $2Z$ 个，且 $Y\le n'<2Y$。第一式直接由 $Qdn'\mid M$、$N\le2ZX/(QdY)$ 和 (1006) 得矛盾。第二式用共同的 $\theta(d)$ 在模 $Qdn'$ 分裂，仍只取分母 $d$ 的一条循环子群，不预设更高位的方向。按 (255)，每个 $n'$ 至多给 $2j X/(Qd^2Y)+14\sqrt X$ 颗。乘 $2Z$，同 (1008)，有
$$
 z+f+\lambda n-\omega(n)<3c-.5-\alpha+H\mu+3\xi
 \quad\text{或}\quad
 z+\omega(n)>1-3c+\alpha-H\mu-3\xi ,
$$
均与违反条件矛盾。ZEROCELLS §3 加本篇 §§2–4 的所有标记相乘不超过
$2(j+1)^2(j+2)(1+2(j+1)^2)<j^{20}$。所以无需对每种 $n$ 或每种约数另外计价。可以在每格对不同分配先取凸组合，不能对任意多种分配反复按初始表重开一次 (997) 的预算。

### 4.2 其余低位要有多大一部分来自新素因子

同一格内指定一个素数集 $\mathcal S$，含全部 $d$ 的素因子及 $\ell\le 2^A$ 的素数，还可加至多 $\lfloor j/2^{20}\rfloor$ 颗任意素数，$A=L-13-\lceil\log_2(L+1)\rceil\ge240$。令 $n$ 为 $r/d$ 中支撑在 $\mathcal S$ 上的完整部分。取 (1015) 的 $P$ 为所有 $t\le X^{.751053}/(dQ)$ 且素因子全在 $\mathcal S$ 的正整数上的等概率分配。$C\ge\ell>X^{.248947}$，所以这些数包含 $n$。若无这类数且所求格为空，分配取零即可。于是
$$
 \boxed{\quad \lambda\!\left(\frac r{dn}\right)>
 \begin{cases}
         .494194,& z\le .244195,\\
         .494194-z,&\text{总是}.
 \end{cases}\quad}                                                             \tag{1016}
$$
特别地，可把每组最常出现的一批其余素因子也先加到 $\mathcal S$ 里；(1016) 的结论要求它们以外的乘积仍然很大。

证明：所选支撑的个数不超过
$$
       \big(X^{.751053}/(dQ)\big)^{1/A}
                           \prod_{s\in\mathcal S}(1-s^{-1/A})^{-1}.
$$
这是将每个 $t$ 的 1 放大到 $(X^{.751053}/(dQt))^{1/A}$ 后按素因子展开。小素数至多 $2^A$ 个，每项至多 $2A$，因 $(1-1/(2A))^A\ge1/2$。其余各至多 2，$d$ 提供至多 $zj/A$ 个。故
$$
       \omega(n)\le\frac{.751053-f}A+2^{A-L}\log_2(2A)+2^{-20}
            \le\frac{.751053}{240}+
                  \frac{10}{8192\cdot263}+2^{-20}<.003135 .
$$
中间用 $\log_2(2L)/(L+1)$ 在 $L\ge262$ 递减。代 (1015) 及 $\lambda r\ge1-1/j-c-f$ 得 (1016)。本节只在实际有小 $z$ 见证时给更强的一行；并没有迫使每颗存在小 $z$ 见证。

## 5. 重放

~~~sh
python3 -I -B -S code/directiongap.py | cmp - code/receipts/directiongap.txt
~~~

有理数核端点，另在千分网格分开检查 (1012) 的 29403 点和 (1013) 的 7626 点（其中 605 点允许紧邻 top）。对 $r<4500$ 的奇数遍历 $d\mid r,\ B\mid r/d$，91757 次 $t=uv$ 检查中有 1165 次 $u,v$ 不互素，7664 次 $d,u$ 不互素。对 $p\le10^5,\ 1<r\le3000$ 的 4051 颗真实惰性标签，以两轴及另四个本原对选 $K$，取 $d\le25,\ du\le90$，核 21642 个提升、25860 个 $Qduv^2$ 模数及分裂条件，含 889 次 $d,u$ 不互素。小表只核结构和分裂条件，不把这些素数视为大窗未付者。
