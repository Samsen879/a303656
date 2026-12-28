# 分裂平均只剩次数大于 \(X^{2/3}/(2j^4)\) 的项

## 1. 算术条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

原 schedule C、D-CRIT §10 原 (12)、任意 parity、每颗素数目标一次固定、同一份新旧全体历史。取 [BARE (1608)–(1613)](BARE.md) 的 $\mathfrak G,\mathfrak R$ 及 [LOGCASH (1657)、(1664)](LOGCASH.md) 的 $a(d),S_j^\cap(d)$。记 $j\ge256$ 为整数，$X=2^j,\ V=\log X$，$M=(p-1)/2$，以下一窗只计 $X<p\le2X,\ p\equiv3\bmod4$ 的素数。取所有正奇整数 $u,v,d$ 满足
$$
 \begin{gathered}
 d\ \text{平方自由},\quad d\le X^{5/12},\quad m=[u,v],\quad md^2\le X,\quad
 P=uv,\quad 2P^3>X ,\\
 b=P\varphi(md),\qquad B_j=\frac{X^{2/3}}{2j^4},\qquad
 H_j(u,v,d)=\sum_{\substack{p<2P^3,\ md\mid M\\
                 9^{M/u}=25^{M/v}=1\bmod p}}\frac Xp .              \tag{1667}
 \end{gathered}
$$
$P$ 在本文指 $uv$。$d$ 可与 $m$ 有公因子，$u,v$ 有序。$H_j$ 的同余条件见 [SPLITROWS §1](SPLITROWS.md) 引用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P98 (Z1)–(Z2) 的说明，即两族 $(md,u,v)$ 的完全分裂指示之差，次数为 $b,2b$。定义
$$
  T_j^>=\sum_{b>B_j} a(d)\sqrt P\,H_j(u,v,d),\qquad
  M_j^>=\frac X{2j}\sum_{b>B_j}\frac{a(d)\sqrt P}{b} .                \tag{1668}
$$
$M_j^>$ 是上界主项，整窗积分同 (1624)，不截在 $2P^3$。$B_j>512\sqrt X$，因为 $2^{256/6}>2^{42}=512\cdot2\cdot256^4$ 且 $(257/256)^{24}<2$。

**定理。** 在开头 GRH 下，如果
$$
 \boxed{\qquad \mathfrak G\le.0081,\qquad
              \sum_{j\ge256}\frac{T_j^>}{X}\le .00031,\qquad}        \tag{1669}
$$
则 $\mathfrak R\le .004239986890001$，故由 (1610) 得原 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。第二个不等式也可用以下逐窗估计代替：
$$
 \boxed{\qquad T_j^>\le \frac{8 X^{1/6}}{V^4}M_j^>
                          \qquad (j\ge256).\qquad}                  \tag{1670}
$$
(1670) 放宽主项的倍数在 256 窗已大于 56000。这里将所有 $d$ 在同一窗内求和，不需逐域检验。保留 $T_j^>$ 里的 $p<2P^3$ 和 $md^2\le X$。与 (1634) 的权不同，(1669) 不含 $I(k)$ 或用 $k$ 限制 $d$ 的互素条件。与 (1648) 相比，允许辅助分母 $d$，但未付域的次数下限有提高。**高次域和有限段两个条件都未证明。**

**零点假设使用范围。** §4 仅在 $b\le B_j$ 的每一项用两族 $(md,u,v)$ 的 GRH。其余付款与 LOGCASH §1、BARE §2.3 相同，即两族 $(m_a,Ca,Ca)$ 及第一族 $([60,m_a],Ca,Ca)$（$m_a,a$ 按 EXACTSIEVE），两族 $(C,C,C),(Ca,C,C)$ 与第一族 $([60,Ca],C,C)$（$a$ 按 PLAINPOWER (1526)），虚质量等取第一族 $(1,1,1)$。下两节估计权和时不用零点假设。

## 2. 先算全部次数的主项系数

固定 $d$。记 $J(t)=t/\varphi(t)$，$y=(X/2)^{1/6},\ L=y^2$。令 $c=(u,v),\ k=uv/c^2$，则 $P=c^2 k,\ m=ck$，给定 $c,k$ 有 $2^{\omega(k)}$ 种有序分解。以下 $c,k$ 均为正奇整数。由
$$
        b\ge \frac{c^3k^2\varphi(d)}{J(c)J(k)},\qquad c>y/\sqrt k       \tag{1671}
