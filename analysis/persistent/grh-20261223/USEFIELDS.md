# (1612) 和 (2530) 继承的零点假设清单

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

**清单勘误。** 最初 [BARE §2.3](BARE.md) 引用 EXACTSIEVE、SHORTEDGE 的整份清单，但随后的摘录只写了真指标、共同指标、高次幂等几项。它没有列出由 (1241) 带入的 (300)、(1155)，也漏列 (1415) 的圆分域和 (1446) 的缺 top 付款。下表是这几项与后来各支的合并清单。凡本目录从 (1612) 或 (2530) 引用该笔费用的地方，都按此表连同各自的**新增**调用读。没有削弱定理的逐字前提，没有扩充 P212 假设，没有依据旧摘录推出更窄的 GRH 版本。每个局部代入点仍以链接中的逐项证明为准。

记 $K(m,u,v)=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$。第一族指 $\zeta_{K(m,u,v)}$，两族指它和 $\zeta_{K(m,u,v)(i)}$，后者在本文记为合成域 $K(m,u,v)(i)$ 的 Dedekind zeta。下表的符号逐行局部取值，$[\,]$ 为最小公倍数。每处仅用引文的非平凡零点假设，未假设不同域零点的相关性或误差抵消。先列两种额度共有的部分。

|付款或比较|所用 Dedekind zeta|
|---|---|
|[BLEND §2](BLEND.md) 的基本删除，[ALLOWANCE §1.1](ALLOWANCE.md) 第三至六行、[POWER §1](POWER.md)|两族 $([u,w],u,w),(Cd,C,C),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w)$ 及交换两根分母，参数按各行整除和大小条件。|
|[UNIONBANDS §§2–4](UNIONBANDS.md)、[NEWBANDS §§2–3](NEWBANDS.md) 的 (300)、(1155)|两族 $(Cd,C,C),(\ell d,\ell,1),(\ell d,1,\ell),(u,u,1),(u,1,u)$，包括 $d=1$。有理素数和、(121)、(132) 的 RH 只用第一族 $(1,1,1)$。|
|[QUARTER §§2–3](QUARTER.md)、[INDEXSCALE §2.2](INDEXSCALE.md) 的基本付款|两族 $([u,w],u,w)$ 及 $u=w$ 特例，辅助有理素数和用第一族 $(1,1,1)$。|
|[BOTH §1](BOTH.md)、[LINEPAIR §2.2](LINEPAIR.md)、[AUTOROW §1](AUTOROW.md) 的 (1415)，[WEIGHTEDSIEVE §1](WEIGHTEDSIEVE.md) 的同格比较|第一族 $(1,1,1)$ 和 $(f,1,1)$。后者为 $\mathbb Q(\zeta_f)$，$f$ 是 (1293)、(1299)、(1382) 中相应非主字符的奇导子。原表素因子至多 $2^{16}$，新表至多 $2^{17}$，$f\mid m_s[e,e']$，新表 $f\le255255\cdot2^{2h}$，$h=14,18,24,28$，$m_s$ 如 (1300)，$e,e'$ 为相应支撑的平方自由数。|
|[MISSINGTOP §3](MISSINGTOP.md)、[WEIGHTEDSIEVE §1](WEIGHTEDSIEVE.md) 的 (1446)|两族 $(qd,q,1),(qd,1,q)$ 和第一族 $(1,1,1)$，$q$ 为所缺的实际 top，$d$ 取该节的短约数。|
|[SCHURROW §§1–5](SCHURROW.md)、[FLATROW §§1–7](FLATROW.md) 的 (1351)|两族 $(Cw,C,C)$，$w\mid r$ 并满足所在行长度条件。素数倒数和 (1209)–(1210) 用第一族 $(1,1,1)$。|
|[BOTH §1](BOTH.md)、[LIFTCREDIT §1](LIFTCREDIT.md)、[POWERWALK §1](POWERWALK.md)、[THIRDS §1](THIRDS.md) 的条带与转移|两族 $(Ch,C,C)$，其中 $h$ 分别为短约数、$[d,\ell^a]$、$wa$、$d/3$（限 $3\mid d$）或递推后允许的乘积，按原行取值。$3\nmid Ch$ 时符号支另用第一族 $([60,Ch],C,C)$。有理素数幂、虚质量与下界只用第一族 $(1,1,1)$。|
|[EXACTSIEVE §§1、6](EXACTSIEVE.md) 的真指标容斥|对 $a\mid R_g$，$m_a=C[d,a]$，用两族 $(m_a,Ca,Ca)$，符号支需要时改用第一族 $([60,m_a],Ca,Ca)$。递推让 $d$ 取对应的乘积。素数幂与虚质量用第一族 $(1,1,1)$。|
|[SHORTEDGE §3](SHORTEDGE.md)、[PLAINPOWER §§2、5–7](PLAINPOWER.md)、[ORDSCALE §2.1](ORDSCALE.md) 的 $a_{256}$|两族 $(C,C,C),(Cd,C,C)$，$d$ 如 (1526) 所在支的短约数，$3\nmid Cd$ 的符号支另用第一族 $([60,Cd],C,C)$。补偿和辅助素数估计用第一族 $(1,1,1)$。这里 (1407) 原付款已整笔退回。|

[PARITYEDGE (1220)](PARITYEDGE.md) 使用的符号中间域，按相应证明由所列 $[60,m]$ 的第一族经包含关系取得。没有额外使用中间域的独立假设。交叉配对、前缀遍历和严格有理数比较自身无零点调用。

在 (2540) 上再加入三项。第一项是 [GAPCOVER (2496)](GAPCOVER.md) 对各短约数的两族 $(d,d,1),(d,1,d)$ 和 (2500) 的第一族 $(1,1,1)$。第二项是 [RESIDUALPRICE (2507)](RESIDUALPRICE.md) 的两族 $(d,d,d)$，(2509) 与 [LOGGRID (2525)、(2527)](LOGGRID.md) 的第一族 $(1,1,1)$。第三项是 [ORDCAP §§2–3、6](ORDCAP.md) 在 (370)、(648) 所引 (121) 中的第一族 $(1,1,1)$。局部改表 (2547) 是单独的方法检验，不是 (2540) 的前提，它用 [JOINTTRACE §1](JOINTTRACE.md) 给出的真位置和保留区间的另一份清单。

[PAIDMIX §4](PAIDMIX.md) 的 (2554) 沿用 FLATROW 的用域。进一步改用 [QPIN §§1–3](QPIN.md)、[PINROW §§1–5](PINROW.md) 的 (2569a) 时，$256\le j<768$、$2^{48}<q\le2^{80}$，原真端在 $w\le2^u,\ w\mid r$ 调用两族 $(Cw,C,C)$，另在 $qw\le2^u$ 时调用两族 $(Cqw,C,C)$，均按 LOGSPLIT (1144)–(1145)。大素数质量 (1209)–(1210) 仍仅用第一族 $(1,1,1)$。(2564)–(2568) 的搭档素性和符号只用整数筛及初等互反。有限前缀的 (2571)、(2574) 均无新增用域。
