# 只在无穷段要求一个分裂素数平均上界

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 定理（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

原 schedule C、原 D-CRIT §10 (12)，一次选定各个目标，固定 parity，整份历史包含全体新旧标签。沿用 [BARE (1608)–(1612)](BARE.md)。无穷端的上界可改为下面的**带正权分裂计数**，不必知道实际阶恰好是多少。每个 $j\ge256$ 令 $X=2^j,\ V=\log X$，$\ell$ 限素数。取所有正奇整数 $u,v$，写
$$
 C=(u,v),\quad k=uv/C^2,\quad m=[u,v]=Ck,\quad P=uv,\quad
                  m\le X,\quad P^3>X/2.
$$
这里的 $C$ 是一对分母的公因子，不要求是准确指标。另取奇平方自由数 $d\le X/m$，$(d,k)=1$，**允许** $(d,C)>1$。令 $g_*(d)=\prod_{\ell\mid d}(I(\ell)-1)$，$\eta(l)=1$ 若 $l$ 的素因子都至多 31（含 $l=1$），否则为 0。取
$$
 \begin{split}
  e&=\lceil\lg P\rceil,\qquad
  F_j(u,v)=\max\{C,2^{\max(0,\lceil(2e+5-j)/3\rceil)}\},\\
  W_j(u,v,d)&=F_j(u,v) I(k)g_*(d)(1+\eta(kd)),\\
  H_j(u,v,d)&=\sum_{\substack{X<p\le2X,\ p<2P^3,\ p\equiv3\bmod4\\
             p\ {\rm prime},\ md\mid M,\ 9^{M/u}=25^{M/v}=1\bmod p}}\frac Xp ,
                  \qquad M=(p-1)/2 .                              \tag{1623a}
 \end{split}
$$
$f_p=1$ 的分裂解释如下。若 $p>5,\ md\mid M$ 则 $p\nmid30md$。按基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 [P98 (Z1)–(Z2)](../n-tail-20261213/ZEROSETS.md)，第一族 $(md,u,v)$ 的完全分裂要求 $p\equiv1\bmod md$ 及两式 $9^{(p-1)/u}=25^{(p-1)/v}=1$。惰性时两阶均奇，等价于 (1623a) 的两个幂条件。第二族 $(md,u,v)$ 加 $i$，两族的完全分裂指示之差正好是和中同余与幂条件的指示，度数分别是 $uv\varphi(md)$ 及两倍。

置
$$
 \mathcal T_j=\sum_{u,v,d}W_j H_j,\qquad
 \mathcal M_j=\frac X{2j}\sum_{u,v,d}\frac{W_j}{uv\varphi(md)} .       \tag{1624}
$$
所有 $(u,v)$ 有序。第二项是整窗分裂主项的一个上界。确切地，按每行密度 $1/(2uv\varphi(md))$ 积分，去掉 $p<2P^3$ 后，$\int_X^{2X} X\,dt/(t\log t)=X\log(1+1/j)<X/j$。这里尚未把真计数和积分比较。

**结论。** 在本节 GRH 下，[BARE (1613)](BARE.md) 与下式足够推出原 (12)、(N)、LP，再加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的密度结论：
$$
  \boxed{\qquad \mathcal T_j\le X^{1/9}\mathcal M_j
                       \quad\text{对所有整数 } j\ge256 .\qquad}      \tag{1625}
$$
也可把右边放宽为 $\frac12 X^{17/18}$。具体地，记 $\mathfrak R_j$ 为 (1609) 第二和限在该窗，**不需** (1625) 或 GRH 就有
$$
     \mathfrak R_j\le \frac{5\mathcal T_j}{X-1},\qquad
               \mathcal M_j< .378 X^{5/6}.                           \tag{1626}
$$
故 (1625) 下 $\mathfrak R<.002618$；右边放宽的版本仍有 $\mathfrak R<.003463$。这些都是条件预算，不是已确定的真费用。

