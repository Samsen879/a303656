# 固定素因子个数的短约数覆盖

## 1. 价格的适用范围（P-GRH-91 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [SLACKSTEP §1](SLACKSTEP.md) 的一条带和 $Z_d$，$224\le j<384$，$0<l<h=l+1/4\le j/6-121/8$，$120l\in\mathbb Z$。$X=2^j$，$V=\log X$，$2^l<C\le2^h$，$H_0=j-h,\ H_1=j-l$，$P^+(D)\le2^B$，$18\le B\le48$，$B$ 为整数。本篇不对未限 top 的列使用这个价格。原 schedule C、整轮、固定 parity、真实新旧历史及一次选定的目标均如 [BOTH §1](BOTH.md)。可带 [LIFTCREDIT §1](LIFTCREDIT.md) 的任意一份固定 $0\le\rho_p\le1$，包括直接取 1。所有比较均为同一 $\rho_p$ 的上界。

记 $G=120$，
$$
 u+r/G=\lfloor G(j/2-\lg(.693148j)-3h)\rfloor/G,\quad 0\le r<G,
                 \qquad 36\le u\le116 .                                \tag{1419}
$$
下文 $r$ 仅指格上的小数部分的分子。若 $3\nmid C$ 且附有可解零型的必要符号条件，称为有符号列。其余一律可用无符号列。两列均给
$$
             \mathcal Z(\rho_p I(D))
                  =\frac{VC^2\varphi(C)}{.3691}\sum_p
                       \frac{\rho_p I(D)}{p-1}
$$
的上界，和只取原子集。它们可直接与 (1361) 加 (1403) 的**完整价格**取小。只在需要 (1315) 或 LIFTCREDIT §3.3 的线性组合时将两种权各自的比较结果合成，不能从本篇另扣 (1332)。

**GRH 登记。** 直接界及逐步转移用 (1144) 的两族 $(Cw,C,C)$；在 $3\nmid Cw$ 的有符号情形另用 (1219) 的第一族 $([60,Cw],C,C)$。$w=d$ 或 $d\ell^v$，均为正奇数，允许有重复因子。虚质量、首幂尾及 $\psi$ 的估计只用第一族 $(1,1,1)$。$w\ge2^{H_1}$ 时取真实计数 0。下面不使用 (1145) 的小次数限制，也不用域次数以外的无名 GRH。单纯的覆盖不等式及系数核验不依赖 GRH。

## 2. 一组可由整数运算核验的覆盖

对 $D$ 的不同奇素因子分两组，第一组 $3$ 到 $31$，第二组 $>31$。分别有 $m,n$ 颗。令 $S_1,S_2$ 为这两组的二进对数和，$L_m,U_m$ 为第一组最小的 $m$ 颗的积向下取对数、最大的 $m$ 颗的积向上取对数，$A_n$ 为从 37 起最小 $n$ 颗的积向下取对数。三个量都以 $1/G$ 位为单位取整，空积给 0。只须
$$
 0\le m\le10,\quad 0\le n<64,\quad L_m+A_n\le H_1,\qquad
 L_m\le S_1\le U_m,\quad A_n\le S_2\le nB,\quad S_1+S_2\le H_1.           \tag{1420}
$$
这里 $A_{64}>390$ 由整数积核过。重复素因子不会增加需要覆盖的 $I(D)=(4/3)^m2^n$，(1420) 只用 $\operatorname{rad}D\le D$。

取 $0\le a\le m,\ 0\le b\le n$。记
$$
 T_{mn}(a,b)=\max_{(1420)}
       \left(\frac{aS_1}{\max(1,m)}+\frac{bS_2}{\max(1,n)}\right).
$$
这是一个二元线性极大。先令 $S_1=\min(U_m,H_1-A_n)$，$S_2=\min(nB,H_1-L_m)$。如合计超过 $H_1$，将系数较小的一项的长度减去超额。直接固定两者之和即得此式。空组的长度为 0。

