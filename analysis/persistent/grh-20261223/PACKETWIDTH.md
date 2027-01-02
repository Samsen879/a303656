# KERNELCUT 和 COMMONHEIGHT 的同核包数核查

## 1. 原引用的范围与本分支实际使用的界（P-GRH-109 续，PROVED）

本篇只为原 (12) 中的两处付款核实输入。下文的基线均为 746e4ff051208df29c8ecaf2069cc1875ced14c8。[UNIT_RELATION §3.3](../n-tail-20261213/UNIT_RELATION.md) 在 (R18) 下写每档至多 $8\cdot10^{24}(K')^4$ 组。其来源 [UNIT_BOX (U1)、§6.1](../n-tail-20261213/UNIT_BOX.md) 是每个**固定尺度**的界，[NEWTON_BOX (U12)](../n-tail-20261213/NEWTON_BOX.md) 另收了尺度数。仅将点数从 (N1) 改成 (R17) 不能直接省掉这一笔。没有得到原结论的反例，也不改它的状态。

取 $X\ge10^6,\ T\ge100\ln(100X),\ K=X/T^2$。给定有限多个不同的满秩子格 $\Lambda\subseteq\mathbb Z^2$，指数各不超过 $X$。每格有非空有限素数包 $\mathcal P_\Lambda$，包两两不交，每包内素数互异。若每个 $p\in\mathcal P_\Lambda$ 都不整除 15 且对所有 $(u,v)\in\Lambda$ 有 $9^u25^v=1\bmod p$，记 $P_\Lambda=\sum_{p\in\mathcal P_\Lambda}\ln p$，则
$$
 \boxed{\qquad\sum_{\Lambda:P_\Lambda\ge T}P_\Lambda
                   \ \le\ 10^{49}T K^5\ln X.\qquad}                    \tag{3690}
$$
这里去掉 (U12) 的一个对数。本分支的两个付款点都只用 (3690)，不必再依赖 (R17) 或 (R18)。本篇不调用零点假设。

## 2. 不同尺度真正占用的盒子

按 $T'=2^aT\le P_\Lambda<2T',\ a\ge0$ 分档，令 $K'=X/(T')^2$。沿 [UNIT_BOX §§1、4、6.1](../n-tail-20261213/UNIT_BOX.md)，在每格中选一对基 $w=(u,v),\ w'=(x,y)$。第一根为 Euclidean 最短非零向量，长 $\lambda$，第二根减去第一根的整数倍使
$$
             |\langle w,w'\rangle|\le \lambda^2/2.
