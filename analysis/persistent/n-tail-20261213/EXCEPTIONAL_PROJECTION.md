# 按每个原生素数确定承接高重数的切向根

[TANGENT_FLOW](TANGENT_FLOW.md) 的同一整除可以沿单位点第一次吹起后的投影来读。目标是找到每个 $p$ 实际看到的**单个代数根**。只读复核提出在投影中保留一个不定元，先取最高系数，再用根式部分的导数扣去其它根。这里缩短截断及辅助次数，使几乎全部原生质量都达到给定深度；没有丢弃高次幂或重根处的素数。下述重数直接以消元式定义，不用外部相交公式。

## 1. 一个投影的全局损失（P-NTAIL-903 · PROVED）

沿用 [P897 §1](TANGENT_FLOW.md) 的假设和 $b_p$，移心后以 $x,y$ 表示两个坐标，$A-B=(u,v)$。设 $C,S$ 在有理数上互素，次数 $d,e\ge1$，$r,w\ge1$。取该图的任意有限个 $p$，规定
$$
                   1\le\nu=\nu_p=v_p(u)\le v_p(v),\qquad z_0=v/u .
$$
需 $u\ne0$。在此节把 $C,S,G$ 都写为移心后的式子。令
$$
 \begin{gathered}
    C_1(x,z)=x^{-r}C(x,xz),\qquad S_1(x,z)=x^{-w}S(x,xz),\\
    T(W,\Omega)=\operatorname{Res}_x
         (C_1(x,W-\Omega x),S_1(x,W-\Omega x)).
 \end{gathered}
$$
设移心后 $\ln\|C\|_1\le H_C,\ \ln\|S\|_1\le H_S$。置
$$
       B_1=2e(H_C+d\ln2)+2d(H_S+e\ln2).
$$
以 $E\in\mathbb Z[W]$ 表示将 $T$ 视为 $\Omega$ 多项式时各系数在 $\mathbb Q[W]$ 中的 gcd，本原化、正首项。记 $I_\alpha$ 为 $E$ 的根 $\alpha$ 的重数。每个根都同时满足
$$
                   C_r(1,\alpha)=S_w(1,\alpha)=0 .
$$
对每个 $p$ 任取到代数闭包的 $p$ 进赋值延拓，归一化 $v_p(p)=1$。令
$$
  \mu_{p,\alpha}=\min(\nu,\max(0,v_p(z_0-\alpha))),
  \qquad \alpha_p\in\arg\max_{\alpha:E(\alpha)=0}\mu_{p,\alpha}.
$$
并列可以任选。无根时规定 $I_{\alpha_p}\mu_{p,\alpha_p}=0$。则
$$
 \boxed{\quad
   \sum_p(b_p-I_{\alpha_p}\mu_{p,\alpha_p})_+\ln p
                   \le w B_1+4de(H_S+2e).
                         \quad}                                  \tag{EP1}
$$

### 1.1 留下不随投影变化的根

$C_1,S_1$ 在代数闭包上互素。原来的互素性扩标后保持（共轭相乘），在反演 $x$ 后代换可逆，且两式都没有 $x$ 因子。两式公共点有限，例如分别消去另一坐标得到非零一元关系；若一轴不出现则互素时无交点。记 $m,n$ 为两式总次数，$m\le2d,\ n\le2e$。代换后在 $\overline{\mathbb Q}(\Omega)$ 上关于 $x$ 的首系数恰为各自最高齐次式在 $(1,-\Omega)$ 的值，非零且与 $W$ 无关。若某式为非零常数，取 $T$ 为该常数的另一式次数次幂（都为常数取 1），以下空积约定一致。

所以在 $\overline{\mathbb Q}(\Omega)$ 的代数闭包中，$T$ 关于 $W$ 的根精确为这些公共点 $P$ 的 $z_P+\Omega x_P$，互异点给互异根。这里没有新点，因为前面的消元约束已使坐标属于 $\overline{\mathbb Q}$。故 $T\ne0$，并在 $\overline{\mathbb Q}[\Omega,W]$ 中分成首系数 $a(\Omega)$ 和上述首一线性因子相应次幂的乘积。$x_P=0$ 的因子及其重数正是 $E$ 的根及重数。取 $\Omega$ **最高次系数**时，来自其余点的因子都只给常数。因此这个系数为 $c_0 E(W)$，其中 $c_0$ 是非零整数，因 $E$ 本原。由 Sylvester 行列式逐行一范数得
$$
  \deg_W E\le nd+me\le4de,\qquad
            \ln|c_0|+\ln\|E\|_1\le\ln\|T\|_1\le B_1.             \tag{EP2}
$$
行列式的每行是多项式行，每行所有项的一范数和已包括在所给行界中，无须再乘排列数。

### 1.2 局部证明

记 $v_{\rm G}$ 为系数赋值的最小值，乘积下相加，因为分别除内容后在剩余域上乘积非零。下面证
$$
         b_p\le v_{\rm G} T(z_0+p^\nu Z,\Omega)
              \le v_p(c_0)+\sum_\alpha I_\alpha\mu_{p,\alpha}.     \tag{EP3}