对 $1\le t\le u+8$ 的整数置 $f_t(s)=(t-s)_+$，另置 $f_0=1$。使用非负有理数 $c_{abt}$，常数列 $c_{ab0}$ 只准在 $U_a+bB\le u+8$ 时使用。设对 (1420) 每对整数都有
$$
 \boxed{\quad
 \sum_{a\le m,\,b\le n,\,t}c_{abt}
             \binom ma\binom nb f_t(T_{mn}(a,b))
                  \ge(4/3)^m2^n .\quad}                                  \tag{1421}
$$
则记 $a(d),b(d)$ 为平方自由 $d$ 在两组中的个数，有
$$
 I(D)\le
 \sum_{\substack{d\mid D,\ d\ \mathrm{squarefree}\\ d\le2^{u+8}}}
       \sum_t c_{a(d)b(d)t} f_t(\lg d).                                 \tag{1422}
$$
确实，在每组等概率地取固定数目的子集，平均 $\lg d$ 正是 (1420) 后的线性式。平均 $(t-\lg d)_+$ 至少为 0 和 $t-\mathbb E\lg d$ 的较大者，因而不小于 $f_t(T_{mn}(a,b))$。常数列的所有 $d$ 自动在截断内。按个数乘回，并对各组相加即得 (1422)。不需要给区间选一个代表素数，不需要把素因子当作独立随机变量，也不依赖其排列。

令 $\Pi_0(d),\Pi_1(d)$ 为 $\varphi(d)Z_d$ 的无符号、有符号上界，$3\mid d$ 时两个都取无符号价格。因各项非负，(1422) 给出的价格为
$$
        \sum_{a,b,t}c_{abt}
         \sum_{\substack{d\ {\rm odd\ squarefree},\ d\le2^{u+8}\\
                 a(d)=a,\ b(d)=b,\ P^+(d)\le2^B}}
                     \frac{f_t(\lg d)\Pi_i(d)}{\varphi(d)} .             \tag{1423}
$$
两列可用不同的 $c$。当对同一组 $c$ 有符号核算值 $y$、无符号核算值 $x$ 满足 $y\le x\le2y$ 时，任取两组给出的无符号 $P$ 和有符号 $Q$，可将它们改为 $\min(P,2Q),\min(P,Q)$。这是因为按有符号方案的系数另算无符号可得 $\le2Q$；反向可丢弃符号条件。所有上整在取小之前已经完成。

## 3. 两类质量及真长度

取 $R=32$。在第一组按子集直接枚举，每一项由 $a$、是否含 3 和 $k=\lfloor R\lg d_1\rfloor$ 定址，放入 $1/\varphi(d_1)$。第二组不再按 [INTERVAL (1358)](INTERVAL.md) 的几何级数计价，改用其中已经证明可行的指数级数。记 $v_k$ 为二组素数的虚质量，**以格的下端为下标**：

* $31<\ell\le \min(2^{20},2^B)$ 的每一颗放入实际格 $k=\lfloor R\lg\ell\rfloor$，质量 $1/(\ell-1)$。
* $B>20$ 时对 $i=20R-3,\ldots,RB$ 另放 $k=i-1$，质量 $2^{20}/((2^{20}-1)k)$。按 (1355)–(1357)，实际质量可分到这些位置；每一份的上长度至多是 $k+5$。

对每个二组素因子数 $b$，取
$$
             V_b(z)=\left(\sum_k v_k z^k\right)^b/b!.
$$
(1358) 前的逐系数比较对此仍然成立。也可直接展开有序 $b$ 元组，互异素数项在除以 $b!$ 后正好出现一次。第一组另按选定的 $a$ 和是否含 3 与 $V_b$ 卷积。对每一个总下长度 $k$，上长度可取
$$
 k^+=\min\left\{R(u+8),\,\lceil R(U_a+bB)\rceil,\,
       k+\mathbf1_{a>0}+b+
          4\min\left(b,\left\lfloor\frac{k}{20R-4}\right\rfloor\right)
                    \right\}.                                         \tag{1424}
$$
因每个额外放置的位置至少消耗 $20R-4$，第一组加总后才取格，故 (1424) 覆盖每个真实的非零贡献。取 $f_t(k/R)$ 乘按 $k^+/R$ 求的上界，整个乘积逐项足够。略去 $k>\lceil R(U_a+bB)\rceil$ 或 $k>R(u+8)$ 的位置。单位项 $k=0$ 仍在。

