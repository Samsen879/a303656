# 桥段按 top、素数大小和共同指标截断

## 1. 两种可单独使用的上界（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。沿 [BARE (1608)–(1609)](BARE.md) 与 [AXISCOUPON (1874)–(1878)](AXISCOUPON.md)。取 $2^{41}<p\le2^{256}$ 的全部惰性素数为 $\mathcal B$。写
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,
 \quad D=[h,g],\quad C=M/D,\quad q=P^+(D),\quad q^a\Vert D,\quad r=D/q^a .
$$
$C$ 是共同指标，schedule 仍取原 C。写 $k=D/(h,g)$，在 $16k^2\le D$ 取 $\Gamma=1$，否则取
$\min(D/\max(h,g),\lceil(41^3k^2/D)^{1/3}\rceil/16)$。
对 $S\subseteq\mathcal B$，$\mathfrak G(S)$ 取 (1609) 第一和的两端都在 $S$ 的部分，$\mathfrak G_{\rm ax}(S)$ 和 $\mathfrak L(S)$ 同理。包括全部对角和同 top 跨窗有序项。在本篇估计的各组 $q>31$，$\kappa_q=1$。

**整轮截断。** 对整数 $160\le b\le180$，置 $d_b=.095\cdot 2^{320-2b}$，$b=160$ 时还可用 $.093$。有
$$
 \begin{aligned}
 \sqrt{\mathfrak G_{\rm ax}(q>2^b)}
    &\le\sqrt{\mathfrak G(q>2^b)} < d_b ,\\
 \sqrt{\mathfrak G_{\rm ax}}
    &\le\sqrt{\mathfrak G_{\rm ax}(q\le2^b)+d_b^2}.
 \end{aligned}                                                     \tag{3700}
$$
第二行直接按 $q$ 分和。因此对 [REPORT §3.1.2 (3682)](REPORT.md) 与存档 (3507) 共用的左端，可把桥段换成该行右式，保留无穷段原状。这个比较适用于任何右端。取 $b=165,170,180$，$d_b$ 依次小于 $.000093,\ 9.1\cdot10^{-8},\ 8.65\cdot10^{-14}$。只要求低 top 一侧给平方费用。

**分层截断。** 允许从同一轮只取一部分。取一次整数 $0\le s\le19$，令 $B=180-s,\ \epsilon_s=2^{2s-42}$，且
$$
 (m_0,\ldots,m_{19})=(174,174,173,172,171,171,170,169,168,167,
                        165,164,163,162,160,159,158,157,156,154).
$$
下列并集记为 $E_s$，后两行限 $32\le b<B,\ 2^b<q\le2^{b+1}$，用整数 $b$ 和 $i=\lceil\lg\Gamma\rceil\ge0$，$\lg=\log_2$。
$$
 \begin{array}{ll}
 \text{整轮} & q>2^B,\\
 \text{单轴} & 2^{m_s}<q\le2^B,\qquad q\nmid(h,g),\\
 P_s & p\le 2^{L_b},\qquad
 L_b=\min\{2b-102+4s,\ \lfloor(8b-184+8s)/5\rfloor\},\\
 H_s & b\ge120-4s+4i,\qquad C p^{1/4}\le 2^{b-62+2s-2i}.
 \end{array}
 \qquad \sqrt{\mathfrak G(E_s)}<\epsilon_s .                        \tag{3701}
$$
例如 $s=0,\ b=150$ 时整段 $p\le2^{198}$ 都可取。其上 $\Gamma=1,\ C\le 2^{24}$ 也全部可取。选 $s=16$ 时 $\epsilon_s=1/1024$，$b=40$ 已可取到 $p\le2^{42}$，$b=100,\ \Gamma=1$ 可取桥段全程 $C\le2^6$。这里的额度不在不同 $s$ 间相加。在 $q>2^{m_s}$，余下的全部是两轴都含 $q$ 且 $\Gamma=1$ 的标签，这部分可用 §5.3 的 (3719) 直接换入算术左端。