$$
得
$$
 \begin{split}
       R_d&=\varphi(d)\sum_{u,v}\frac{\sqrt P}{b}\\
       &\le\sum_{k\ge1}\frac{2^{\omega(k)}J(k)}{k^{3/2}}
                        \sum_{c>y/\sqrt k}\frac{J(c)}{c^2}
        < .124 V^2 X^{-1/6}.                                        \tag{1672}
 \end{split}
$$
这里 (1671) 的第一式来自 $\varphi(ckd)\ge\varphi(c)\varphi(k)\varphi(d)$。

具体用 [SPLITROWS (1631)](SPLITROWS.md) 给出的全范围 $2/t$ 以及同处 $\sum_{a\ {\rm odd}}\mu^2(a)/(a\varphi(a))<1.296$，记 $A=1.296$。由展开 $J(n)=\sum_{a\mid n}\mu^2(a)/\varphi(a)$，有
$$
 \sum_{c\le t,\ c\ {\rm odd}}J(c)\le At,\qquad
 \sum_{c\le t,\ c\ {\rm odd}}\frac{J(c)}c\le A(1+\tfrac12\log t)
                  \quad(t\ge1).
$$
而 $\sum J(c)/c^2\le 1.5 A=1.944$。由 $2^{\omega(k)}\le\tau(k),\ J(lr)\le J(l)J(r)$，把 $k$ 写成两个奇数之积，得
$$
  \sum_{k\le t}\frac{2^{\omega(k)}J(k)}k
        \le A^2(1+\tfrac12\log t)^2,\qquad
  \sum_{k\le t}2^{\omega(k)}J(k)\le A^2 t(1+\tfrac12\log t).
$$
在 (1672) 的 $k\le L$ 部分用内和 $2\sqrt k/y$。余下用 $1.944$ 及上述第二式对 $k^{-3/2}$ 分部求和，舍去下端负项。故
$$
 R_d\le\frac{A^2}y\left[2(1+V/6)^2+1.944\cdot3(2+V/6)\right].
$$
用 $V>.693\cdot256,\ 2^{1/6}<1.123$ 得 (1672)。

## 3. 按两分母的公因子求低次数项

所需的关键界是
$$
       \boxed{\quad
        E_d=\varphi(d)\sum_{\substack{u,v\\ b\le B_j}}\sqrt P
                   < .672 V B_j X^{-1/6}.\quad}                    \tag{1673}
$$
若只以 $b\le B_j$ 对 (1672) 逐项相乘，会多一个 $V$。以下保留 $k$ 的两个不同尺度。没有对高次数项假设相消。

### 3.1 两种平均权

置 $f(a)=\mu^2(a)\prod_{\ell\mid a}(J(\ell)^2-1)$，仅限奇数。展开 Euler 积得
$$
 \sum_a\frac{f(a)}a\le A^{5/2}<1.92,\qquad
 \sum_a\frac{f(a)}{\sqrt a}
       \le\exp\left(\frac{15}{4}
                   \sum_{n\ge3,\ n\ {\rm odd}}n^{-3/2}\right)<20 .
$$
确有 $J(\ell)^2-1\le 5/(2(\ell-1))\le 15/(4\ell)$，第一式逐因子用 $(1+x)^{5/2}\ge1+(5/2)x$。第二式对奇数用首项及积分，指数至多 $5/\sqrt3<2.9$。对任意 $z>0$，
$$
        \sum_{c>z}\frac{J(c)^2}{c^5}
             \le z^{-4}\left(.24+\frac{20}{\sqrt z}\right).           \tag{1674}
$$
事实上 $\sum_{n>t,\ n\ {\rm odd}}n^{-5}\le t^{-4}/8+\min(1,t^{-5})\le t^{-4}/8+t^{-9/2}$，先留首项，其余用间距 2 的积分。用 $J(c)^2=\sum_{a\mid c}f(a)$ 展开并取 $t=z/a$ 即得。

再设 $r_\beta(k)=2^{\omega(k)}J(k)^\beta$。当 $\beta=2/3,2$ 时分别取 $R_\beta=1.414,3.66$，有
$$
         \sum_{k\le t}r_\beta(k)
                 \le R_\beta t(1+\tfrac14\log t) \quad(t\ge1).       \tag{1675}