**GRH 清单。** 结论仅用 BARE §2.3 所引的真域和原有范围。分裂解释与 §§2–3 只用 Euler 因子和整数估计，无需再用零点假设。§4 讨论逐行 GRH 时明确使用两族 $(md,u,v)$，方向及副条件同该式。尚未证明 (1625)，尤其不能把 (1624) 的主项上界当作实际素数和的上界。

## 2. 真表逐颗展开

对给定 $p$ 写 $A=M/h,\ B=M/g$，$h,g$ 仍是 9、25 的阶。取 $u\mid A,\ v\mid B$。则 $m\mid M$，以 $d\mid M/m$ 的和消去 $d$。令 $I_{31}$ 仅取 $I$ 中的 $\ell\le31$ 因子。有
$$
 \begin{split}
 \mathcal T_j&=\sum_{\substack{X<p\le2X\\p\equiv3\bmod4}}\frac Xp
    \sum_{\substack{u\mid A,\ v\mid B\\ (uv)^3>M}}
         F_j(u,v)\left(I(M/C)+\eta(k)I_{31}(M/C)\right).              \tag{1627}
 \end{split}
$$
因 $k\cdot(M/m)=M/C$，已含在 $I(k)$ 的素数不能再计，故需 $(d,k)=1$。$p<2(uv)^3$ 与 $(uv)^3>M$ 等价。若 $k$ 有大素数则第二个乘积为零；否则 $\eta(kd)=1$ 恰只用到小素数的支撑。这说明 (1627) 逐项成立，没有交换有符号的无穷和。

对 $\mathfrak R_j$ 中的 $p$，(1627) 保留 $(u,v)=(A,B)$ 这一项即可。此时 $M/C=D,\ (uv)^3>M$，$D=q^a r$ 如 (1608)。若 $q>31$，则 $\kappa_q I(r)=I(D)/2$，否则 $\kappa_q I(r)=I(D)$。故大括号恰为 $2\kappa_q I(r)$ 或更大。另有
$$
   M\mu_p^*=\max(C,2.1 P^{2/3}M^{-1/3})\le F_j(u,v)
          \le C+11P^{2/3} X^{-1/3}.                                 \tag{1628}
$$
下界因 $2\cdot2.1^3<32$，上界在第二支大于 $C$ 时用其立方 $<1024 P^2/X$。即使 $\lceil(2e+5-j)/3\rceil$ 为负，$C\ge1$ 已经覆盖。最后 $1/(p-1)\le (X/p)/(X-1)$，给 (1626) 第一式。

## 3. 主项的绝对常数

### 3.1 低位支撑的总权

记 $J(a)=a/\varphi(a)$，$Q=\prod_{\ell\le31}\ell$。在 $V\ge256\log 2$ 有
$$
   \sum_{\substack{d\le X,\ d\ {\rm odd}\\d\ {\rm squarefree}}}
        \frac{g_*(d)(1+\eta(d))}{\varphi(d)} < .26 V .                \tag{1629}
$$
分开小素因子。置 $A_0=\prod_{3\le\ell\le31}(1+1/(3(\ell-1)))<1.531$。左边不超过
$$
       A_0\left(1+\sum_{\substack{n\le X\\(n,Q)=1}} J(n)/n\right)
      \le A_0\left(1+e^{1/31}\sum_{\substack{n\le X\\(n,Q)=1}}1/n\right).
$$
第二步取 $J(n)=\sum_{a\mid n}\mu^2(a)/\varphi(a)$，用 $\sum_{r>31} 1/(r(r-1))=1/31$。由基线调和数定义或直接以积分作差，$|H_{\lfloor y\rfloor}-\log y-\gamma|\le1/y$ 对 $y\ge1$（$H_n-\log(n+1)\le\gamma\le H_n-\log n$，故正差在 $y=n$ 处乘 $y$ 至多 1，随 $y$ 递减，负差在 $y\to n+1$ 时用 $H_{n+1}-\log(n+1)\ge\gamma$）。由容斥得
$$
  \sum_{\substack{n\le X\\(n,Q)=1}}\frac1n\le
     \frac{\varphi(Q)}Q\left(V+1+\sum_{\ell\le31}\frac{\log\ell}{\ell-1}\right)
                     +\frac{2^{11}}X .