一切质量按 $1/S$、$S=2^{120}$ 向上取。多项式乘法把非负整数系数逐个装进基数 $2^{256}$ 的位块；每次都检查两个系数和的积小于 $2^{256}$，故无进位污染。截断总次数至 $124R$，每乘一次二组素数多项式后除 $bS$ 向上取整。$b\ge24$ 的最小下长度 $24\cdot166>124R$。上界函数的单位也是 $1/S$，乘 $f_t$ 后的分列内和以 $1/S^2$ 上整。直接枚举 3 的列，该列未再乘 $g(3)$ 或任何 $g(d)$。

## 4. 给每个约数计价

令 $s_0=.95,\ s_1=.475$，列号 0 表无符号。若已知 $\lg d\le z\le u+8$，则可用
$$
 \Pi_i(z)=s_i+
       (3.15+.027\,(\lceil z\rceil-u)_+)\,2^{z-u-r/G}.                 \tag{1425}
$$
用 [STOPPING (1398)](STOPPING.md) 的代入，现将 $d\ell$ 改为 $d$，不再需要 $\ell$ 的下界，直接按 $3\mid Cd$ 判列。由 $C^3V2^{u+r/G}\le\sqrt X$，(1391) 的误差系数用 $12.1$ 代 13 后至多 $6.02(1/2+(12.1-7+(z-u)_+)/j)$，这里 $\lg(.693148j)>7$。即得 (1425)。$z\le u$ 时还可与 (1389) 的 $F_i(u-\lceil z\rceil)$ 取小。两者对 $z$ 都不减。为避免将 $r/G$ 的舍入方向弄反，$2^{z-u-r/G}$ 的小数部分由两个独立上界的乘积计算。

**计算的用途。** 以有理目标 $1/2^{64}$ 为单位，先用浮点 LP 寻找系数。对任何候选将负项丢掉，再将非负项向上取整。在全部 $(m,n)$ 上计算 (1421) 左端与右端比值的最小值 $p/q$，只接受 $p/q>0$ 的候选，乘 $q/p$ 后向上取至同一单位，再从整数表逐项复查 (1421)。核验与最终价格均不使用浮点最优性。未用浮点密度的诊断表来定任何一列的费用。

## 5. 按八分之一位递推（P-GRH-91 续，CONDITIONAL）

本节对所有奇正整数 $d$，不只平方自由数。记
$$
 U=u+r/G,\qquad H=\lfloor H_0-1-U\rfloor,\qquad
 E=\lceil\lg j\rceil+\lceil2h\rceil,\qquad
 H\ge100,\quad 1\le E\le42 .
$$
仅在满足所列范围时使用。设 $y$ 为 $1/8$ 的整数倍，$-B\le y\le124$。以下构造 $F_i^*(y)$，满足
$$
         d\le 2^{U-y}\quad\Longrightarrow\quad
                   \varphi(d) Z_d\le F_i^*(y).                         \tag{1426}
$$
$i$ 仍逐个按 $d$ 确定，若 $3\mid d$ 一律取 0。对每个 $y$ 可用直接价格
$$
             s_i+(3.15+.027(-y)_+)\,2^{-y}
$$
及上一格已有的上界，取小。直接价格来自 (1425) 证明中的实数代入 $\lg d\le U-y$，上端用 $U\le j/2-3h-7$。它对 $-y>8$ 也适用，因为 (1144)、(1219) 不要求次数小。$y<0$ 不做进一步转移。下面证明的更新可选用在 $y\ge\max(0,B-12)$ 的格。每格有符号列还与无符号列取小。故 $F^*$ 两列均不增。

### 5.1 逐幂转移

记 $k(v)=\lceil8\lg v\rceil/8$，$i_\ell=0$ 若 $\ell=3$，否则为 $i$。对奇素数 $\ell\le2^B$，令
$$
 T_i(y)=
    \sum_\ell\frac{\lg\ell}{\ell-1} F_{i_\ell}^*(y-k(\ell))+
    \sum_{\ell^a\le 2^y,\,a\ge2}
       \frac{\lg\ell}{\varphi(\ell^a)}F_{i_\ell}^*(y-k(\ell^a)).
