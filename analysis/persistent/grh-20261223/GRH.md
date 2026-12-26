# A303656 · GRH 与 T 的范围

## 1. 基线与假设

基线 [n-tail](../n-tail-20261213/REVIEW.md) 固定在 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。P 后的自然数指该提交中的 P-NTAIL 卡。A303656、(N) 和 T 仍为 UNRESOLVED。早期结论的 ACCEPT 仅指相应 AI 审阅范围。没有人工审阅声明。

沿用 [P212](../n-tail-20261213/WEIGHTED.md) 的 $\mathrm{GRH}_{9,25}$ 原文。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

扩充清单为空。P206 的 (F6) 和 P212 的 (W6) 实际只要求第一族中奇数 $m\ge3$ 的 $\zeta_{\mathbb Q(\zeta_m,9^{1/u},25^{1/v})}$。P212 只估计下面长轴集合**内部**，没有估计它对任意余集的交叉价格。

## 2. 固定的 T 及切割

用 [TARGET §2](../n-tail-20261213/TARGET.md) 和 [D-CRIT §§2–6、10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的完整 prime-primary 轮。惰性素数是 $p>3,\ p\equiv3\bmod4$。记
$$
h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad H=\max(h,g),\quad D=[h,g],\quad M=(p-1)/2,\quad A=M/H,\quad B=M/\min(h,g).
$$
$q=P^+(D),\ L_p=q^{v_q(D)},\ r_p=D/L_p$，$m_p,n_p$ 分别是 $h,g$ 去掉整个 $q$ 部的值。$\delta_q=1/4$ 对 $q\le31$，其余 $1/2$，$I(r)=\prod_{\ell\mid r,\ \ell\text{ prime}}(1-\delta_\ell)^{-1}$，$\kappa_q=1/(4\delta_q(1-\delta_q))$。不沿用 EXCESS (X1) 的另一套参数。

定义对称核 $K(p,t)$，不同 top 为 0，同轮时自项为 $\kappa_q I(r_p)/(H_p L_p)$。若 $p\ne t$，取 $u=(m_p,m_t),v=(n_p,n_t)$ 和 $H_{p|u,v}=\max(h_p/u,g_p/v)$，有
$$
 K(p,t)=\kappa_q I([r_p,r_t])\min\left\{\frac{uv}{H_pH_t},\frac1{H_p H_{t|u,v}},\frac1{H_tH_{p|u,v}}\right\}.
$$
写 $Y(U,W)=\sum_{p\in U,t\in W}K(p,t)$，$Y(U)=Y(U,U)$。非负和以有限子集上确界解释。**T** 要求每个只含 $p>10^7$ 的有限惰性素数集 $V$ 的 $Y(V)<11/250$。这正是 (9) 取 $\bar w=1/H$，计同轮有序项，含自项。任意 parity 的每个 $z_p$ 固定在全部状态和行上，含零目标。未在适应后测度上假设独立。

设 $P=4\cdot10^9$。依 [P208](../n-tail-20261213/SMOOTH.md) 和 P211 划分
$$
 F_0=\{10^7<p\le P\},\quad F=F_0\cup\{5415470351,8705089891\},\qquad R=\{p>P,\ D_p>300001\}.
$$
所有涉及 $p$ 的集合均限惰性素数。两颗越界标签是 $p>P,D_p\le300001$ 的全部。对任意正整数 $N$ 写 $R_N=R\cap\{D\le N\}$。真实计数的 (W5) 为
$$
 Y(R_N)+2Y(F,R_N)\le b=0.038818519988250877\qquad(N\ge1). \tag{1}
$$
由 P211 这是充分条件。换成 $b_{\rm ex}=11/250-Y(F)$ 才与 T 等价。P208 给的 $b\le b_{\rm ex}\le0.038818519989164969$ 用了完整前缀表，独立复核只覆盖其中指定行。可算前缀须包括所有新旧交叉项。跨窗用 Cauchy 时须先换成有证明的正定上包络或真实 $L^2$。P113 给的是正系数式，不保证原核半正定。

## 3. 长轴、短轴、桥段和缺口

令 $k=100$，$\lambda=1/8-1/k=23/200$，$L=2^{6k+26}=2^{626}$，$j_0=2 L^{16}=2^{10017}$，窗口 $X=2^j,\ X<p\le2X$。$j_0$ 是窗号。$R$ 精确分为
$$
 G=\{p\in R:p\le 2^{j_0}\},\quad U=\{p\in R:j\ge j_0,\ A\le X^\lambda\},\quad S=\{p\in R:j\ge j_0,\ A>X^\lambda\}.
$$
$G$ 从 $P$ 右方的半截窗开始，含两种指标。$S$ 指两阶都短，不能以仅一条短轴代替。对三集取 $D\le N$ 后用相应下标。令 $Z=G\cup S$，则 (1) 的左端精确为
$$
 Y(G_N)+Y(S_N)+2Y(G_N,S_N)+2Y(F,G_N)+2Y(F,S_N)
 +Y(U_N)+2Y(F\cup Z_N,U_N). \tag{2}
$$
P212 在 §1 指明的第一族奇 $m$ 假设下给 $Y(U_N)\le\mathcal E(U_N)\le j_0^{-60}$，其中 $\mathcal E$ 为 P209 (W1)。缺口逐项如下。

1. $G$ 的内部和对 $F$ 的价格。单靠有限筛达不到 $2^{j_0}$，需提前起点及解析过渡。
2. $S$ 的内部和对 $F,G$ 的价格。要控制两个半指数的联合分布、小 top 及相同低位的重合。中等因子可用分裂计数，超大因子或因子跳跃另需估计。
3. $U$ 对 $F,G,S$ 的双向交叉。可用 (W2) 对有界 $\mathcal E$ 部分控制。P215 的 (W13) 另要求余集 $\mathcal E_{-1/2}\le j_0^{40}$，还没给出该输入。
4. 总量能否过 (1)。先做 Phase 0.5，再决定是否推进。若走 (12) 需另核对同一历史下的旧集费用和新集门槛。不能把 $0.044$ 当作 (12) 的旧集 $0.64$ 所给的门槛。

## 4. P196 的位置

[P195–196](../n-tail-20261213/SMOOTH.md) 的 $\mathcal S$ 是 $p-1$ 的**每个素数幂因子**都不超过 $X^{0.453}$ 的指定同余面板。P196 迫使其中至少 $0.0009X/(\varphi(4d)\log X)$ 个 $H>X^{0.7735}/(10^4\varphi(4d)\sqrt{\log X})$。若能把 $H\le X^{0.8}$ 的例外压到 $0.0001X/(\varphi(4d)\log X)$，便由 P195 得此必要条件。对固定 $d$，GRH 下几乎处处大阶所提供的结论在方向和指数上都够强。这里预期用第一族的 $\zeta_{\mathbb Q(\zeta_m,9^{1/u},25^{1/v})}$，$m$ 为奇数，做显式 Hooley 分解。只说全体素数中的相对密度趋零还**不能**覆盖 P196 允许随 $X$ 变化的 $d$，也没有给出 $1/H$ 加权和。这两项区别在后续估计中保留。此处没有把未核实的文献用作证明。