$$
取 $A_0\varphi(Q)/Q<.234$，上式括号中和 $<3.15$，$e^{1/31}\le31/30$，即得 (1629)。

### 3.2 大指标分母的两次求和

令 $A(k)=2^{\omega(k)} I(k)J(k)$，其中 $2^{\omega(k)}$ 是 $k=ab,\ (a,b)=1$ 的有序分解数。求和均只取奇数，有
$$
    \sum_k\frac{A(k)}{k^{3/2}}<5.5,\qquad
    \sum_k\frac{A(k)}{k^{4/3}}<18.                                   \tag{1630}
$$
对 $\sigma=3/2,4/3$，在 20000 以内逐素数乘 $1+2I(\ell)J(\ell)/(\ell^\sigma-1)$，上界是 $5.167144,11.044182$。尾积对数用 $4.1\cdot20000^{1-\sigma}/(\sigma-1)$（对 $\ell>20000$ 逐项用 $4.1\ell^{-\sigma}$ 后对整数积分），即小于 $.057983,.453136$。指数函数用 $1+x+x^2/2+x^3/(6(1-x))$ 控制，见 §5。

对 $T>0$ 有
$$
 \sum_{C>T,\ C\ {\rm odd}}\frac{J(C)}{C^2}
        \le\frac1T\begin{cases}.64804&T\ge2^{19},\\2&T<2^{19}.\end{cases}
 \qquad\sum_{C\ {\rm odd}}\frac{J(C)}{C^{5/3}}<2.3 .                 \tag{1631}
$$
第一支用已核的 [NEWBANDS §2.1 (1157)](NEWBANDS.md) 的 $i=0$。其余同处展开 $J$ 的约数，$\sum_{a\ {\rm odd}}\mu^2(a)/(a\varphi(a))<1.296$，并对任意 $t>0,\ s>0$ 用 $\sum_{n>t,\ n\ {\rm odd}} n^{-1-s}\le(1+1/(2s))\min(1,t^{-s})$。这是首个奇数项加间距 2 的积分。

写 $Y=(X/2)^{1/6}$。$P^3>X/2$ 等于 $C>Y/\sqrt k$。当 $k\le2^{47}$，此下端至少 $2^{19}$。其余 $k^{-1/6}<1/225$。因而
$$
 \sum_k\frac{A(k)}{k^2}
      \sum_{C>Y/\sqrt k,\ C\ {\rm odd}}\frac{J(C)}{C^2}
   \le\frac{.64804\cdot5.5+2\cdot18/225}{Y}.
$$
由 $\varphi(Ckd)\ge\varphi(C)\varphi(k)\varphi(d)$，在 (1624) 对 (1628) 的第二项则可去掉全部截断，分成 (1631) 的 $5/3$ 和 (1630) 的 $4/3$ 两个和。由 (1629) 汇总得
$$
   \frac{\mathcal M_j}{X^{5/6}} \le
    \frac{.26\cdot.694}{2}
     \left\{1.123\left(.64804\cdot5.5+\frac{36}{225}\right)
                    +\frac{11\cdot2.3\cdot18}{2^{42}}\right\}
           \le .377327021203 .                                      \tag{1632}
$$
用 $2^{1/6}<1.123$。从而按 (1625)、(1626) 的 $\mathfrak R_j$ 至多 $1.89\cdot2^{-j/18}$。$\sum_{j\ge256}1.89\cdot2^{-j/18}<.002618$，而 $2.5\sum_{j\ge256} 2^{-j/18}\cdot 2^{256}/(2^{256}-1)<.003463$。两者均能与 (1613) 合用，证明 §1。

## 4. 哪一侧已经受逐域的 GRH 控制