$$
先用奇数约数对的和
$\sum_{l\le t,\ l\ {\rm odd}}(t/(2l)+1/2)\le t(1+\tfrac14\log t)$。
对 $\ell^e,\ e\ge1$，$2J(\ell)^\beta\le (e+1)+2e(J(\ell)^\beta-1)$，故把奇数上的 $\tau$ 与支撑在奇平方自由数、素数处为 $2(J(\ell)^\beta-1)$ 的乘性函数卷积即为逐项上界。多出的积至多 $A^{4/3}$ 和 $A^5$，因 $(1+x)^{2/3}\le 1+2x/3$、$J(\ell)^2-1\le5/(2(\ell-1))$，同样逐因子比较。这证明 (1675)。

### 3.2 断点和上下两边

记 $B=B_j,\ K=(B/(\varphi(d)y^3))^2,\ U_k=B/(\varphi(d)k^2)$。由 (1671)，有
$$
  c^3\le U_k J(k)J(c),\qquad
  B\le X^{2/3}/(8V^4),\quad
  \log_+ K\le V/3,\quad
              \frac{K^{1/4}}{\sqrt y}\le \frac{1.3}{V^2}.            \tag{1676}
$$
这里 $\log_+ K=\max(0,\log K)$。后两式直接由 $K\le2 X^{1/3}/V^8$ 和 $y=(X/2)^{1/6}$ 放宽而得。

若 $k\le K$，则 $U_k^{1/3}\ge y/\sqrt k\ge y/\sqrt K\ge V^4/1.3^2$。设 $W=(U_k J(k))^{1/3}$。先在 $c\le9W/8$ 加全体奇数的和。在 $c>9W/8$ 处，用 (1676) 给 $c\le W^6 J(c)^2/c^5$。故对这一 $k$ 的所有允许 $c$，
$$
  \sum c\ \le\frac{(9W/8+1)^2}{4}
       +\frac{W^2}{(9/8)^4}\left(.24+\frac{20}{\sqrt{9W/8}}\right)
       \le .47 W^2 .
$$
这里 $1/W\le2/V^4,\ 1/\sqrt W\le1.3/V^2$，用了 (1674)。在 $k>K$ 则在全部允许的 $c>y/\sqrt k$ 上用 $c\le U_k^2 J(k)^2 J(c)^2/c^5$，由 (1674)
$$
  \sum c\ \le U_k^2 J(k)^2\frac{k^2}{y^4}
          \left(.24+20 k^{1/4}/\sqrt y\right).
$$

乘回 $\varphi(d)2^{\omega(k)}\sqrt k$，再除以 $B/y$，两项给
$$
 \frac{y E_d}{B}
 \le .47 K^{-1/6}\sum_{k\le K}\frac{r_{2/3}(k)}{k^{5/6}}
      +\sqrt K\sum_{k>K}\frac{r_2(k)}{k^{3/2}}
              \left(.24+20k^{1/4}/\sqrt y\right).                    \tag{1677}
$$
两边在 $0<K<1$ 仍成立，此时第一个和为空。由 (1675) 分部求和，对 $0<t<1$ 计数为零，故
$$
 \begin{split}
 K^{-1/6}\sum_{k\le K}\frac{r_{2/3}(k)}{k^{5/6}}
   &\le 6 R_{2/3}(1+\tfrac14\log_+ K),\\
 K^\lambda\sum_{k>K}\frac{r_2(k)}{k^{1+\lambda}}
   &\le (1+1/\lambda)R_2
              \left(1+\tfrac14\log_+ K+\tfrac1{4\lambda}\right)
                                      \quad(\lambda=1/2,1/4).
 \end{split}
$$
第一式保留上端项，再把其余项中的对数放到上端。第二式弃下端负项，积分中用 $\log_+ t\le\log_+ K+\log(t/K)$。把这两式代入 (1677)，令 $v=.693\cdot256$。$E_d/(V B X^{-1/6})$ 的上界是
$$
 1.123\left[
 .47\cdot6\cdot1.414(1/v+1/12)
 +.24\cdot3\cdot3.66(1.5/v+1/12)
 +20\cdot5\cdot3.66(2/v+1/12)\,1.3/v^2
 \right] \le .671640899486293 .
$$
这就证明 (1673)。

## 4. 可付的低次数和与余下的价

对 $b\le B_j$，在 (1667) 去掉 $p<2P^3$ 后，用**两族 $(md,u,v)$** 的 GRH 和 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行。因 $\log p>V$、该式的 $c<15$、$\log(960b)\le(2/3+10/256)V$，有
$$
 H_j(u,v,d)
          \le .351 X/(b V)+2.221(2/3+10/256)\sqrt X .