$$
写 $c_E=3.15+.027E$，$m=1.61$ 若 $E+y\ge30$，否则为 $2.81$。进一步令
$$
     e(y)=\frac{2m\sqrt{1.88c_E}}{H+y}\,2^{(E-y)/2},\qquad
     e(y)\leftarrow \min(e(y),\,12.5\cdot2^{B-y}/B)
                        \quad\text{仅当 }y\ge B .
$$
此时允许把 $F_i^*(y)$ 与
$$
 \boxed{\qquad
           \frac{T_i(y)+8.01\cdot2^{-y/2}}{H+y}+e(y)
         \qquad}                                                       \tag{1427}
$$
取小。这次没有把 $2^B$ 以外的全部幂主项留作常数。$y$ 大时，小误差不会被该常数挡住。

证明从 (1390) 开始。对满足 (1426) 左端条件的 $d$ 有 $H_0-1-\lg d\ge H+y$。保留的每个幂，$d\ell^a$ 落在已知格 $y-k(\ell^a)$ 上，用 $\varphi(d\ell^a)\ge\varphi(d)\varphi(\ell^a)$。所以保留项可收 $T_i(y)$。不必假设 $\ell\nmid d$。余下的 $a\ge2,\ \ell^a>2^y$ 用
$$
 \varphi(d) Z_{d\ell^a}\le
        \frac{.95}{\varphi(\ell^a)}
       +\min\{c_E2^{-y},1.88\cdot 2^E/\ell^a\}.                        \tag{1428}
$$
在 $\ell^a\le2^{y+E}$ 时有 $\lg(d\ell^a)\le U+E$，得第一误差，同时可用 (1391) 的整数界。在 $\ell^a>2^{y+E}$ 时第二误差本身已是上界，并小于第一误差。$3\mid d\ell$ 等情形在本式主项里全部按无符号收费。

### 5.2 高次幂余项

对 $\Theta(v)$ 沿用 (1394) 的定义。除了 $\Theta(v)\le2.81\sqrt v$，还有
$$
              v\ge2^{28}\ \Longrightarrow\
                          \Theta(v)\le1.61\sqrt v .                     \tag{1429}
$$
偶次幂合计至多 $\psi(\sqrt v)/\log2$，对 $\sqrt v\ge2^{14}$ 用 (121) 加 [STOPPING §2](STOPPING.md) 的有限延长，只用第一族 $(1,1,1)$ 的 RH。奇次幂按 $3,5,\ge7$ 三组，用 HATSEAL §3 已证 $\vartheta(z)\le1.39z$。奇素数的指数至多 $\lg v/\lg3$，不小于 7 的奇指数个数至多 $\lg v/3$，因为 $2\lg3>3$。故 $\Theta(v)\log2/\sqrt v$ 至多
$$
  1+.45v^{-1/8}
  +1.39\left(v^{-1/6}+v^{-3/10}+\tfrac13(\lg v)v^{-5/14}\right)
     <1.61\cdot .693147 .
$$
在所列范围各项不增，起点用整数幂界核过。

将 (1428) 首项乘对数求和，用 $\varphi(\ell^a)\ge2\ell^a/3$ 并从 $2^y$ 起积分，得上界 $.95(3/2)\cdot5.62\cdot2^{-y/2}\le8.01\cdot 2^{-y/2}$。误差在 (1394) 取 $a'=c_E2^{-y}, b'=1.88\cdot2^E$，积分下端 $b'/a'\ge2^{E+y-2}$。可按上述分界使用 $m$，于是误差至多 $2m\sqrt{1.88c_E}\cdot2^{(E-y)/2}$。若 $y\ge B$，还可只对超出的那些幂用 [SLACKSTEP §2](SLACKSTEP.md) 的 (1392) 误差积分。这时 $\lg(d\ell^a)>\lg d+B$，末段右端不超过 $H_1+B$，并有 $2^{\lg d-U}\le2^{-y}$，原分母 $H_0-1-\lg d$ 保留到积分之后，故得到 $e(y)$ 的另一个候选。这一支没有在 $y<B$ 时使用。以上合起来即 (1427)。