$$
该处短向量的整除与方格碰撞给 $T'/6\le\lambda\le\sqrt{2X}$，所以非空时 $K'\ge1/72$。取二次幂 $U/2<\lambda\le U$ 和 $V=4X/U$。同一处的基估计给 $\lambda\le |w'|\le V$。对 (U1) 而言，$U,V\ge T'/6,\ UV=4X$，两个向量独立，坐标各在 $[-U,U]$、$[-V,V]$，两整数 $n(w),n(w')$ 的 gcd 被包内素数之积整除，因而对数至少为 $T'$。可取
$$
 r=\lceil 100V/T'\rceil,\quad s=\lceil100U/T'\rceil,\quad
 A=T'/(1000r),\quad B=T'/(1000s).
$$
由 (U1) 证明，同盒且按 $b_\sigma>0$ 的三种真假值分出的同组，落在一个非零有理多项式的零集上，双次数至多 $r,s$。这里 $b_\sigma=\ln|9^x25^y|_\sigma$，$\sigma=\infty,3,5$。对前两轴用步长 $A$，后二轴用步长 $B$ 的半开格，均从左端起排，末格含右端且可截短。每轴至多 $10^6 K'$ 格，因为
$r\le106V/T',\ s\le106U/T'$，从而 $1+2U/A,1+2V/B\le1+848000K'$。

现在**先固定第一根的两格**。从中选一根实际出现的 $w_0=(u_0,v_0)$。交换坐标的名称使 $|u_0|\ge |v_0|$，则 $|u_0|>U/3$。对同两格中任一 $w$ 的搭档有
$$
     |u_0x+v_0y|\le U^2/2+2AV .
$$
再固定 $y$ 的格，所有可能的 $x$ 在一个区间内，长度至多
$$
              \frac{U^2+4AV}{|u_0|}+\frac{|v_0|}{|u_0|}B
                   \le 3U+12AV/U+B .
$$
用区间长度除以步长再加 2，所碰到的 $x$ 格数至多
$$
 \frac{3U}B+12\frac{AV}{UB}+3
       \le 1272000\,K'\frac UV+16 .                                   \tag{3691}
$$
因为 $AV/(UB)=sV/(rU)\le106/100$。交换仅为计数时的命名，不改变 (U1) 两底数的次序，也无需给同一格对另乘 2。

由于 $U\le2\sqrt{2X}$，$\sum U/V=\sum U^2/(4X)\le8/3$。尺度数至多 $40\sqrt{K'}$，由 $\sum U\le4\sqrt{2X}$ 和 $U\ge T'/6$ 即得。故 (3691) 对所有可能尺度相加至多
$$
     1272000\cdot(8/3) K' +16\cdot40\sqrt{K'}<4\cdot10^6 K'.
$$
每尺度其余三轴的格数之积至多 $10^{18}(K')^3$。最后乘三处符号的 8 类，整档至多
$$
                         32\cdot10^{24}(K')^4\ \text{组}.             \tag{3692}
$$

## 3. 点数及常数

按 [P-NTAIL-346 (U12) 的逐组证明](../n-tail-20261213/NEWTON_BOX.md) 取
$W=rU+sV\le850K'T',\ (r+1)(s+1)\le60000K'$。有理 Laurent 不可约因子的支撑若为二维，取顶点差行列式绝对值之最大值 $\Delta_i$，则 $\sum_i\Delta_i\le2rs\le120000K'$。对该因子取实现最大值的两条差 $d,e$，在两处 3、5 上读 $\ln|z^d|_\sigma,\ln|z^e|_\sigma$，$z=(9^u25^v,9^x25^y)$。四个数绝对值均至多 $6W\le4X$，最后用 $T'\ge100\ln(100X)$。故 [P-NTAIL-345 (N1)](../n-tail-20261213/NEWTON_BOX.md) 对这条二维支撑的 Laurent 不可约曲线和上述范围内的正有理 $\langle3,5\rangle$ 点给 $10^{18}\Delta_i\ln X$ 的上界。一点决定有序基，故只收一个包的 $2T'$。所有一维因子按 (U12) 的同一证明只付 $6W$，因非零固定整数关系收同组各包中素数之积，每因子的两个步长分别至多其两次数。由 (3692)，$T'(K')^5=2^{-9a}TK^5$，且
$$
  32\cdot10^{24}(2\cdot10^{18}\cdot120000+5100)\frac{512}{511}
       <10^{49}.
$$
这就给出 (3690)。

**原编号的核对。** 另若直接采用基线 (R17) 的点数陈述，即同一二维曲线在**无高度限制**的所有正有理 $\langle3,5\rangle$ 点上至多 $10^{21}\Delta_i(1+\lfloor\lg\Delta_i\rfloor)$，$\lg=\log_2$，则令 $b_+=1+\lfloor\lg\max(1,K)\rfloor$。由 $\Delta_i\le120000K'$ 得 $1+\lfloor\lg\Delta_i\rfloor\le17+b_+\le18b_+$。同一 (3692) 及
$$
  32\cdot10^{24}(2\cdot10^{21}\cdot120000\cdot18+5100)\frac{512}{511}
       <10^{54}
$$
足以补 (R18) 中的尺度求和。此处只说明从 (R17) 到 (R18) 的缺步如何接上，不给 (R17) 新增独立审阅状态。

## 4. 对本分支的两个用途

* 在 [KERNELCUT (1556)](KERNELCUT.md) 取 $X=2^d$，有 $\ln X\le3s+3$，故 (3690) 中的 $10^{49}\ln X$ 可以放大到 $10^{54}(s+6)$，保留原 $N_{s,d}$。
* 在 [COMMONHEIGHT (3733)](COMMONHEIGHT.md) 取 $X=2Y$，$\ln X<L$，故 (3690) 只需 $10^{49}L$，仍可放大至该处的 $10^{54}L$。

两处都由实际核给包且采用原证明已列的 $T$。后续运算无需改小付款范围。

## 5. 重放与小参数核验

在本目录运行

~~~sh
python3 -I -B -S code/packetwidth.py | cmp - code/receipts/packetwidth.txt
python3 -I -B -S code/kernelcut.py | cmp - code/receipts/kernelcut.txt
~~~

第一份的 245 组二进参数逐个遍历可能的二进尺度并核 (3691) 总和，包含只为核代数而选的较小 $T'$。另以 $UV=128,\ U=2,4,8,16$，对 $U^2<4(u^2+v^2)\le4U^2$ 和 $|x|,|y|\le V$ 的整数点直接检验投影带。每种格宽选取 177288 个位置，其中 7800 个为等号，核对最后一轴的区间长度和所占格数。这不需要假设每个点都来自真素数。上界 (3692) 的常数及 §3 两个合计常数均按有理数检验。第二份复查 (1556)–(1560) 在 (3690) 下保留的切口和真素数整除。