记 $S=\mathcal B\setminus E_s,\ S'=S\cap\{q>2^{32}\}$。有两种用法。
$$
 \begin{aligned}
 \sqrt{\mathfrak G_{\rm ax}} &\le
 \sqrt{\mathfrak G_{\rm ax}(S)+2\epsilon_s\sqrt{\mathfrak L(S')}+\epsilon_s^2},\\
 \text{原 (12) 中此段未付向量的范数}
   &\le \sqrt{\mathfrak G_{\rm ax}(S)}+\epsilon_s .
 \end{aligned}                                                       \tag{3702}
$$
第一行可字面替换 (3682) 左端的桥段。同 top 的混合项仅涉及 $S'$，按 (1878) 逐项放大，用其平方和表示及 Cauchy，得一侧至多 $\sqrt{\mathfrak L(S')\mathfrak G(E_s)}$。第二行直接在 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的证明中用。固定 parity、每颗一次给定的目标、新旧全体同一份实际历史。对实际未付集合在 $S$ 和 $E_s$ 上分别按 (1875) 控制，使用并集比例的次可加性和实际向量的三角不等式。已付集合、首次越线整轮和检验函数全不动。没有对 (1875) 的逐项最小值核假定正半定。

这些界不使用 (3682) 的具体右端或取整余量。特别可把 $\epsilon_0$ 明列在第二行中，完整保留另计的 $650\cdot10^{-15}$。若仅为核算与 (3177) 的相容性，
$$
 2^{-42}+6\cdot2^{-44}+2^{-55}+2^{-79}+2^{-48}+2^{-54}+2^{-60}
 <572.072\cdot10^{-15}<650\cdot10^{-15}.
$$
上述比较不涉及其它付款是否已证。桥段剩余集合及无穷段的总费用仍待控制。

## 2. 对 $q^{-2a}$ 直接加权

证明只新增两族 $(m,u,v)=(Cr,C,C)$ 的 GRH 调用，$C,r$ 为正奇数。不用 (1144)。以下从 [P-GRH-03，SPLIT (4)–(8)](SPLIT.md) 得到所需的权，保留其理想系数、次数、判别式和零点包含的证明。

### 2.1 一个 Mellin 权

暂取 [SPLIT §1](SPLIT.md) 中任意奇数 $m$ 和 $u,v\mid m$，$d=uv\varphi(m),\ c=3^{1-1/u}5^{1-1/v}$，$K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $K_i=K(i)$。令 $\mathcal P$ 取 $p>5$ 惰性素数中满足 $m\mid M,\ u\mid M/h,\ v\mid M/g$ 者，暂不限制上端。给定 $Y\ge2$，取
$$
 \begin{gathered}
 f(t)=\min(t,t^{-2}),\qquad
 w_Y(t)=\frac{f(t)-Y^{-1}f(Yt)}{1-Y^{-3}},\\
 W_Y(z)=\int_0^\infty w_Y(t)t^{z-1}dt
   =\frac{3(1-Y^{-1-z})}{(1+z)(2-z)(1-Y^{-3})}\qquad(-1<\Re z<2).
 \end{gathered}                                                     \tag{3703}
$$
$w_Y$ 非负，在 $t\le1/Y$ 为零，在 $t\ge1$ 等于 $t^{-2}$。对上述两个域的 Dedekind zeta 使用开头 GRH，有
$$
 \sum_{p\in\mathcal P} w_Y(p/Y)\log p
 \le \frac{3(Y+1)}{4d}+
       \frac{\sqrt Y}{1-Y^{-3/2}}\log(4dc).                          \tag{3704}
$$

**反演及换序。** 将 SPLIT §3.2 的反演线取为 $\Re z=3/2$。对 $3/((1+z)(2-z))$，反演时按自变量是否小于 1 向左或向右闭合，两个极点给 $t$ 和 $t^{-2}$。取整数 $n\ge4$，横边虚部取 $\pm n$，远侧竖边实部取 $-n$ 或 $n$。横边分母模至少 $n^2$，远侧竖边分母模至少 $(n-2)^2$，指数因子在所选方向有界。$t=1$ 时两法同值。作差即得 (3703) 的反演。因此常数项给 $w_Y(1/Y)=0$，乘 $(z-\rho)^{-1}$ 的积分给 $Y^\rho W_Y(\rho)$，其中 $\Re\rho<3/2$。后者和 SPLIT §3.2 一样由 $\int_1^\infty t^{\rho-z-1}dt$ 换序得到。

在这两个域上用所述 GRH，临界零点 $\rho=1/2+i\gamma$。在线上 $|W_Y(3/2+ix)|\le12/(1+x^2)$。对 $T=|\gamma|\ge4$ 的配对倒数和，写 $v=1+ix$，它为 $2v/(v^2+T^2)$。在 $|x|\le T/2$ 用 $4(1+|x|)/T^2$，在 $|x|\ge2T$ 用 $4/|x|$，之间分别用 $(1+(x\pm T)^2)^{-1/2}$。故可用 SPLIT §§3.1–3.2 同一零点计数和可积上界。Euler 级数在本线绝对收敛。若 $K=\mathbb Q$，SPLIT §3.3 的 Gamma 级数仍以 $8+2\log(2+2|z|)$ 控制，按 $j\le2|z|$ 用 $2/(j+1)$，其余用 $|z|/j^2$。所以 (7) 的推导适用，包含实域特例。由 $W_Y(1),W_Y(0)\le3/2$，主项与该处的 $J$ 合计至多 $3(Y+1)/(4d)$。

**零点项。** 仍对 $K,K_i$ 调用以上 GRH。按 SPLIT §2.3 的包含关系相减，零点项的绝对值至多 $\sqrt Y/(2d)$ 乘 $K_i$ 全部临界零点上 $|W_Y|$ 的和。现在
$$
 |W_Y(1/2+i\gamma)|\le
 \frac{1}{1-Y^{-3/2}}\frac{3}{9/4+\gamma^2}.
$$
后一因子恰是 (8) 在 $\beta=3/2$ 的核。取 $s_0=2$，由 $\pi>3$ 与 $\log 6>3/2$，(8) 右边至多 $\log(4dc)$。最后用 (5) 的非负系数，得到 (3704)。

### 2.2 固定共同指标和 top 以外的阶

设 $32\le b$，固定正整数 $a$，写
$$
 z=ab,\quad X=2^z,\quad V=2^L,\quad w=L-z-1,\quad R=2^w,
 \qquad 1\le w,\quad L\le256 .
$$
只取 $p\in\mathcal B,\ p\le V,\ q>2^b,\ v_q(D)=a$。$C,r$ 固定则 $p=2Crq^a+1$，所以 $Cr<R$。若 $w\le0$ 这组为空。令
$$
 Y=2CrX,\quad d=C^2\varphi(Cr),\quad
 \alpha_z=\frac{.751}{.693(z+1)},\quad \beta_{L,z}=\frac{1.001(6+3w)}L .
$$
对任一这样的子集，
$$
 \boxed{\quad
 \sum_{p:\ C,r,a\ {\rm fixed}} q^{-2a}
 \le X^{-2}\left(\alpha_z\frac{Y}{d}+\beta_{L,z}\sqrt Y\right).
 \quad}                                                            \tag{3705}
$$
确实 $Cr\mid M,\ C\mid M/h,\ C\mid M/g$，故 (3704) 只用两族 $(Cr,C,C)$。每个 $p>Y\ge2^{33}$，有 $(X/q^a)^2\le(1+1/Y)^2 w_Y(p/Y)$。除以 $\log Y$，主项系数用 $.75(1+1/Y)^3<.751$，误差用 $(1+1/Y)^2/(1-Y^{-3/2})<1.001$。由 $c\le15,\ d\le(Cr)^3$，
$$
 \frac{\log(4dc)}{\log Y}\le
 \frac{6+3\lg(Cr)}{1+z+\lg(Cr)}\le\frac{6+3w}L .
$$
没有假设 $C$ 或 $r$ 与另一个互素。以下凡用 (3705) 都使用这里明确的两族。

## 3. 有限核的两种行上界

本节不使用 GRH。以下没有标素数的求和变量 $r,r',d,n,C$ 等均限正奇数。写 $J(r)=r/\varphi(r),\ \sigma(r)=\sum_{d\mid r}1/d$，$\tau_\nu$ 是有序 $\nu$ 因子计数，$\tau=\tau_2$。按 (1608)，$I$ 的素数因子在 $\ell\le31$ 为 $4/3$，其余为 2，同一素数只取一次。置
$$
 \mathcal K(r,r')=\frac{I([r,r'])}{[r,r']}
 =\frac{I(r)I(r')}{rr'}\sum_{d\mid(r,r')}j_*(d),\qquad
 \sum_{d\mid n}j_*(d)=n/I(n).
$$
按 (1878)，$j_*(d)\ge0,\ j_*(d)I(d)\le d$。故在 $q>31$，$\sqrt{\mathfrak G}$ 为各 $q$ 的直和中向量的范数，对应的 $r$ 坐标系数为 $\sum_{p:\,q,r}\Gamma_p/q^a$，Gram 矩阵为 $\mathcal K$。允许在分配时把重叠部分多计，只对真正不交的 $q$ 直接相加平方。

令 $R=2^w,\ H=1+.347w,\ Z=1.33,\ Z_J=(5/4)^2$。有
$$
 \begin{aligned}
 r\sum_{r'\le R}\mathcal K(r,r')/r' &\le Z I(r)\sigma(r),\\
 \sum_{r'\le R}\mathcal K(r,r') &\le H^2 I(r)\tau(r)/r .
 \end{aligned}                                                       \tag{3706}
$$
对称非负矩阵 $\mathcal K$ 的二次式可分别用这两种行上界乘系数平方后求和。逐对使用 $2x_rx_{r'}\le x_r^2 u_{r'}/u_r+x_{r'}^2u_r/u_{r'}$，两次取 $u_r=1/r,1$。

证明第一行时用 $\sum I(n)/n^2\le Z$。其 Euler 乘积的 $\ell\le255$ 部分乘 $256/255$ 后小于 $1.327762$，逐素数因子为 $1+I(\ell)/(\ell^2-1)$。余下乘积的对数至多 $\sum_{n\ge257}2/(n^2-1)=1/256$，用 $e^t\le1/(1-t)$。第二行用 $\sum_{n\le R}I(n)/n\le H^2$，由 $I\le\tau$ 和奇数调和和 $\le1+\tfrac12\log R$。现在各令 $r'=dn$，用 $I(dn)\le I(d)I(n)$，两行剩下的约数和分别至多 $\sigma(r),\tau(r)$。

下文还需下列初等估计。
$$
 \begin{gathered}
 I\sigma J\le\tau_3,\qquad I\tau\le\tau_4,\qquad
 \sum_n J(n)/n^2\le Z_J,\qquad \sum_n\tau_3(n)/n^2\le (5/4)^3,\\
 S_\nu(w)=\sum_{i=0}^{\nu}\binom{\nu}{i}(.347w)^i/i!,
 \qquad S_1(w)=H,\quad S_0(w)=1,\\
 \sum_{n\le R}\frac{\tau_\nu(n)}n\le S_\nu(w),\qquad
 \sum_{n\le R}\tau_\nu(n)\le R S_{\nu-1}(w),\qquad
 \sum_{n\le R}\frac{\tau_\nu(n)}{\sqrt n}\le\sqrt R\,S_{\nu-1}(w)
 \qquad(\nu\ge1).
 \end{gathered}                                                     \tag{3707}
$$
前两式逐素数幂用 $I(\ell)(\ell/(\ell-1))^2\le3$ 和 $(e+1)^2\le\binom{e+3}3$。$J\le\tau$，而 $\sum n^{-2}\le5/4$ 由 1 以外的奇数各用宽 2 区间的凸函数积分均值。对 $S_\nu$，奇数上给 $\log n$ 放质量 $1/n$，$[0,t]$ 内的质量至多 $1+t/2$。对和 $\le\log R$ 的 $\nu$ 个变量，逐个换成原点单位质量加 $dt/2$ 只增不减，展开后各单纯形体积给所写上界。末两式保留最后一个因子，用 $\sum_{n\le x}1\le x,\ \sum_{n\le x}n^{-1/2}\le\sqrt x$，后式由首项加步长 2 的积分得出。

再由 $J(n)=\sum_{d\mid n}\mu^2(d)/\varphi(d)$ 得
$$
 \sum_{n\le R} J(n)/n\le Z_J H,\qquad
 \sum_{n\le R}\frac{I(n)\tau(n)J(n)}n\le (5/4)^6 S_4(w).             \tag{3708}
$$
第二式按 (3707) 先放到 $\tau_4 J$，用 $\tau_4(dv)\le\tau_4(d)\tau_4(v)$，因为分解 $dv$ 的任一组指数都能由 $d,v$ 的两组指数相加。平方自由 $d$ 上 $\tau_4(d)J(d)\le\tau_6(d)$，逐素因子为 $4\ell/(\ell-1)\le6$。其 $d^{-2}$ 和至多 $(5/4)^6$。最后由 (3707) 的 $\nu=3$ 计数式及 $n^{-2}=2\int_n^\infty x^{-3}dx$，
$$
 \sum_{n>2^m}\frac{\tau_3(n)}{n^2}\le T_m=
 2^{1-m}\left(1+2t+t^2/2+(2+t)/2+1/4\right),\qquad t=.347m .       \tag{3709}
$$
这里对连续的 $x\ge2^m$ 用 $1+2v+v^2/2,\ v=\tfrac12\log x$，仅在积分后把 $\tfrac12\log(2^m)$ 换成 $t$。

## 4. 在 $q>16r$ 区域支付全部指标

取 $42\le L\le256,\ 32\le b,\ b+2\le L,\ 2b\ge L+3$ 的整数，$p\le2^L,\ q>2^b$。因 $D<2^{L-1}$，必有 $a=1,\ q>16r$。本节在 §2.2 取 $z=b,\ X=2^b,\ w=L-b-1,\ V=2^L,\ R=2^w$。在给定的 $(q,r)$ 上记 $N_{qr}$ 为两阶都被 $q$ 整除的颗数，$U_{qr}$ 为只有一阶被 $q$ 整除的颗数。前者有 $k\le r$，故 $16k^2\le D,\ \Gamma=1$。记两组各自的 (1609) 第一和为 $G_N,G_U$。

### 4.1 两阶均含 $q$

每一 $(q,r)$ 按严格递增的奇数 $C$ 排列这些 $p$。有
$$
 N_{qr}^2=\sum_{j=1}^{N_{qr}}(2j-1).
$$
在 $j$ 对应 $C$ 时 $2j-1\le C$。对奇正整数 $qr$ 和 $C\ge1$ 用 [P-GRH-13，PRICE §1.1 (43)](PRICE.md) 的奇数单式筛，还可用 $2j-1\le8J(qr)C/(1+\log C)$。对 $C\ge e^{36}$ 有更小的界
$$
 \begin{gathered}
  j\le F(\log C)\frac{J(qr)C}{1+\log C},\\
  F(t)=\frac{1+t}{(1/2-1/54)t-5/2}
             +\frac{.251(1+t)}{t^2}\qquad(t\ge36).
 \end{gathered}                                                      \tag{3710}
$$
沿用 (43) 的 Selberg 平方权，仅把截断改成 $y=\sqrt C/\log C$。该处对任意截断的有限恒等式和取根基的下界给 $G\ge(\log y+1/2)/(2J(qr))$，这里 $y>1000$。平方权每项的余数小于等于 1，模数只取奇数，故余数总和至多 $(y+1)^2/4$。加上 $2qrC'+1\le y$ 的素数至多 $y/4+1/2$，合计小于 $.251y^2$。主项 $C/(2G)$ 用 $\log t\le t/54+3$（$\log54<4$）即得 (3710)。$F(t)$ 在此区间递减。本步只使用仓库内 (43) 已证明的筛。

令 $B(C,r)$ 为 $2j-1$ 的任一上述上界，可取较小值。用 $J(qr)\le(1+2^{-32})J(r)$ 使其与 $q$ 无关，并始终取 $B(C,r)\le C$。若
$$
 A\ \ge\ R^{-2}\sum_{r\le R} I(r)\sigma(r)
         \sum_{C\le R/r}B(C,r)\sqrt{Cr/R},                            \tag{3711}
$$
则
$$
 G_N\le X^{-2} Z\left(Z_J H^3 \alpha_b V+
                                \beta_{L,b}\sqrt V R^2 A\right).         \tag{3712}
$$
由 (3706) 第一行，$G_N\le Z\sum_{q,r}I(r)\sigma(r)N_{qr}^2/q^2$。展开排名，按 $C,r$ 应用 (3705) 两族 $(Cr,C,C)$。主项取 $Y\le V$，用 $\varphi(Cr)\ge\varphi(C)\varphi(r)$、$\sum C/d\le Z_J/\varphi(r)$ 和 $\sum_{r\le R}I(r)\sigma(r)J(r)/r\le H^3$。误差项用 $Y/V=Cr/R$，恰为 (3711)。对任意上述 $L,b$ 都可取 $A=(5/4)^3$，因为内和至多 $(R/r)^2$。

### 4.2 只含一轴

$U_{qr}\le R/r$，而同一 $r$ 的该组全部 $p$ 都整除 $(9^r-1)(25^r-1)$，因为不含 $q$ 的轴整除 $r$。由 $p>2^{b+1}$ 及 $225<2^8$，
$$
 \sum_{q>2^b}U_{qr}\le\frac{8r}{b+1},\qquad
 G_U\le\frac{8H^5 R^3}{(b+1)X^2}.
                                                                    \tag{3713}
$$
确实 $\Gamma\le D/\max(h,g)\le r$。在 (3706) 第二行用 $U_{qr}^2\le (R/r)U_{qr}$，再用 $\sum_{r\le R}I(r)\tau(r)r\le R^2 H^3$。若 $L=256$，还可用
$$
 G_U\le
 \frac{8H^2 S_4(w)(21/8)^2\,2^{170} R}{(b+1)X^2}.                    \tag{3714}
$$
此时 $\Gamma\le(21/8)D^{1/3}\le(21/8)2^{85}$，由 $k\le D$ 和上取整误差得出。代替前面的 $\Gamma\le r$，剩下的和为 $\sum I(r)\tau(r)/r\le S_4(w)$。这两步只在上述有限段按真阶计数。

### 4.3 整段常数

取 $L=256,\ 160\le b\le180$，故 $75\le w\le95$。在 $r\le2^{14}$ 令 $u=\lceil\lg r\rceil$，$r=1$ 对应 0。记 $B_u$ 为这格的 $\sum I(r)\sigma(r)J(r)/r^2$，各项先在 $2^{-80}$ 网格向上取整。下式可用于 (3711)，其中 $l_u=.693(w-u-6)$。
$$
 \begin{split}
 A={}&(1+2^{-32})(1+2^{-42})^3
 \left[
 \sum_{u=0}^{14} B_u
    \left(2^{-15}+\frac{2F(l_u)}{5\cdot .693(w-u)}\right)\right.\\
 &\hspace{36mm}\left.+
 T_{14}\left(2^{-80}+\frac{8}{5\cdot .693(w-32)}\right)+T_{32}
 \right].
 \end{split}                                                        \tag{3715}
$$
为证此式，固定 $r$，写 $x=R/r$。当 $r\le2^{14}$，对 $C<2^{w-u-6}\le x/64$ 用 $B(C,r)\le C$，故 (3711) 内和在这部分至多 $x^2/2^{15}$。对更大的 $C$ 应用 (3710)，$l_u>36$。所用积分为
$$
 \sum_{3\le C\le x}\frac{C^{3/2}}{1+\log C}
 \le \frac{(x+2)^{5/2}}{5\log(x+2)} .
$$
在每个奇数右边积长度 2，被积函数递增，且 $(2t^{5/2}/(5\log t))'$ 在 $t\ge3$ 不小于该函数。代入 $x^{-1/2}$ 后除 $x^2$ 就得到求和中的第二项和公共乘子。

当 $2^{14}<r\le2^{32}$，同样使用积分，$F$ 换成 (43) 的 4。$C=1$ 的相对贡献为 $x^{-5/2}\le2^{-80}$。前两段都有 $x\ge2^{43}$。这解释了公共的 $(1+2^{-42})^3$。对 $r>2^{32}$ 用内和 $\le x^2$。两段余和按 (3707)、(3709) 控制。至此 (3715) 得证。

用 (3712) 与 (3713)、(3714) 中较小的平方价，分别开根后相加。按 §3 的非负展开，这控制整个高 top 范数。取整计算见 §6。对 $160\le b\le180$ 的 21 行，除以 $2^{320-2b}$ 后上界均小于 $.094590$，$b=160$ 时小于 $.092561$。这证明 (3700)。

## 5. 在同 top 内继续截断

### 5.1 $P_s$ 的上界

对 (3701) 的 $P_s$，按 $b$ 分段。跳过 $L_b<\max(42,b+2)$ 的空段。其余有 $L_b\le249,\ 2b\ge L_b+26$，故可用 §4，$A=(5/4)^3$。在每个 $b$ 上把 $2^b<q\le2^{b+1}$ 上界成 $q>2^b$ 的相应整段，记 (3712) 与 (3713) 的右边各开根后之和为 $P(b,s)$。不同 $b$ 的原始 top 互不相交。由此
$$
 \sqrt{\mathfrak G(P_s)}\le p_s=
         \left(\sum_b P(b,s)^2\right)^{1/2}.                        \tag{3716}
$$
这里及下文的 $p_s$ 是数值界。

### 5.2 $H_s$ 的上界

本节允许 $a>1$ 和 $\Gamma>1$。固定 (3701) 的 $b,i$，写
$$
 \lambda=62-2s+2i,\qquad L=\min(256,4(b-\lambda)),\qquad z=ab .
$$
若 $L<42$ 或 $z>L-2$，没有这样的素数。其余取 §2.2 的 $V,w,X,R$ 和 §3 的 $H$。固定 $a$，先把 $\Gamma$ 换成 1，再在开根后乘回 $2^i$。以单位权计的这部分平方价至多
$$
 \begin{split}
 W(b,i,a;s)=\frac{H^2}{X^2}\left[
  2\alpha_z X(5/4)^8 H S_4(w)
  + \beta_{L,z}\,2^{2b-2\lambda}\left(S_4(w)/3+S_3(w)\right)
 \right].
 \end{split}                                                       \tag{3717}
$$
证明沿 §4.1 的同阶排名，始终用 $2j-1\le C$，此次换用 (3706) 第二行。对每个 $C,r$ 再用 (3705)，即两族 $(Cr,C,C)$，$q^{-2a}$ 已含在左边。因
$$
 \frac{CY}{d}=2X\,\frac{J(Cr)}C \le 2X\,\frac{J(C)J(r)}C,
$$
主项正由 (3708) 给出。对误差项，$p>Y$ 且 $C p^{1/4}\le 2^{b-\lambda}$，所以
$$
 C\le x_r=\left(\frac{2^{b-\lambda}}{(2rX)^{1/4}}\right)^{4/5},\qquad
 \sqrt{2rX}\,x_r^{5/2}=2^{2b-2\lambda}.
$$
对 $3\le C\le x_r$ 的奇数有 $\sum C^{3/2}\le x_r^{5/2}/3$，因为提取 $\sqrt{x_r}$ 后 $\sum C\le (x_r+1)^2/4-1\le x_r^2/3$（若 $x_r<3$ 直接用零）。剩下 $C=1$ 的 $\sqrt{2rX}$ 至多 $2^{2b-2\lambda}\sqrt{r/R}$。分别用 (3707) 的 $1/r$、$1/\sqrt r$ 两式，得到 (3717)。

同一 $b$ 的不同 $i,a$ 允许有共同 top。记
$$
 H(b,s)=\sum_{0\le i\le (b-120+4s)/4} 2^i
                   \sum_{1\le a\le(L-2)/b}\sqrt{W(b,i,a;s)},\qquad
 h_s=\left(\sum_{b=32}^{B-1}H(b,s)^2\right)^{1/2}.
$$
其中 $L$ 在每个 $b,i$ 上取上面的值，$L<42$ 的项为零。按 §3 先取范数三角不等式，再对不同 $b$ 加平方，得 $\sqrt{\mathfrak G(H_s)}\le h_s$。

### 5.3 另付最上几段的全部单轴标签

取 $L=256,b=m_s$，令 $u_s$ 为 (3713)、(3714) 第二矩上界中的较小值开根。记 $D_b=P(b,s)+H(b,s)$，空段分量取零。则
$$
 \mathfrak G(E_s)\le d_B^2+
    \sum_{32\le b<m_s}D_b^2+
    \left(\sqrt{\sum_{m_s\le b<B}D_b^2}+u_s\right)^2
    <\epsilon_s^2.                                                   \tag{3718}
$$
在同一 $b$ 中直接用 §3 对两部分开根相加，重复标签只增大估计。只对 $m_s\le b<B$ 的并集在开根后再加 $u_s$，它包含了这里单轴的全部交叉。$q>2^B$ 的原始部分与前面分离，按 (3700) 加平方。§6 对 20 个 $s$ 核验最后一个严格不等式，完成 (3701)。

另令 $F_s=E_s\cap\{q>2^{m_s}\}$，有更短的算术替换
$$
 \sqrt{\mathfrak G_{\rm ax}}
 \le \sqrt{\mathfrak G_{\rm ax}(\mathcal B\setminus F_s)}+\epsilon_s .
                                                                       \tag{3719}
$$
确实在 $q>2^{m_s}$，因 $m_s\ge154$，余下的两轴都含 $q$，由 §4 首段有 $\Gamma=1$。故 (1876) 在余表上给等号 $\mathfrak G_{\rm ax}=\mathfrak G$。该区原和可以先放到 $\mathfrak G$，再用它的范数三角不等式及 (3701)。在 $q\le2^{m_s}$ 保留原 $\mathfrak G_{\rm ax}$，以二维三角不等式合回即得。此处 $F_s$ 只取了 $E_s$ 的高 top 部分。若取全 $E_s$，应用 (3702)。

## 6. 重放与检查

在本目录运行

~~~sh
TMPDIR="$PWD/.work" python3 -I -B -S code/bridgetop.py | cmp - code/receipts/bridgetop.txt
~~~

[程序](code/bridgetop.py) 用有理数，平方根在 $2^{-192}$ 网格上取上端点，各显示上界再按十进制向上。$B_u$ 的每项按 (3715) 前的格向上。[收据](code/receipts/bridgetop.txt) 给每个 $b$、$s$ 的界。下表另向上保留六位。

|$s$|$B$|$m_s$|$p_s/\epsilon_s$|$h_s/\epsilon_s$|$u_s/\epsilon_s$|(3718) 中间项开根除以 $\epsilon_s$|
|---:|---:|---:|---:|---:|---:|---:|
|0|180|174|.184299|.293213|.674846|.947168|
|8|172|168|.286538|.266480|.363222|.783218|
|12|168|163|.334058|.300590|.304151|.825501|
|16|164|158|.387909|.356352|.252882|.887087|
|19|161|154|.462454|.407899|.286542|.997189|

对数端点 $.693<\log2<.694$ 用 $2\operatorname{arctanh}(1/3)$ 的前八项及几何余项，$\log54<4$ 用 $e^4$ 的前十五项。核对 (3703)–(3705) 里的数值因子、(3706) 的 Euler 乘积尾部、(3710) 的截断和余项。直接展开 $r,r'\le255$ 的 16384 个矩阵元，逐行验证两种 Schur 界。

另用 [fibrekit](../../wave4/tools/fibrekit.py) 的 6155 颗 $p\le2^{17}$ 惰性素数。按真实 $h,g$ 和 $q=P^+(D)$，在 $q>32$ 的 468 个 $(C,r,a)$ 上比较倒数幂价格，另含 $a>1$ 的 28 颗。对 $a=1$，两轴都含 $q$ 的只取 $q>16r$，得 3206 颗，另取 52 颗只含一轴的。检验排名、整除、$\Gamma$ 和 9196 个同轮有序项，含 12 个严格用到 (1875) 折扣的项。再对 $C=1,3,5,7,9$、$r=1,3,5,11$ 和五个 $Y$，直接按两轴整除判据选素数，对照 (3704) 的有限部分，100 组通过。小范围权和的左边以 $.694\lceil\lg p\rceil$ 代替 $\log p$，右边以 $\lfloor\sqrt Y\rfloor$、$.693(2+\lfloor\lg d\rfloor)$ 代替 $\sqrt Y,\log(4dc)$ 并省掉误差乘子 $1/(1-Y^{-3/2})$。这些是缩小范围的代数和数值检查，不检验零点假设，也没有计算桥段的剩余和。