### 5.3 数表

首幂至 $2^{18}$ 和底数至 $2^{16}$ 的高次幂直接分格，$\lg\ell$ 用 $\lceil64\lg\ell\rceil/64$。更大的首幂用 (1210) 的第 1 种质量、上端 $8B$。因从负格起 $F_i^*(y)$ 非增，乘格上端后的测试对 $\lg\ell$ 非降，尾和比较方向正确。对 $\ell>2^{16},a\ge2$，令 $k=8k(\ell^a)>256$。每一格的 $\sum(\lg\ell)/\varphi(\ell^a)$ 至多
$$
   (3/2)\,2^{-(k-1)/8}\Theta(2^{k/8})\le4.22\cdot2^{(2-k)/16}.
$$
计入所有这类格至 $8y$，故加回 (1427) 时不留固定的高幂误差。小幂中 $\ell=3$ 另存一列。若尚未计入全部高幂时两列的值都已超过格的原上界，则可不求后面的和。$e(y)$ 中根式先用 $S$ 倍的整数平方根加一上整，再乘 $2^{(E-y)/2}$ 的有理上界。向上取整的乘法分开做，必要时可取小。用两列共同的非负系数，从直接价格归纳可知 $F_1^*(y)\le F_0^*(y)\le2F_1^*(y)$，这在每一格也有断言。

在 (1423) 中，$z=k^+/R$，若 $z\le U$，可在 (1425) 的直接界之外与
$$
          F_i^*(\lfloor8(U-z)\rfloor/8)
                                                                         \tag{1430}
$$
取小。$z>U$ 则用 (1425)。新的 $H$ 取整不同于 (1388)，以便保留 $U$ 的小数部分。两版都可以独立给最终上界。

## 6. 核验

下面固定 $j=236,\ h=l+1/4$。同一套 (1421) 的系数先按 §4 计价，再按 §5 改价。有符号列上整至 $10^{-6}$，原整价取 [STOPPING §5](STOPPING.md) 的七个 $u$ 中最小值。

|$B$|$l$|原整价|§4|§5|
|---:|---:|---:|---:|---:|
|18|6|.022924|.019829|.013021|
|22|6|.263577|.201144|.146610|
|26|6|1.057840|.871456|.702646|
|30|7|3.640711|3.157276|2.720881|
|34|7|6.620271|6.407035|5.617275|
|38|9|16.114874|15.871601|14.333512|
|42|9|20.851375|21.687330|20.179485|
|48|9|27.994468|31.152933|29.187453|

最后一行仍用旧界。这些价格没有直接改动 (1417)。

~~~sh
python3 -I -B -S code/bycount.py 22 30 42 48 | cmp - code/receipts/bycount.txt
python3 -I -B -S code/countcover.py verify code/receipts/countcover.txt | cmp - code/receipts/countcover_check.txt
python3 -I -B -S code/fineslack.py | cmp - code/receipts/fineslack.txt
python3 -I -B -S code/fineprice.py code/receipts/countcover.txt | cmp - code/receipts/fineprice.txt
python3 -I -B -S code/countcheck.py | cmp - code/receipts/countcheck.txt
~~~

独立核验包括两列 5760 个整数约束、226575 个实际求和项。另用普通稠密卷积核 14178 个系数，以 81446 个直接乘积的真实对数长度和权重核虚质量的支配。用 $2^{22}$ 内 295946 个奇素数核 64 个分配格、32 条首幂尾和与 164 个高次幂格。最后 $5\cdot5\cdot4$ 套递推共 99300 个位置，核验开方不等式、截点、单调性及两列次序。完整收据 [countcheck.txt](code/receipts/countcheck.txt)。重选系数只需

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/countcover.py solve 236 22 236 30 236 42 236 48 236 18 236 26 236 34 236 38 >.work/countcover.txt
python3 -I -B -S code/countcover.py verify .work/countcover.txt
~~~

不同优化器可能选出其它系数；以附带的整数表和 verify 结果为准。只用于否定早期候选的浮点诊断分别为 profilecover.py、subsetwalk.sh 和 meanlength.py，重放见各自首行。它们不在本篇的证明链内。
