# 同阶截顶和少数素因子上的条件均值

## 1. 适用对象（P-GRH-13 续 · PROVED）

本篇的代数界不使用 GRH。固定 [D-CRIT](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 原 schedule C、同一 parity，每颗一个固定目标、同一面板的全体历史。取其中任一有限子集 $U$，$p\equiv3\bmod4$，$D=[h,g]>300001$。特别可取截断 $2^{39}<p\le2^n$ 或再限制 $C=(p-1)/(2D)$ 的任一范围。沿用 [ORDCAP §2](ORDCAP.md) 的符号，$D=q^a r$，$Q=\{\ell:\ell<q,\ \ell\text{ 为奇素数}\}$。每个 $D$ 上有三列
$$
 N_D=\#\{p\in U:D_p=D\},\quad
 G_D=\sum_{p\in U:D_p=D}\Gamma_p,\quad
 A_D=\sum_{p\in U:D_p=D}D/H_p,                                    \tag{859}
$$
其中 $\Gamma$ 用 [UNIFORM (173)](UNIFORM.md)。由 [MIXED (234)](MIXED.md)，原 (9) 至多 $\mathcal E(A)$；(12) 此子集并集的平方价至多 $\mathcal E(G)$。此处 $\mathcal E$ 是 [P33 (G2)](../n-tail-20261213/GROWTH.md)，也可对有符号的有限列求值。$N$ 一般不够作上界。下文的 $\mathcal E$ 界均可用于 [ORDCAP (846)](ORDCAP.md) 的剩余量；不能把并集截顶用来上界 T。

### 1.1 常值行和及其最优逐阶截顶

将 ORDCAP 的 $P_\ell(i,j)$ 记作 $K_\ell(i,j)$。记 $I=I(\ell)$，$z=1/\ell$，$t=z/(1-z)$。按 $j$ 求和得
$$
 c_0=1+It,\qquad c_i=I z^i(i+1+t)\ (i\ge1),\qquad
 Z_\ell=\sum_{i\ge0}c_i=1-I+I(1+z)/(1-z)^2 .
$$
因此 (G2) 对一个 $D$ 的全行和（另一个阶任取同一 top）是
$$
 \lambda_D=\frac{\kappa_q I(r)}{D} b_D,\qquad
 b_D=\frac{\prod_{\ell\in Q}(1+It)}{q-1}
        \prod_{\ell^i\parallel r}\frac{i+1+t}{1+It}.                \tag{860}
$$
每项的 $I,t$ 均随 $\ell$ 取值。求和包含所有奇阶，并不限于被素数实现的阶。由 $2uv\le u^2+v^2$ 得
$\mathcal E(B)\le\sum_D\lambda_D B_D^2$。这也是 [P71 (Z1)–(Z5)](../n-tail-20261213/SEPARABLE.md) 所含的一种 Schur 界。本节关心的是其在 (12) 上的逐阶分配以及 §2 如何保留边际。

对 $b>0,\ x\ge0$，令 $\psi_b(x)=b x^2$ 若 $bx\le1$，其余取 $2x-1/b$。取 $0\le y_D\le G_D$。则同一历史的比例 $\alpha_q$ 满足
$$
 \sum_q\kappa_q\mathbb E\alpha_q^2
 \le 2\sum_D\frac{\kappa_q I(r)}{D}(G_D-y_D)+\mathcal E(y),
 \qquad
 \sum_q\kappa_q\mathbb E\alpha_q^2
 \le \sum_D\frac{\kappa_q I(r)}{D}\psi_{b_D}(G_D).                 \tag{861}
$$
证明与 [PRICE §1.4](PRICE.md) 共用 $\alpha^2\le2x+w^2$ 对 $0\le\alpha\le\min(1,x+w)$，$x,w\ge0$。以 $y_D/G_D$ 的比例（无标签时取 0）将每颗的条件命中比例分给 $w$，其余给 $x$。$W_p(1)\le\Gamma_p^2$ 给 Haar 均值至多 $\Gamma_p/D$，历史在低位 $r$ 上按 D-CRIT (4) 至多再乘 $I(r)$。平方项按 (234) 的逐项界得第一式。代 (860) 后每阶最优 $y_D=\min(G_D,1/b_D)$，得第二式。两式在 $G$ 换成 $A$ 后依然成立。若仅估计 (336) 中已分配的份额并且需和 $5L$ 一起使用，应取不截顶的 $\mathcal E$ 界，或先将已分配部分作为并集的非负子函数，检查其点态仍至多 1。

### 1.2 只依赖一颗的版本

若仅取 $p>L$，定义
$$
 i_p=\frac{C+1}{2}-\left\lfloor\frac{\lfloor L/(2D)\rfloor+1}{2}\right\rfloor,
 \quad
 u_p=\psi_{b_D}(i_p)-\psi_{b_D}(i_p-1)+2(\Gamma_p-1).              \tag{862}
$$
这里取偶整数 $L$，于是 $p>L$ 蕴含 $2DC\ge L$；为使涉及等号的情形也成立，要求 $2D\nmid L$，或将式中 $L$ 换作 $L-1$。本篇 $L=2^{39}$、$D>1$ 奇，必无等号。在同一个 $D$ 上按 $p$ 增加排序，$C$ 是严格增加的奇数，故 $i_p$ 不小于该颗序号。$\psi'_b(x)=2\min(1,bx)$ 递增且不超过 2，故 $\psi_b(N_D)$ 的逐单位差可各以 (862) 的差上界，再由斜率上界支付 $G_D-N_D$。于是 (861) 第二式可放大为 $\sum_p\kappa_q I(r)u_p/D$，各项不再依赖别的标签。这两种上界对任何下限 $C>C_*$ 的子集独立成立。子集间的交叉仍须另计。

## 2. 用至多 $d$ 个低位素数的边际改进行和（P-GRH-13 续 · PROVED）

### 2.1 单列的收缩

以下直接使用完整的无穷指数表。令 $\pi_i=c_i/Z_\ell$，$P_{ij}=K_\ell(i,j)/c_i$，$\Pi u=\sum_i\pi_i u_i$（视作常函数）。则
$$
 \langle u,Pv\rangle_\pi=\langle Pu,v\rangle_\pi,\qquad
 \|P(u-\Pi u)\|_{2,\pi}\le\tfrac12\|u-\Pi u\|_{2,\pi}
                               \quad(u,v\in L^2(\pi)).              \tag{863}
$$
对称性由定义，平方平均不增由各行的 Cauchy 及 $\pi P=\pi$。证明第二式只需在相邻行比较一次矩。

* 对 $i\ge1$，从第 $i$ 行到第 $i+1$ 行，未归一化的概率在 $0,\ldots,i$ 同乘 $z$，高于 $i$ 的不动。对 $i=0$，首格同乘 $Iz\le1$，其余不动。因此所有上尾概率都不减。
* 对 $i\ge1$，第 $i$ 行的均值是
$$
  m_i=\frac{i(i+1)/2+it+t+t^2}{i+1+t}
      =\frac{i+t}{2}+\frac{t(1+t)}{2(i+1+t)} .
$$
  同式取 $i=0$ 得 $t$，而真实 $m_0=It(1+t)/(1+It)\ge t$。故 $0\le m_{i+1}-m_i\le1/2$。
* 写 $\operatorname{Lip}(u)=\sup_i|u_{i+1}-u_i|$。对有界 $u$，以逐次差及上尾写出 $Pu$ 的相邻差，绝对值至多 $\operatorname{Lip}(u)(m_{i+1}-m_i)$。级数绝对收敛。若 $\Pi u=0$，则
$$
  \|P^n u\|_{2,\pi}^2
  =\tfrac12\sum_{i,j}\pi_i\pi_j|(P^n u)_i-(P^n u)_j|^2
  \le 4^{-n}\operatorname{Lip}(u)^2\operatorname{Var}_\pi(i).
$$
  最后一项有限，因 $\pi_i$ 由一次多项式乘等比列给出。对 $n=2^k$，反复用 $\|P^h u\|^2\le\|u\|\|P^{2h}u\|$，得 $\|Pu\|\le\|u\|^{1-1/n}\|P^nu\|^{1/n}$。令 $k\to\infty$ 即得。一般 $u$ 截成有界列再减均值，利用平方平均不增取极限。

### 2.2 张量与可以核查的数字

令 $L_q=\kappa_q\prod_{\ell\in Q}Z_\ell/(q-1)^2$，$\pi=\prod_{\ell\in Q}\pi_\ell$，$p_a=(q-1)q^{-a}$（$a\ge1$）。则 $\lambda_{q^a r}=L_q p_a\pi(r)$，其中 $r$ 用其指数向量表示。对任意有限支撑实列 $B$，
$$
 f(r)=\sum_{a\ge1}p_a B_{q^a r},\quad
 U_q(B)=\sum_{D:q(D)=q}\lambda_D B_D^2,\quad
 \mathcal E_q(B)=L_q\langle f,(\otimes_{\ell\in Q}P_\ell)f\rangle_\pi,
 \qquad L_q\|f\|^2\le U_q(B).                                     \tag{864}
$$
最后两步由展开及平方均值；这里 $P_\ell$ 为 (863) 的**归一化**算子。$q=3$ 时空乘积取 1。令 $f_S$ 由 $f$ 在 $S\subseteq Q$ 内每一坐标作用 $1-\Pi_\ell$，在其余坐标作用 $\Pi_\ell$ 得到。各坐标算子可交换，投影自伴且幂等，$f=\sum_S f_S$ 正交，且这些子空间均在乘积转移下不变。由 (863) 固定其它坐标逐次求平方平均，
$$
 V_S=L_q\|f_S\|^2,\quad
 W_S=L_q\langle f_S,(\otimes P_\ell) f_S\rangle,\qquad
 0\le W_S\le 2^{-|S|}V_S .
$$
非负性也可直接看 $K_\ell(i,j)=\sum_{h\ge\max(i,j)}(k_h-k_{h+1})$，其中 $k_0=1,k_i=Iz^i$ 对 $i>0$。所有差非负，有限支撑先展开成平方和，一般情形用上面的 $L^2$ 连续性。特别对每个整数 $d\ge0$ 可取
$$
 \boxed{\quad\mathcal E_q(B)
 \le 2^{-d-1}U_q(B)
      +\sum_{|S|\le d}(W_S-2^{-d-1} V_S)
 \le 2^{-d-1}U_q(B)
      +\sum_{|S|\le d}(2^{-|S|}-2^{-d-1})V_S .\quad}             \tag{865}
$$
两上界均可改 $U_q$ 为 $L_q\|f\|^2$。最右端至多 $U_q$，两式各随 $d$ 不增，因提高一层时，未分解部分及 $U_q-L_q\|f\|^2$ 的系数都减半，新分解的一层所付至多原值。

给出复核所需的边际公式。对 $T\subseteq Q$，令 $m_T(i)$ 是 $\lambda_D B_D$ 按 $T$ 上的**准确**指数 $i$ 分组的和，包含指数 0。$\pi_T$ 为对应坐标的概率，$P_T$ 为转移算子乘积。置
$$
 F_T=\frac1{L_q}\sum_i\frac{m_T(i)^2}{\pi_T(i)},\qquad
 J_T=\frac1{L_q}\sum_{i,j}
      m_T(i)m_T(j)\frac{P_T(i,j)}{\pi_T(j)} .
$$
由 $m_T(i)=L_q\pi_T(i)\mathbb E_\pi(f\mid i)$ 得 $F_T=\sum_{S\subseteq T}V_S$，$J_T=\sum_{S\subseteq T}W_S$。逐子集取差即可。若 $n=|Q|,\ s\le n$，则
$$
 \sum_{|S|=s}\binom{V_S}{W_S}
   =\sum_{t=0}^s(-1)^{s-t}\binom{n-t}{s-t}
      \sum_{|T|=t}\binom{F_T}{J_T}.                              \tag{866}
$$
式中竖写两项表示列向量。系数是每个 $T$ 在 $s$ 元集出现的次数乘正负号。故可只保留每个 $D$ 的一次平方价和 $d$ 个以下坐标的边际，不必构造完整约数表。若每个 $q$ 的 $f$ 为常数，单是 $S=\varnothing$ 已用尽其平方价；不能无条件给全部 $U_q$ 乘 $2^{-d-1}$。

### 2.3 自检

本目录运行下面一行。对小于 3001 的所有奇素数核对前八行的均值和相邻分布函数的前十一项（37752 比较）。另用种子 382021191，$q=3,5,7,11,13,17$ 各七组可正可负的有理权，6783 项有序乘积，验证 (860)、(863) 的张量推论、(864)–(866) 两列在 147 个层数上成立，且保留所有坐标时 $\sum W_S$ 恢复原值。另核 (862) 的 26100 组单调性。

~~~sh
python3 -I -B -S code/gaptest.py | cmp - code/receipts/gaptest.txt
~~~

## 3. 行和基准（P-GRH-97 续 · FINITE COMPUTATION）

只取 $2^{39}<p\le2^{41}$、$p\equiv3\bmod4$、$q<3001$，不删标签。与 [GRAM (299)](GRAM.md) 同类，在此计算**这批内部**的平方价上界。$G_{>h}$ 指只取 $C>h$ 的子集。共有 503352305 颗、502578642 个不同的 $D$，其中 64458 **颗**的 $\Gamma_p>1$，每阶至多 3 颗。不同子集的上界不能相减。

|价目|使用 (859) 哪一列|上界|
|---|---|---:|
|行和 $\sum\lambda B^2$|$N$|.007290105011603297|
|行和|$G$|.007713982586470060|
|行和|$A$|.714186975709123195|
|(861) 第二式|$G$|.006189227536041790|
|同上|$G_{>1}$|.001600053691622804|
|同上|$G_{>31}$|.000133241574695992|
|同上|$G_{>127}$|.000037045583000887|
|(862)|$G$|.008075375136635291|
|同上|$G_{>1}$|.003500411558565083|
|(861) 第二式|$A$|.014731249369543630|

**算法。** 按 [FOLD §1](FOLD.md) 的压缩低片，按 $q$ 合并，轮内按 $D,C$ 排序。每阶从 (860) 的第一积向上取整至 $2^{-42}$，后面的比也逐个向上取整在同一网格，得到 $\bar b\ge b_D$。整数 $g=16x$。计算 $2^{42}\bar b x^2$ 用分母 256；截顶后半段为 $2^{42}g/8-2^{84}/(2^{42}\bar b)$。$\psi_b(i)-\psi_b(i-1)=2\int_{i-1}^i\min(1,bt)\,dt$ 对 $b$ 也递增，所以 (862) 两端用同一 $\bar b$，前项向上、减项向下。再乘 $\kappa I(r)/D$ 向上取整至 $2^{-72}$。$I(r)\kappa$ 分子至多 $2^{22}$ 分母至多 $3^{11}$。128 位乘加使用溢出检查或显然位界（$D<2^{41},\ D/H\le\sqrt D,\ g$ 为 64 位，$g^2<2^{128}$，$vD<2^{59}$ 对分母 $v\le3^{11}$）。256 位汇总只接收除以 $vD>300001$ 后的非负上取整值，加上前一个 64 位低字仍小于 $2^{128}$。$g=16i_p$ 时也有 $16i_p<2^{46}$。所有表项为核对收据所得单侧上界。

**复核。** 全表按片检查人数与 [FRONT](FRONT.md) 的两端之差相同。另取块 256 的前五片 58420 颗，用 Python 重验两轴的阶、top 及十列对精确有理数的逐片放大范围，容差为相对 $10^{-6}$ 加每颗 $2^{-67}$，并检验没有向下偏差。全表 CPU 201.094 秒，峰值 199772 KiB。先按 FOLD 准备截至 1024（不含）的块。

~~~sh
for id in 257:5 1024:11; do
    n=${id%:*}
    s=${id#*:}
    bash code/orderrow.sh 256 "$n" "$s"
    cmp ".work/row256_${n}_$s.csv" "code/receipts/row256_${n}_$s.csv"
done
bash code/rowcheck.sh | cmp - code/receipts/rowcheck.txt
python3 -I -B -S code/rowprice.py 1024 | cmp - code/receipts/rowprice1024.txt
~~~

## 4. 对实际边际的检查（P-GRH-97 续 · FINITE COMPUTATION）

### 4.1 网格、非零格与联合格

只计 §3 内部的 $G$。同阶求和后，以 (860) 的 $b_D$ 乘法顺序（递增素数）逐步向下和向上取整到 $2^{-48}$ 得 $b^-,b^+$。把 $\lambda$ 式中的 $b$ 作相应更换得 $\lambda^\pm$。记
$$
   T=2^{72},\quad
   w_D=\lceil T\lambda_D^+G_D\rceil,\quad
   l_D=\lfloor T\lambda_D^-\rfloor,\quad
   B_D=\frac{w_D}{T\lambda_D},\quad
   U^+=\frac1T\sum_D\lceil w_D^2/l_D\rceil .                      \tag{867}
$$
仅取 $G_D>0$，其余 $B_D=0$。代码校验 $l_D>0$。于是 $B_D\ge G_D$，(G2) 各系数非负，$\mathcal E(G)\le\mathcal E(B)$，且 $U_q(B)$ 的相应项和至多 $U^+$。这样用于计算边际的 $T\lambda_D B_D$ 都是整数，作差不会因放大 $w_D$ 而误用不等式。

每阶按 $r$ 只访问其指数**正**的坐标子集，每个坐标指定一个实际幂次。给每个素数的正指数以相邻编号，所有编号从 0 开始。$m\le3$ 个递增编号 $i_j$ 的槽号为 $\sum_{j=1}^m\binom{i_j}j$，在各个 $m$ 分开存。按末编号 $v$ 分组，每组从 $\binom vm$ 至 $\binom{v+1}m-1$，由归纳得到不相交性。先存 $m=0$ 的总量及正指数条件和。对所需的坐标集 $T'$，用 0 暂表任意指数，逐坐标从 0 格减去所有正格。处理过的坐标，0 都已是准确指数 0，未处理的 0 仍不限制。这就得到 (866) 所需的每个边际 $T m_{T'}$。

对单坐标写 $I=e/d,\ a_0=d(\ell-1)+e,\ a_i=e((i+1)(\ell-1)+1)$ 对 $i>0$，$z=d(\ell-1)^2+e(3\ell-1)$。直接化简得
$$
 \frac1{\pi_i}=\frac{z\ell^i}{a_i(\ell-1)},\qquad
 \frac{P(i,j)}{\pi_j}=\frac{z\,\ell^{\min(i,j)}}{a_i a_j}
             \begin{cases}d,&i=j=0,\\ e,&i+j>0.\end{cases}         \tag{868}
$$
可见公共分母取 $(\ell-1)[a_0,\ldots,a_h]^2$ 即可，$h$ 为可能的最大指数上界，取 $\ell^h\le 2^{30}S/q<\ell^{h+1}$，$S$ 为块数。逐坐标用第二个矩阵作用于整数格向量，最后才取内积并除以各分母的乘积。两个输出是按 $|T'|$ 对 $\lfloor L_q T^2 F_{T'}\rfloor,\lfloor L_q T^2 J_{T'}\rfloor$ 求和。每一个取整最多差 1，空集无差，回读时按 (866) 的符号用相应端点。将低层实际 $W_S$ 的和与 $2^{-s}V_S$ 的和的上端取小；在 (865) 中减去 $V_S$ 时取它的下端，亦与 0 取大。这里不需要在精确的 $V_S,W_S$ 上验证相消的数位。

C++ 中对 $48$ 位缩放的 $b$ 做有检查的 64 位回存。局部因子分子分母不及 $2^{20}$，移位至多 46 位，乘 $g=16G_D$ 检查 128 位乘积。$w_D,l_D$ 使用 128 位，$w_D^2$ 若需更宽用 GMP（本机 64 位 unsigned long），所有非负质量的合并检验加法。$a_i,z,\ell^i$ 以本范围 $\ell<3001,\ h\le28,\ \ell^h<2^{42}$ 在 64 位内。边际个数至多 $\sum_{i\le3}\binom{430}i$，联合格维度乘积小于 $29^3$；全部投影矩阵、内积和高位计价用 GMP 或 Python 整数。

### 4.2 数值

同 §3，以下每行单位 $10^{-18}$，均为平方价上界。$U$ 为 (867)；$d=0,1,2,3$ 为保留 $W_S$ 的 (865)。direct 为按 [GRAM §1.1](GRAM.md) 在当前区间**独立**直接算出的 $\mathcal E(G)$ 上界。按 $D<2^{30}S$，逐颗向上取整的相对倍数至多 $1+S/2^{34}$，故还用 direct 除以这一数的平方（最后十进取整之前）作下界核查。未给出 direct 的行没有作这一步核查。

|$q$|标签|$U$|$d=0$|$d=1$|$d=2$|$d=3$|direct|
|---|---:|---:|---:|---:|---:|---:|---:|
|$<251$|11436780|1729193722998365|866418250828353|437242368441700|223140773722973|116323636387083|12759953084264|
|$[251,1001)$|126616862|3657575625863185|1838683427831346|931318703310488|478865975751567|—|—|
|$[1001,3001)$|365298663|2327213237731188|1170764191256652|592762678179150|304540744909039|—|—|

三行 top 不交，故对 §3 的全部 503352305 颗，同用 $d=2$ 得 $.001006547494383579$；首行改 $d=3$ 则为 $.000899730357047689$。

例如首行，只用 (865) 最右式，$d=3$ 已得 $117416097462130$，再用实际低层得到表中数字。虽不必为每个大约数另估计两端内积，仍需同阶平方价和边际的**真实算术控制**。这里的数字不会自动转为更大窗的上界。

### 4.3 重放

编译依赖 g++、libzstd、libgmpxx、libgmp。第一个小表另以 §3 的小块逐颗读回，直接作 Python 有理矩阵对，1990 颗、20 轮、12935 张边际表、7641535 个有序格对，逐层验证两种整数结果。正式表前两批 CPU 40.563、57.558 秒以内，峰值均不超过 212384 KiB。末批 CPU 227.211 秒，峰值 168544 KiB。direct 首批 CPU 96.945 秒以内、峰值 412928 KiB。脚本参数依次为起块、止块、起片、止片、层数、模式，两个止点都不含等号。direct 省略层数。模式 0 取 (859) 的 $G$。

~~~sh
bash code/directrow.sh 256 1024 0 4 0
cmp .work/directrow256_1024_0_4_0.csv code/receipts/directrow256_1024_0_4_0.csv
for tag in 257_0_3_3_0 1024_0_4_3_0 1024_4_8_2_0 1024_8_11_2_0; do
    args=$(echo "$tag" | tr _ ' ')
    bash code/marginal.sh 256 $args
    cmp ".work/margin256_$tag.csv" "code/receipts/margin256_$tag.csv"
    python3 -I -B -S code/margprice.py 256 $args | cmp - "code/receipts/margprice$tag.txt"
done
bash code/rowcheck.sh | cmp - code/receipts/rowcheck.txt
python3 -I -B -S code/margcheck.py | cmp - code/receipts/margcheck.txt
~~~