$$
由 (1672)、(1673)，固定 $d$ 的总费用有
$$
 \boxed{\quad
    \varphi(d)\sum_{u,v:\ b\le B_j}\sqrt P H_j(u,v,d)
             < .133 X/V^3.\quad}                                    \tag{1678}
$$
将两项都除以 $X/V^3$，主项至多 $.351\cdot.124 V^4 X^{-1/6}<.00001$，误差项至多 $2.221(2/3+10/256)\cdot.672/8<.131664$。$j^4/2^{j/6}$ 在此范围递减，主项在 $j=256$ 用 $2^{42}<X^{1/6}$。

现在固定真实的 $p$ 及 (1664) 中的 $d$。令
$$
 u=M/h,\quad v=M/g,\qquad
 m=M/(h,g),\quad P=M^2/(hg).
$$
因 $d\mid(h,g),\ d^2\le(h,g)$，有 $md\mid M,\ md^2\le M\le X$；$H^3<M^5$ 给 $P^3>M$，故 $2P^3>p$。两幂条件成立。此处 $H=hg$，与分裂和 $H_j$ 分开使用。
于是每颗至少在一对中出现，且 $1/\sqrt{hg}=\sqrt P/M\le2\sqrt P(X/p)/(X-1)$。所以由 (1666)、(1678)、(1662)，
$$
 \mathfrak R
 \le 10\frac{2^{256}}{2^{256}-1}
       \left[.133 B_*+\sum_{j\ge256}T_j^>/X\right],
 \qquad B_*\le .000857133.                                         \tag{1679}
$$
以 (1669) 代入得至多 .004239986890001。另一方面，(1672) 乘以 $X/(2j)$ 并按 $a(d)/\varphi(d)$ 加总，由 $V/j<.694$，若有 (1670) 则
$$
  T_j^>/X\le 4\cdot.124\cdot.694\, A_j/V^3
         =.344224 A_j/V^3,\qquad
  \sum_{j\ge256} T_j^>/X\le .000295045749792 <.00031 .
$$
此处 $A_j$ 如 (1662)。对真实的 (1664) 项，$d^4\le hg$ 与 $(hg)^3<M^5$ 强制 $d<X^{5/12}$。这个截断在 (1667) 中单列，不能只从 $md^2\le X$ 和 $2P^3>X$ 推出。

## 5. 现有估计能否证明高次域的条件

在 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 把同一改动表用于两个窗，沿用该文 §1 和 [FIRSTCAP §4](FIRSTCAP.md) 登记的 GRH 用域及保留的数值条件。特别是 (1144) 在全部所需 $(md,u,v)$ 上仍成立，所以按原证明 (1678) 仍然成立。每颗改动处保留整数 $M$ 和赋值后的两阶及其整除性，故 (1664) 在 (1667) 找到真实位置的步骤也不变。依 [LOGCASH §4](LOGCASH.md) 的零目标比较，如第二个算术条件也能从这些约束导出，则 (1679) 在改动处的总价小于 .00424，逼得 (1503) 的平方费小于 $.00424/5$，矛盾。因此这些保留条件不能保证 (1669) 的第二式，亦不能保证 (1670)。这里没有为改动后的底数声称真数域的函数方程，也没有否定逻辑上的 GRH 蕴涵。

## 6. 整数核查

~~~sh
set -euo pipefail
python3 -I -B -S code/degreecaps.py | cmp - code/receipts/degreecaps.txt
~~~

[degreecaps.py](code/degreecaps.py) 用整数幂及 Fraction 复核各个界。$e^{2.9}$ 的正项级数算到 10，余项用首个漏项乘以 $1/(1-2.9/11)$ 放大。$X^{1/6}/V^4$ 是递增的，故在首窗以 $V<.694\cdot256$ 核对 (1670) 的 56000。小窗 $10^7<p\le10500000$ 的 15546 颗中 197 颗满足 $H^3<M^5$。其余不可能满足 $p<2(uv)^3$，因为有贡献必须 $u\mid M/h,\ v\mid M/g$。一边从 $M$ 的全部除数直接检验模幂，另一边从 fibrekit 的两个阶枚举约数。两边都用 $j=23$ 的支撑，再把**只用于分栏的** $B_j$ 临时换成 $X^{2/3}$ 以使低次数一栏非空。共 1380 个正项、113 个不同的 $d$，分列 220 和 1160 项，且 (1664) 的 547 个实际位置全部找到。每项另核 (1671) 第一式。没有对这张小表应用正式范围的 GRH 估计。