令 $b=uv\varphi(md)$。在 §1 的两族 $(md,u,v)$ 的 GRH 下，若 $b\le X^{11/18}/(3j)$，则
$$
          H_j(u,v,d)\le .92 X^{1/9}\frac{X}{2jb}.                     \tag{1633}
$$
事实上 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行可以去掉上截 $p<2P^3$，且 $\log p>V$。除以 (1633) 中 $.92$ 之后的量，右端至多
$$
    \frac{1/X+.70112}{(\log 2) X^{1/9}}
         +\frac{4.442\log(960b)}{3V}<.92 ,
$$
因 $\log(960b)\le(11/18+1/256)V<.616V$。所以只需在 (1625) 两侧同时限制 $b>X^{11/18}/(3j)$。另一种很短的充分条件是
$$
       \boxed{\sum_{u,v,d:\ uv\varphi(md)>X^{11/18}/(3j)}
                W_j(u,v,d)H_j(u,v,d)\le\tfrac14 X^{17/18}
                  \quad(j\ge256).}                                  \tag{1634}
$$
在原表的全部范围内取和。由 (1632)–(1633)，全体 $\mathcal T_j\le(.92\cdot.378+.25)X^{17/18}<.6X^{17/18}$。故 $\mathfrak R<.004156$，与 (1613) 合用也足够。去掉了低次域，但并未把剩余每一行的误差改成主项的固定倍数。

**高次域的障碍。** (1634) 不能从这批逐域的分裂区间和方向高度界直接推出。取 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 的同一张局部表，用其 §§2–3 给出的真域 GRH 清单选择位置，依该文 §1 保持的各个估计，特别是 (1144)、混合区间、(261)、(738)、(1188)，一律按其原范围使用。两窗内每个改动位置均有 $\widetilde D<X^{3/8}$，故 $(\widetilde h\widetilde g)^3\le X^{9/4}<M^5$。对这两窗的局部表，用 (1623a) 的幂条件与 (1627) 的恒等式。若 (1634) 在两个窗均成立，(1633) 由保持的 (1144) 得到，则只计这些位置的 $\mathfrak R$ 至多 $.004156$。但在 (1503) 的实际历史上，每轮并集比例的平方至多该比例，再按 D-CRIT (4) 逐颗付 $\kappa_q I(r)/D$（每颗取零目标），两窗平方价至多 $\mathfrak R/5$，与 (1503) 矛盾。对 (1625) 同理。若只需逐表示归一化迹精度，还可换用 [UNITTRACE §5](UNITTRACE.md) 的另一张表，仅由 (1617) 即矛盾。这两张表的附加性质不能拼接。所有这些都是已用估计的方法限制，未给出关于真实 GRH 的逻辑不蕴涵。

## 5. 逐项检查

### 5.1 常数

~~~sh
set -euo pipefail
python3 -I -B -S code/splitlimit.py | cmp - code/receipts/splitlimit.txt
~~~

[splitlimit.py](code/splitlimit.py) 按 $10^{-14}$ 格逐次上整。$(1629)$ 的素数对数先提出 $\lfloor\lg\ell\rfloor\log2$，对余数用 $2\operatorname{arctanh} t$ 的前十五项及 $3t^{31}$ 的尾上界，$0\le t<1/3$。用 $.693147<\log 2<.693148$（同一式取 $t=1/3$）。(1630) 的素数幂和尾指数用整数下根；截断 20000 处两积的最终上端分别为 $5.4756124910$ 和 $17.4957350699$。$2^{-1/18}$ 用整数上根求几何和，(1634) 的总价上界向上至 $10^{-12}$ 为 $.004155161574$。

### 5.2 在实际表上从两侧核 (1627)

在 [HOLDCHECK §3](HOLDCHECK.md) 六个小窗，按同一低端重筛，含 449692 颗素数。C++ 写入 (1627) 的价。Python 对每一颗 $(hg)^3<M^5$ 的素数枚举 $u,v\mid M$，分别用模幂检验，先比较结果与指标的约数集，再逐个 $d$ 枚举 (1623a)。其余素数因 $uv\le AB$ 不能入表。共 253 颗、567 对 $(u,v)$、4636 个三元组，另有 1436 处因 $(d,k)>1$ 排除，精确整数逐项合计一致。这里的 $j=38,\ldots,42$，仅作缩小检验。

