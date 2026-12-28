# 无穷端可只要求自然对数的三次衰减

## 1. 统一条件和平均条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定原 schedule C、D-CRIT §10 (12)、任一 parity、一次选定的目标及新旧共同历史。保留 [BARE (1608)–(1613)](BARE.md) 的 $\mathfrak G,\mathfrak R$，有限段为 $2^{41}<p\le2^{256}$。记 $h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ H=hg,\ M=(p-1)/2$。每个整数 $j\ge256$，置 $X=2^j,\ V=\log X$，均用自然对数。取所有**奇平方自由**正整数 $d$（含 1），置
$$
 \begin{split}
   S_j(d)&=\sum_{\substack{X<p\le 2X,\ p\ {\rm prime},\ p\equiv3\bmod4\\
                     H^3<M^5,\ d\mid p-1,\ d^4\le H}}\frac1{\sqrt H},\\
   a(d)&=3^{-\#\{\ell\mid d:\ \ell\le31,\ \ell\ {\rm prime}\}}
                         +\mathbf1_{d=1},\\
   \mathcal Q&=\sum_{j\ge256} V^3
                \sum_{d\le X^{5/12}}a(d)\varphi(d)\,S_j(d)^2 .       \tag{1657}
 \end{split}
$$
当 $d>X^{5/12}$ 时上面的素数和自动为空，因 $H^3<M^5<X^5$。$\mathcal Q$ 只看 $p-1$ 与两阶之积，不读共同阶、最大素因子、指定符号或零线方向。同一窗内的平方含对角和有序异对。展开时每对的内权只是
$$
   \sum_{d\mid(p-1,p'-1),\ d^4\le\min(H,H')}a(d)\varphi(d)
$$
（仍限奇平方自由数）。没有要求逐颗阶超过 $p$ 的某个固定幂。例如 $H\ge V^{12}$ 已保证任一颗在任一格对 $\varphi(d)S_j(d)$ 的单项贡献至多 $V^{-3}$，因 $d\le H^{1/4}$。

**定理。** 在开头 GRH 下，下列**任一**算术条件就足够推出 (1610)，故得原 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论：
$$
 \boxed{\quad\mathfrak G\le .0081,\qquad
   \varphi(d) S_j(d)\le \frac1{\log^3 X}
       \quad(\text{每个整数 }j\ge256,\ \text{每个上述 }d).\quad}       \tag{1658}
$$
或者只需
$$
             \boxed{\quad\mathfrak G+.45\,\mathcal Q\le .008487 .\quad} \tag{1659}
$$
例如 $\mathfrak G\le.0081$ 和 $\mathcal Q\le.00086$ 即可。第一种假设蕴涵第二种。与 [JOINTCASH (1642)](JOINTCASH.md) 比较，$d=1$ 的衰减从负幂放宽为对数衰减，代价是另有 $d>1$ 的同余类。与 [AXISDIV (1066)](AXISDIV.md) 比较，这里保留 $J=256$，对数幂和所需的约数集不同。不能只验 $d=1$。这两个条件仍为 OPEN。

**GRH 使用。** 只在 [BARE §2.3](BARE.md) 的其余付款中用开头零点假设。真指标项取两族 $(m_b,Cb,Cb)$ 与第一族 $([60,m_b],Cb,Cb)$（$b,m_b$ 是 EXACTSIEVE 的 $a,m_a$）。$a_{256}$ 取两族 $(C,C,C),(Cb,C,C)$ 与第一族 $([60,Cb],C,C)$，其中 $b$ 依 PLAINPOWER (1526)。虚质量等处还取第一族 $(1,1,1)$。下文的比较、乘积估计和无穷求和均不用 GRH。

## 2. 短约数为何足够

取 $D=[h,g],\ n=(h,g),\ k=D/n$，故 $H=Dn$。只需 $D>300001$，此处依基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P208。记 $q=P^+(D), q^a\Vert D, r=D/q^a$，用 (1608) 的 $\kappa_q,I$。逐颗有
$$
 \boxed{\quad
 \kappa_q I(r)\max\left\{\frac{\sqrt H}D,\frac{2.1}{H^{1/6}}\right\}
     \le \sum_{\substack{d\mid D\\d^4\le H}} a(d)
     \le \sum_{\substack{d\mid p-1\\d^4\le H}} a(d).\quad}             \tag{1660}
$$
所有 $d$ 仍限奇平方自由。以下两支取大，无需把两价格相加。

### 2.1 第一支

写 $w(d)=a(d)-\mathbf1_{d=1}$。$I(D)\le I(n)I(k)$，且 $I(k)\le\sqrt k$，因逐奇素数比较 $4/3\le\sqrt3,\ 2<\sqrt{37}$。所以第一支的 $I(D)/\sqrt{k}$ 至多 $I(n)$。这是只需要 $d^4\le H$ 的原因。

若 $q>31$，$\kappa_q I(r)=I(D)/2$。$I(n)=\sum_{d\mid n}w(d)$。独立包含每颗 $\ell\mid n$，概率 $(I(\ell)-1)/I(\ell)\le1/2$，则乘积为 $d$ 的概率为 $w(d)/I(n)$。用同一批独立均匀实数将概率都升至 $1/2$，乘积只能增加。升后乘积与其模 $\operatorname{rad}(n)$ 的互补约数同分布，所以至少一半质量在 $d^2\le n$。原权也至少一半在该段，且 $d^4\le n^2\le H$。

若 $q\le31$，$\kappa_q I(r)=I(D)$。这时只用到 10 个奇素数。因 $d^2>n$ 蕴涵 $d^2>\operatorname{rad}(n)$，只需有限上界
$$
      \max_{T\mid 3\cdot5\cdots31}
          \sum_{\substack{d\mid T\\ d^2>T}}3^{10-\omega(d)}
              =52600 <59049=3^{10} .                               \tag{1661}
$$
乘积只过奇素数。按 $\omega(T)=0,\ldots,10$ 分列取大，值依次为
$0,19683,26244,34992,29160,38880,34344,42876,43560,49170,52600$。
代码枚举全部 $2^{10}$ 个 $T$ 的子集，另按所有互不交的有序子集对计数。漏掉的总权小于 1，由 $a(1)$ 中的额外 1 支付。

### 2.2 第二支

若 $t=\omega(D)\ge7$，由 [FIRSTCAP (1637)](FIRSTCAP.md) 第二支至多 $2.1\cdot1.584<10/3$。至多三颗不同素因子超过 $D^{1/4}$，故右端至少有 $2+4/3$。若 $1\le t\le6$，其中 $s$ 颗不超过 31，则
$$
 \kappa_q I(r)=(4/3)^s 2^{\max(0,t-s-1)},\quad
 H\ge D\ge\max(300001,3^s37^{t-s}).
$$
以前式乘 $2.1$ 除以后式最右端的六次根，再除以 $2+(t-3)_+/3$，六次方至多 $.074334099101$（27 对整数直接比较，最大在 $t=4,s=0$）。同一素因子论证给右端至少 $2+(t-3)_+/3$。至此得到 (1660)。

## 3. 两次 Cauchy 与总价

按 [DISCOUNT §1.1 (133)](DISCOUNT.md) **第一行的证明**，可将该行的 .242 改为 .238。这里仅用该行的有限容斥及调和和，未用该文 (132)。具体地，在其中大于 31 的素数乘积上，
$$
 \sum_{\ell>31}\frac1{\ell(\ell-1)}
 \le \sum_{m\ge18}\frac1{(2m)^2}
 \le\frac1{68}<\frac1{62}.
$$
此处 $\ell$ 取素数，首个为 37。故该积小于 $62/61$，乘原来的 $P(31)\alpha$ 得
$$
       \frac{62}{61}\,\frac12
             \prod_{3\le\ell\le31}\left(1-\frac2{3\ell}\right)
                <.237714802696<.238 .
$$
因 $X^{5/12}\ge e^{32}$，可以取
$$
 A_j=\sum_{d\le X^{5/12}}\frac{a(d)}{\varphi(d)}
       \le 1+.238(5V/12+4.2),\qquad
 B_*=\sum_{j\ge256}\frac{A_j}{V^3}\le .000857132664164 .              \tag{1662}
$$
用 $.693j<V<.694j$，把两种递减幂次自 255 起积分，末项上界是
$$
 \frac1{.693^3}\left(
       \frac{.238\cdot5\cdot.694}{12\cdot255}
             +\frac{1+.238\cdot4.2}{2\cdot255^2}\right).
$$
由 (1660)，
$$
 \mathfrak R\le5\sum_{j,d}a(d) S_j(d)
   \le 5\sqrt{B_*\,\mathcal Q}.
                                                                        \tag{1663}
$$
即对指标对 $(j,d)$ 用一次 Cauchy，另一次用于
$$
 \big(\sqrt{\mathfrak G}+\mathfrak R\big)^2
 \le (1+25B_*/.45)(\mathfrak G+.45\mathcal Q).
$$
均可先在有限截断求和。若 (1658) 成立则 $\mathcal Q\le B_*$，直接有 $\mathfrak R\le .004285663320820$。若 (1659) 成立，右端至多 $.008891138209500<.0943^2$，这里用 $B_*\le.000857133$。这证明 §1 的蕴涵。

## 4. 适用边界与复核

按 [JOINTCASH §4](JOINTCASH.md) 对 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 的两窗改动表，(1660) 仍成立。改后两轴的阶均为 $\widetilde D<X^{3/8}$，故在 (1657) 的限制内。若保留的全部分裂区间、投影及次数条件已足以推出 $\mathcal Q\le.00086$，则由 (1663) 在两个窗的这些位置即可得 $\mathfrak R<.004293$。这与 [FIRSTCAP §4](FIRSTCAP.md) 相同的零目标比较矛盾。更一般地，即使只推出 (1659)，由 (1663) 在改动位置的上界也小于 .0943，故付完这张表的零目标平方费小于 $.0943/5$，同样与 (1503) 矛盾。此处引用的 GRH 用域、改表保留条件按 PAIRPROJECTION §1、FIRSTCAP §4。这里对真实数域的 GRH 没有建立逻辑不蕴涵。

~~~sh
set -euo pipefail
bash code/logcash.sh 0 1 10500000
cmp .work/logcash_0_1_10500000.txt code/receipts/logcash_0_1_10500000.txt
python3 -I -B -S code/logcaps.py | cmp - code/receipts/logcaps.txt
~~~

[logcaps.py](code/logcaps.py) 用整数或分数比较全部常数。小窗逐颗枚举 $M$ 的奇平方自由约数，fibrekit 验阶。15546 颗中 197 颗满足 $H^3<M^5$，其中 185 颗还满足 $D>300001$，对这 185 颗逐颗核 (1660) 最左端不超过最右端。197 颗共 1532 项、176 个不同的 $d$，独立遍历的各项与 [logcash.cpp](code/logcash.cpp) 一致。所有这样的早窗检验都只是缩小范围，没有检验 (1658) 正式区间。

## 5. 只在两轴都读到的低位取约数（P-GRH-126 续，CONDITIONAL）

仍取 §1 原 GRH 及相同用域。以下可将 (1657) 的两个限制 $d\mid p-1,\ d^4\le H$ **同时**改为
$$
             d\mid n,\quad d^2\le n,\qquad n=(h,g).                    \tag{1664}
$$
记新的量为 $S_j^\cap(d),\mathcal Q^\cap$。$(1664)$ 蕴涵原两个限制，故 (1658)、(1659) 若用新量是较弱的条件。它们仍各自足以推出 (1610)。这里的 $S_j^\cap(d)$ 仍包括 $H^3<M^5$ 的所有形状。也可在 (1658) 中只用 (1664) 的 $d\mid n$ 而保留 $d^4\le H$，或在 $d\mid M$ 上只加 $d^2\le n$。这几种约数条件不用同时证。

### 5.1 精确的逐颗常数

奇数 $D>300001$ 时的最优普适界为
$$
 \frac{\kappa_q I(r)}{D^{1/6}}
 \le \frac{(4/3)^2 2^6}{8772045377685^{1/6}}
       <.79227139 .                                                 \tag{1665}
$$
这里说的最优只针对所有这样的奇数，未要求有素数实现指定 $D$。若 $q>31$，左侧是 $\frac12\prod_{\ell^v\Vert D}I(\ell)\ell^{-v/6}$。要取得上界只需把每个正指数降到 1，并恰好取 $I(\ell)^6>\ell$ 的全部奇素数，即 $3,5,37,41,43,47,53,59,61$。其积为式中的整数，合于限制且取等号。若 $q\le31$，至多六个不同素因子时用 $(4/3)^6/300001^{1/6}$。至少六个不同因子时以最小六个奇素数的积 $255255$ 为分母内的下界，其余每一个因子对左侧只会缩小。这两项都小于 $.706$。代码对以上比较取六次方验算。

### 5.2 代入与其它用途

(1660) 的第一支原本就只用了 (1664)。第二支按 (1665) 至多 $2.1\cdot.79227139<1.664$，仅 $d=1$ 就可支付。因此
$$
 \mathfrak R\le 5\sum_{j,d} a(d) S_j^\cap(d)
       \le 5\sqrt{B_*\,\mathcal Q^\cap}.                              \tag{1666}
$$
总价与 (1663) 完全相同。(1503) 的方法限制同样适用。这个式子不使用关于 $q$ 的新增分裂估计。另在 [FIRSTCAP §2.2](FIRSTCAP.md) 可把 $16.65$ 换为 $8.31$，因为 $5\cdot.79227139(1/64+2.08)<8.31$，$4/p$ 的分支沿用原界。此处保留原文较宽常数，使既有收据继续适用。

~~~sh
set -euo pipefail
bash code/commoncash.sh 0 1 10500000
cmp .work/commoncash_0_1_10500000.txt code/receipts/commoncash_0_1_10500000.txt
python3 -I -B -S code/logcaps.py common | cmp - code/receipts/commoncaps.txt
~~~

§4 同一个小窗，按 (1664) 仅余 73 个 $d$ 与 547 个正项。分别在 $M$ 的全部平方自由约数中测试两阶、以及直接枚举 $n$ 的平方自由约数。两种计算逐格一致。对符合 $D>300001$ 的 185 颗，独立检查 (1660) 的最左端可按 (1664) 支付。