$$
右边用 (EP2) 所取的一个系数及线性因子展开。$E$ 本原，故其首系数的赋值恰抵消所有非整根的负赋值（以重数计）。因 $z_0$ 在 $p$ 处整，换元 $W=z_0+p^\nu Z$ 后只有整根有增量，分别为所示最小值。

为证左边，先换
$$
       x=u+p^\nu X,\quad W=z_0+\Omega u+p^\nu Z,\quad
                z=z_0+p^\nu(Z-\Omega X).
$$
$T$ 的 Gauss 赋值不变于 $Z\mapsto Z+(u/p^\nu)\Omega$，因为变换和逆变换都整。用系数环 $\mathcal O=\mathbb Z_{(p)}[\Omega]_{(p)}$，即把内容不被 $p$ 整除的多项式变为可逆。该环每个非零元为 $p$ 的整数次幂乘单位，剩余域为 $\mathbb F_p(\Omega)$。将换元后的 $C_1$ 除去 $p$ 内容得 $Q\in\mathcal O[X,Z]$，有 $Q(0,0)=0$。模 $p$ 后 $Q$ 关于 $X$ 的首项系数是非零常数（相对于 $Z$）。事实上在 $Z-\Omega X$ 倾斜**以前**先去内容，模 $p$ 取非零最高齐次式，代 $(1,-\Omega)$ 即可。内容因可逆变换而不变。

由 (TF1) 证明中清分母的理想包含，及 $T\in(C_1,S_1)$（Sylvester 伴随矩阵，常数式情形直接成立），换元后有
$$
          c^{s-r} T^a x^{aw} G(x,xz)\in (Q,p^{s\nu}).
$$
因 $x,xz$ 均是 $p^\nu$ 的倍数，$S(x,xz)=x^w S_1$。写 $T=p^m T_0$，这里 $m$ 改指换元后的 Gauss 赋值。$T_0$ 模 $p$ 为非零的 $Z$ 多项式，和 $Q$ 模 $p$ 互素。可以先从理想包含中约去公用的 $p$ 幂，每次使右端精度减一，因为 $Q$ 模 $p$ 非零。在剩余精度 $N>0$ 上，若 $T_0^a H\in(Q,p^N)$，模 $p$ 得 $Q\mid H$，故 $H=QJ+pH_1$，再约去一个 $p$ 归纳即得 $H\in(Q,p^N)$。此处互素用的是整除性质，并未假定两个多项式生成单位理想。取 $X=Z=0$ 得
$$
            a m+(s-r)v_p(c)+aw\nu+v_p(G(u,v))\ge s\nu ,
$$
剩余精度非正时也成立。由 $m$ 为非负整数即得左式。

### 1.3 所有重根、所有坏处一起扣

若 $E=1$，(EP3) 直接给 (EP1)。否则取 $L$ 为 $E$ 各不同本原不可约因子各取一次的积，$\deg L\le w$，$L\mid S_w(1,W)$。一元 Mahler 量给
$\ln\|L'\|_1\le H_S+w\ln2+\ln w\le H_S+2e$。整数 $J=\operatorname{Res}(E,L')\ne0$。

若 $\beta\ne\alpha_p$ 仍有 $\mu_{p,\beta}>0$，则 $\beta,\alpha_p$ 都整，且 $v_p(\beta-\alpha_p)\ge\mu_{p,\beta}$。写 $L'(\beta)$ 为首项系数乘所有其它根差的积，非整根的负赋值由首项恰抵掉，故 $v_p(L'(\beta))\ge\mu_{p,\beta}$。任意整根上的赋值至少为 0。对非整根 $\beta$，$v_p(L'(\beta))\ge(\deg L')v_p(\beta)$，这类损失由 $J$ 的乘积式中 $E$ 的首项抵掉。因而
$$
 \sum_{\beta\ne\alpha_p} I_\beta\mu_{p,\beta}\le v_p(J),
 \qquad
 \ln|J|\le(w-1)B_1+4de(H_S+2e).
$$
连同 $c_0$ 对所有素数各付一次，得 (EP1)。对代数数上的赋值可用 [P584 §1.1](ADELIC_PROFILE.md) 的延拓证明；不用选取全体素数间相容的分支。

## 2. 几乎全部原生权重落在高重切向根上（P-NTAIL-904 · PROVED）