~~~sh
set -euo pipefail
for i in 128 256 512 1024 2048 4095; do
  j=$((i+1))
  bash code/rowsrun.sh "$i" "$j" sample
  cmp ".work/rowsrun_$i""_$j""_sample.fees.rows" "code/receipts/rowsrun_$i""_$j""_sample.fees.rows"
done
python3 -I -B -S code/divcheck.py | cmp - code/receipts/divcheck.txt
~~~

对 (1627) 的内和乘 $3^{10}$ 得整数，逐项按实际 $M/C$ 的全部小素因子与其余素因子算。先除去至少出现一次的原 $q$，其余的因子试除至当前平方根。$m\mid M$，且原 $C_p$ 是 $C$ 的倍数。$uv\ge16384$ 时立方判别直接通过，因 $M<2^{42}$。乘数 $X/p$ 用 $2^{-32}$ 格外取整。每行九个整数依次为窗号、参与的素数数、$(u,v)$ 对数、其中 $F_j>C$ 处数、单颗最多对数、单颗最高内和、总内和、下端和、上端和。两内和列用 $3^{10}$ 为分母，末两列分母再乘 $2^{32}$，差须等于总内和列。小素数个数至多 10，不同奇素数个数至多 11，$P<2^{84}$，$F_j\le2^{56}$，单项乘 $3^{10}$ 后低于 $2^{86}$。每次聚合、外乘都在 unsigned 128 位中加断言核上界。

### 5.3 全部已存旧块（P-GRH-84 续，FINITE COMPUTATION）

沿用 [BRIDGE §9](BRIDGE.md) 的 256 块，$10^7<p\le2^{39}$ 的全部 10575634156 颗中，10319240 颗满足 $(hg)^3<M^5$。每个 $(p,u,v)$ 计一次，共 21069657 项。以下按 $p$ 的实际窗号取和，23 号只计 $p>10^7$ 的部分，列出的两个比值为上界。完整上下端见 [rowaudit0.txt](code/receipts/rowaudit0.txt)。

|$j$|入账素数|$(p,u,v)$ 数|$\mathcal T_j/X^{5/6}$|$\mathcal T_j/X^{17/18}$|
|---:|---:|---:|---:|---:|
|23|2736|5452|.318572080|.054188713|
|25|8966|18461|.334978560|.048845278|
|30|91902|188073|.293148741|.029084039|
|32|234445|478950|.272963161|.023215347|
|36|1513893|3090894|.257501072|.016093817|
|38|3855425|7884486|.253423419|.013577857|

每个窗均用 (1627) 的**全**表，(1634) 左边只是其中一部分。16 行的两列最大上端分别为 .334978560、.054188713。后者小于 .25。这一检验离 $j\ge256$ 很远，不能用前一列与 (1626) 的 .378 相比来断言分裂主项上界占优，因为 .378 只从 $j=256$ 起对 $\mathcal M_j$ 证明。

~~~sh
set -euo pipefail
for bounds in "0 32" "32 256"; do
  set -- $bounds
  bash code/rowsold.sh "$1" "$2"
  f="rowsold_$1_$2"
  cmp ".work/$f.fees" "code/receipts/oldprice_$1_$2.fees"
  cmp ".work/$f.rows" "code/receipts/$f.rows"
done
python3 -I -B -S code/rowaudit.py 0 | cmp - code/receipts/rowaudit0.txt
~~~

旧块数据另见 [HOLDCHECK §4](HOLDCHECK.md)。首轮两批 CPU 秒 36.8515、258.034，wall 129.897、942.751，峰值各 1800 KiB。rowaudit 同 [.fees](code/feeaudit.py) 逐窗核人数，按 (1626) 左式核实际费用下端不超过上界，并以有理数的六次及十八次方核验每个十进端点。
