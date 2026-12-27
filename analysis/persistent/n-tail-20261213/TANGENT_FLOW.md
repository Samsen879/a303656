# 把单位点截断变成真点处的整串切向整除

[P887](CONTACT_LENGTH.md) 从大 gcd 得到单位点的高接触。另一方面，两条曲线都经过真幂点。要从短式的整除推出小因子导数的整除，直接除以别的因子在真点的值并不够，因为短式在真点为零。这里沿曲线的切向导子一次带入全部 Taylor 项。只读复核提出以非 Archimedean Gauss 范数计价和只对原生素数取精度。

## 1. 一条统一的局部不等式（P-NTAIL-897 · PROVED）

令 $A,B\in\mathbb Z^2$，$p$ 为素数，$\nu\ge1$ 为整数且 $A\equiv B\bmod p^\nu$。给非零整式 $C,S,G$，令 $C(A)=0,\ G(A)\ne0$，
$$
   r=\operatorname{ord}_B C\ge1,\quad w=\operatorname{ord}_B S,\quad
   \delta=C_Y\partial_X-C_X\partial_Y,\quad \mathfrak m=\mathfrak m_B .
$$
写 $c$ 为在 $B$ 移心后 $C_r$ 初齐次部分的正内容。取整数 $s>r,\ a\ge1$，假设 $S^aG\in(C,\mathfrak m^s)$ 在有理系数下成立。令
$$
      b_p=\left\lceil
        \frac{\big((s-aw)\nu-(s-r)v_p(c)-v_p(G(A))\big)_+}{a}
                  \right\rceil .
$$
则对每个整数 $j\ge0$，在 $aj<p-1$ 时有
$$
  v_p((\delta^j S)(A))\ \ge\
           (w+j(r-2))\nu+b_p .                                     \tag{TF1}
$$
零值赋值取 $+\infty$。对所有 $j$ 都可将 $b_p$ 换成 $b_p-\lceil j/(p-1)\rceil+v_p(j!)$。亦可对任意形式弧 $Z(t)\in\mathbb Z_p[[t]]^2$ 满足 $Z(0)=A,\ Z(t)-B\in p^\nu\mathbb Z_p[[t]]^2,\ C(Z(t))=0$，得
$$
              S(Z(t))\in p^{w\nu+b_p}\mathbb Z_p[[t]].             \tag{TF2}
$$
不要求 $S$ 光滑或 $C$ 的切向根无重。这里 (TF1) 看的是导子在两变量多项式环中**反复复合**后才代入点。

**证明。** 对整数多项式 $P$，定义
$$
   \mu(P)=\inf_{j\ge0}
    \left(v_p((\delta^j P)(A)/j!)+j\left((2-r)\nu+\frac1{p-1}\right)\right).
$$
导子每次使 $B$ 处消失阶至少增加 $r-2$，因为取一阶偏导至多降低 1，乘入的偏导初阶至少 $r-1$。结合 $v_p(j!)=\sum_{i\ge1}\lfloor j/p^i\rfloor\le j/(p-1)$，每项下界为 $(\operatorname{ord}_B P)\nu$，即使 $r=1$ 也成立。非无限时下确界在离散格 $(p-1)^{-1}\mathbb Z$ 中取得。Leibniz 展开除以 $j!$ 后正是卷积，故 $\mu(PQ)=\mu(P)+\mu(Q)$。下界由逐项得；反向取两边首次实现最小值的下标之和，只有这对能实现下界，绝无抵消。任一边全零时等式仍成立。同时有和的超度量不等式，$\mu(C)=+\infty$，$\mu(G)\le v_p(G(A))$。

按 [P887 (CL6)](CONTACT_LENGTH.md) 的逐层清分母，$c^{s-r} S^aG$ 在整数系数下属于同一理想。具体地，倍式的最低待求层乘 $C_r$ 是已知整数层，因此乘一次 $c$ 后为整（对各素数用本原多项式模素数乘积非零）；依次做 $s-r$ 层。于是
$$
            a\mu(S)\ge s\nu-(s-r)v_p(c)-v_p(G(A)).
$$
还可用 $\mu(S)\ge w\nu$，故 $a(\mu(S)-w\nu)$ 至少为 $b_p$ 中正部的整数 $l$。对任意 $j$，$\lceil l/a-j/(p-1)\rceil\ge b_p-\lceil j/(p-1)\rceil$。若 $aj<p-1$，因 $l$ 为整数，前者正好等于 $b_p$，得到 (TF1)。对 (TF2) 改用 $P(Z(t))$ 各项系数赋值的最小值，乘性同理，常数项仍为 $P(A)$，即得。

## 2. 只从精确周期中提出公共因子（P-NTAIL-898 · PROVED）

采用 [P888 (CD1)](COMMON_DENOMINATOR.md) 的假设及 $P_D,z_D,d,T,M$。此处
$$
 \begin{gathered}
 A=(9^D,25^D),\quad B=(1,1),\quad D'=\ln(25^D-1),\quad
 \gamma=\ln P_D/D',\quad H=1000 KM,\\
 s=\lfloor\gamma D'/(10^6 H)\rfloor,\qquad n=\lfloor\gamma s/8\rfloor .
 \end{gathered}