采用 [P888 (CD1)](COMMON_DENOMINATOR.md) 和 [P898 §2](TANGENT_FLOW.md) 的 $A,B,C,S,d,e,U,H,\gamma,D',r,w$，$M=(d^2 T)^{1/3},\ H=1000 KM$。本节改取
$$
       s=\left\lfloor\frac{\gamma D'}{K^{13}H}\right\rfloor,\qquad
       n=\left\lfloor\frac{\gamma s}{K^{12}}\right\rfloor .
$$
对 $p^\nu\Vert P_D$，两轴中取在 $A-B$ 上赋值为 $\nu$ 的一轴作 $x$，平手时任取。于是只有两种坐标图。每图照 §1 取 $E,I,\mu,\alpha_p$。有同一整数
$$
      1\le a\le K^{25}H/(\gamma^2 U),\qquad
         s/a\ge \gamma^3D'U/(K^{39}H^2)
$$
使得
$$
 \boxed{\quad
  \sum_{\substack{p^\nu\Vert P_D\\
    I_{\alpha_p}\mu_{p,\alpha_p}<(1-K^{-5})s\nu/a}}
            \nu\ln p\ \le\ K^{-5}\ln P_D .
       \quad}                                                      \tag{EP4}
$$
故除去这点明示的权重，每颗 $p$ 都有**一根**同时给出一个公共切向和 $I_{\alpha_p}\ge (1-K^{-5})s/a$。不要求该根有理，也未用 $\mu_{p,\alpha_p}=\nu$。

### 2.1 缩短两次

由 P888，$K^{-3}\le\gamma\le g<1,\ D'/H^2>K^{1000}$，后式用 $H\le D^{.473}$、$K<D^{.000001}$。故 $s\ge\gamma D'/(K^{14}H),\ \gamma^2s\ge K^{900}H$。取 $\epsilon=1/8$，$s$ 仍满足 [P887 (CL4)](CONTACT_LENGTH.md)。$n\le\lfloor(3/4)gs\rfloor<d$，所有该次数的截断关系均被 $S$ 整除，维数至少
$$
   \binom{n+2}2-rs\ge\gamma^2s^2/(10K^{24}),
$$
因 $n\ge\gamma s/(2K^{12})$。用 (CL6) 后同一饱和格方盒，在原坐标中取非零整式
$$
       F=S^aG\in(C,\mathfrak m_B^s)_{\mathbb Q},\quad
       S\nmid G,\quad\deg F\le n,\quad
       \ln\|F\|_1\le 11 K^{24}H/\gamma^2=:B_2 .
$$
有 $a(U-1),h_0(G)\le B_2,\ e\le n$。由 $U>D/d\ge D^{1/3}$ 得 $a$ 上界。若 $G(A)=0$，由 [P848 (MB3)](MAHLER_BRANCH.md) 如 P898 推出
$$
        2D\ln9\le2n\big(\ln(2n)+4B_2\big)
              \le 110 D'/K<D .
$$
此处 $s$ 也要缩短，否则 $nB_2$ 可过大。于是 $G(A)\ne0$，
$$
     \ln |G(A)|\le B_2+n(D'+3)\le 2s\gamma D'/K^{12}.
$$
末步用 $B_2\le s\gamma D'/K^{20}$ 及 $D'>10$。又 $aw\le n\le s/K^{12},\ \ln c\le H\le\gamma D'/K^{12}$。

### 2.2 两图的总额

原坐标下一范数对数分别至多 $H$ 和 $U+2e\ln2$。平移后可用 $H_C=H+d\ln2,\ H_S=U+3e\ln2$，于是 $B_1\le2eH+2dU+10de$。由 (CL5)，$w\ge e/(2K^3)$。对 $S$ 用 [P432](GRAM_MULTIPLE.md) 的单位点阶界，结合 $\ln(2e)\le U$ 得
$$
        w^3\le 85^3 e^2(U+\ln(2e)),\qquad
                  e\le16\cdot85^3 K^9 U\le K^{10}U.
$$
因此 (EP1) 两图的总价 $B_3$ 满足
$$
     B_3\le 2(2e^2H+6deU+30de^2)
             \le 76 K^{14}d M U .
$$
这里 $e<d,\ e,H\le K^4 M$。由 $s/a$ 的下界及 (CD1)，
$$
   \frac{aB_3}{s\ln P_D}
     \le 76K^{53}d M H^2/(\gamma^4 (D')^2)
     \le 76\cdot10^6 K^{67}\frac{d^3T}{D^2}
                       < K^{-30}.
$$
由 $b_p$ 定义，即使括号为负也有
$$
 \sum_{p^\nu\Vert P_D}(s\nu-a I_{\alpha_p}\mu_{p,\alpha_p})_+\ln p
  \le aw\ln P_D+s\ln c+\ln|G(A)|+a B_3\le K^{-10}s\ln P_D.
$$
取相对缺口 $K^{-5}$ 即得 (EP4)。

## 3. 自检

本目录执行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/exceptional_projection.py
```

用 $D=1,2,3,5,9,15,16$ 的真点增量，直接构造 56 个投影并核算最高项、本原 gcd 和 120 次局部 Gauss 估计，其中 90 次有多个切向根，64 次为奇素数。另核 4 组仅有部分方向共有的初式，以及 90 组含分母的根比较。数值只用于局部恒等式与起点比较。全篇为真底数的必要条件，适用四个 parity、任意固定 targets 和任何先前历史。没有以零目标或历史投影获得折扣。

(EP4) 限制了高重数的分配方式，仍要求 (CD1)。同一切向根可能为很多素数服务，$\mu$ 也可能严格小于 $\nu$。不能把这些交数按素数逐个无权相加，或由此断言两曲线相同。