$$
取 P888 的另一条曲线 $S$，$e=\deg S,\ U=1+h_0(S)$，$r,w$ 和 $\delta$ 沿用 §1。则有同一正整数 $R$，满足
$$
 \boxed{\begin{gathered}
     p\mid R\ \Longrightarrow\ p\mid P_D,\qquad
       \ln R\ \ge\ \frac{\gamma^4(D')^2 U}{4\cdot10^9 H^2},\\
  R\,P_D^{\,w+j(r-2)}\mid(\delta^j S)(A)
               \qquad(0\le j\le s/a),\qquad
       1\le a\le 800H/(\gamma^2 U).
 \end{gathered}}                                                    \tag{TF3}
$$
若指数负，整除指右边除以左边为整数。特别 $j=1$ 时得到 Jacobian 行列式的结论。对 $p^\nu\Vert P_D$ 的每条 (TF2) 中的弧另有 $S(Z(t))\in p^{w\nu+v_p(R)}\mathbb Z_p[[t]]$。结论不声称某个导数非零。

**证明。** 记 $g=\ln\gcd(9^D-1,25^D-1)/D'$。由 P888 有
$$
 K^{-3}\le\gamma\le g<1,\quad r\le85 M,\quad
     K<D^{.000001},\quad H\le D^{.473},\quad D'/H^2>K^{100}.
$$
最后一式用 $D^{.054}>K^{100}$。有 $s\ge\gamma D'/(2\cdot10^6 H)$，$\gamma^2 s\ge10^7 H$，$s\le gD'/(80H)$，故 $s$ 对 [P887](CONTACT_LENGTH.md) 取 $\epsilon=1/8$ 合格，(CL3) 由 P888 的更小 $\epsilon$ 已给。此时取到的因子仍为 $S$，由 (CL5) 首行的唯一性。于是
$$
  V=\{F:\deg F\le n,\ F\in (C,\mathfrak m^s)\}
$$
在有理数上全是 $S$ 的倍式，因为 $n\le \lfloor(3/4)gs\rfloor<d$。令 $N_n=\binom{n+2}2$。因 $n\ge\gamma s/9$，有 $\dim V\ge N_n-rs\ge(\gamma s)^2/200$。用 P887 §§2.1–2.2 对**原坐标**下的正交补饱和格体积上界 $\ln\operatorname{vol}\le s^2H$ 及同一格方盒，得非零整数式 $F\in V$ 满足
$$
               \ln\|F\|_1\le200H/\gamma^2+\ln N_n
                   \le400H/\gamma^2 .
$$

取最高整次幂 $F=S^aG$，$G$ 仍为整式，$a\ge1$。按 [P402](FIXED_LOGS.md) 的 Mahler 量可加性与整数非负性，$a(U-1), h_0(G)$ 均不超过 $400H/\gamma^2$，而 $U>D/d\ge D^{1/3}$。这给 $a$ 上界。若 $G(A)=0$，有不同于 $S$ 的本原有理不可约因子过 $A$。用 [P848 (MB3)](MAHLER_BRANCH.md) 得
$$
  2D\ln9\le (n+e)\big(\ln(n+e)+2(400H/\gamma^2+U)\big).
$$
这里不能直接把 P888 的 $U\le K^8 M$ 和 $\gamma$ 相乘视为常数。用 $e\le n$（$S\mid F$），$U\le1+400H/\gamma^2,\ \ln(2n)\le H$ 及 $n\le\gamma^2D'/(8\cdot10^6H)$，上式右端小于 $D'/100<D$，矛盾。

由一元系数界在两轴各用一次，$\ln\|G\|_1\le h_0(G)+2n\ln2$。因此
$$
     \ln|G(A)|\le 400H/\gamma^2+n(D'+3)\le s\gamma D'/6,
              \qquad s\ln c\le sH\le s\gamma D'/100 .
$$
其中 $400H/\gamma^2\le s\gamma D'/1000$ 用 $\gamma^2s\ge10^7 H,\ \gamma D'\ge1$；$\ln c\le H$ 来自 (CL6)。取 $R=\prod_{p^\nu\Vert P_D} p^{b_p}$，逐个应用 §1。用 $aw\le ae\le n<s/8$ 得
$$
 \begin{aligned}
      a\ln R&\ge (s-aw)\ln P_D-(s-r)\ln c-\ln|G(A)|
            \ge s\gamma D'/2,\\
      \ln R&\ge\gamma^4(D')^2U/(4\cdot10^9H^2).
 \end{aligned}
$$
因 $a\le800H/\gamma^2<s$ 且 $s<D<p-1$（$D\mid(p-1)/2$），所列每个 $j$ 均满足 (TF1) 的无损条件。对不整除 $P_D$ 的素数无须任何假设。若用完整 gcd 的 $g$ 来决定 $n$，却只向 $P_D$ 收取 $G(A)$ 的费用，最后这个估计未必成立。

## 3. 核查和局限

本目录运行

```sh
python3 -I -B -S code/tangent_flow.py
```

以 $D=1,2,3,4,5,6,9,12,15,16,20$ 的真增量，在移心坐标取 $C=x^{r-1}(c(uy-vx)/q+x(x-u))$，$u=9^D-1,\ v=25^D-1,\ q=(u,v),\ c=1$ 或 $q$。令 $S=C+x^s(x-u)$，$G$ 的真值取 $1,q,q^2$。检查 264 个乘积，624 个局部 Gauss 值和相应弧，10608 个导数读数；208 例有额外正整除量。另验 12 组起点放宽后的参数。小例只检验局部引理，包含非本原初式和可约曲线。所有结论对四类、固定目标和所有历史同时成立，未转移零线或切片的概率。

对 $j=1$，粗估 Jacobian 的对数大小仍可有 $dD$ 量级。仅用上式和 $U>D/d$ 时，两者的比较最多能进入 $dM$ 小于 $D$ 乘若干 $K$ 因子的区域。不是每个导数各有独立的额外素因子，不能把相同的 $R$ 反复计入一个只知道一次整除的量中。§2 还须有 (CD1) 的真点关系才适用。
