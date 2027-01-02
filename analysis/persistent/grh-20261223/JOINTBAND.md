# 读过两个改动窗并保留全部奇根分母的共同点列

## 1. 加强的有限支撑检验（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

**结果。** 在 [THINBAND §1](THINBAND.md) 的全部量词、模数及同一张局部底数表上，(2782)–(2785) 可同时要求如下条件。

* 按 [RAYTRACE (2820)](RAYTRACE.md) 两根分母和规范圆分模数反演，**每层均为非负点列，重数是 $\varphi([a,b])$ 的整数倍**。即存在一份公共的 $\sigma_{m,a,b}$ 使
$$
         \mathcal Z_{n,u,v}
          =\sum_{a\mid u,\ b\mid v}
              \sum_{[a,b]\mid m\mid n}^{\rm 规范}\sigma_{m,a,b}.
                                                                         \tag{2828}
$$
未受影响的层 $(ab,\Delta)=1$ 完全用真值。这样不仅对固定分母，而且对 $n\mid n',u\mid u',v\mid v'$ 同时有逐点重数包含。各 $n$ 规范，全部根分母均为奇数。不给不存在的任意混合方向附加要求。
* [EVENSPECTRUM (2327)](EVENSPECTRUM.md) 的高度 32 表仍可满足
$$
          \mathcal Q^{32}_{\rm form}(Y)>
               \tfrac12\exp(V_0^{3000}),\qquad Y\ge2X_1,            \tag{2829}
$$
并保留 (2783) 原历史下**实际并集**的超支。

这里 (2784) 在每个受影响域仍然读到整个相关窗口。特别是 $n=\ell$ 时的两个单根域和双根域不再各配独立的点列。这个结论限制的是由有限支撑公式和重数共同性推出正面结果的办法。没有得到改后 Euler 乘积的真零点，也没有推断真正的 GRH 与 (12) 或 T 之间的逻辑独立性。

**用域。** 只用 THINBAND §1 所列域。面板和真位置按该处 JOINTBINS、JOINTTRACE 的完整清单，抽取时用第一族 $(\ell,\ell,1),(\ell,1,\ell)$，$\ell\in\Delta_i$。下文对每个规范 $n$、每个正奇 $u,v\mid n$ 用第一族 $(n,u,v)$ 的真实零点和显式公式。第二族通过 $[4,n]$ 处理。$\mathbb Q$ 用第一族 $(1,1,1)$。真重数的 (2820) 不增加零点假设。

## 2. 先反演两个根分母

沿用 THINBAND 的 $i=0,1$，$X_i=2^{j_i}$，$V_i=\log X_i$，$\Delta_i$ 是两组素数。记 $\eta_i=X_i^{-.388}$，取该文 §§2–3 已选好的全部局部值。定义 $i(a,b)$ 为 $\ell\mid ab,\ \ell\in\Delta_i$ 的最大 $i$，没有时记为 $\bot$。固定规范 $n$ 记
$$
 L=\log n,\quad U=\log L,\quad W'=n^2 L^2/U^{12},\quad
 W_i=\max(W',4X_i),\qquad B_i=\log W_i .
$$
此组记号只在 $i(a,b)\ne\bot$ 且 $[a,b]\mid n$ 时使用。此时 $L\ge.445 V_i,\ U>2^{100}$，$2L<B_i\le2.3L$，由 (2784)、(2788)，并用 $j_0\ge2^{2^{2000}}$。下文 $D(s)=\log(2+|s|)$。

真零点的计数测度记作 $\mu_{n,u,v}$，$d,A,P(s),c(k),\widetilde c(k)$ 均按 (2785)。对 $a,b$ 用 (2820) 的横杠表示**只作分母反演**，故 $\bar d=\varphi(n)\varphi(a)\varphi(b)$。随后对 $[a,b]\mid m\mid n$ 作规范反演记为 $\mathscr M$，合成用星号。由 (2820)，$\bar\mu$ 与 $\mu^*$ 都是非负测度。对 $y=(n,a,b)$，$i=i(a,b)\ne\bot$，设
$$
 \begin{split}
 R_y(W;s)&=-2\sum_{2\le k\le W}
       \big(\overline{\widetilde c}_y(k)-(1-\eta_i)\bar c_y(k)\big)
                                      \frac{\cos(s\log k)}{\sqrt k},\\
 \lambda_y(W)&=(1-\eta_i)\bar\mu_y+
        \frac{\eta_i(\bar A_y+\bar d_y P(s))+R_y(W;s)}{2\pi}\,ds .
 \end{split}                                                        \tag{2830}
$$
未受影响时取 $\lambda_y(W)=\bar\mu_y$。对 $i\ne\bot$，两分母不全为 1，极点常数已被反演消去。以第一族 $(n,u,v)$、$u\mid a,v\mid b$ 的真 GRH 按 (355) 相减，(2830) 对支撑在 $[-\log W,\log W]$ 的全部 (2785) 测试给出该公式右边的根分母反演。这里 $W$ 可任取足够大的有限数。当 $i=\bot$，两种系数在所有幂次上相同。

### 2.1 不同根分母的测试支撑

对 $x=(n,u,v)$，$i=i(u,v)\ne\bot$，取
$$
 \Lambda_x=\sum_{a\mid u,b\mid v}\lambda_{n,a,b}(W_i).
$$
未受影响时令 $\Lambda_x=\mu_x$。按反演还原，$\Lambda_x$ 已经在各自的支撑上满足 (2785)。但一般 $\bar\Lambda_y$ **不等于** $\lambda_y(W_{i(a,b)})$，因为某一较小分母的支撑变长。以下把差额显式写出。若 $i(u,v)=1$ 且 $W_1>W_0$，从 $u,v$ 各去掉全部 $\Delta_1$ 素因子幂得到 $u',v'$，再去掉 $\Delta_0$ 素因子幂得到 $u'',v''$。令
$$
     J_x(s)=-2\eta_0\sum_{W_0<k\le W_1}
      \big(c_{n,u',v'}(k)-c_{n,u'',v''}(k)\big)
                                 \frac{\cos(s\log k)}{\sqrt k}.        \tag{2831}
$$
其余 $J_x=0$。确有
$$
        \bar\Lambda_y=\lambda_y(W_{i(a,b)})+\bar J_y(s)\,ds/(2\pi)  \tag{2832}
$$
（未受影响只取真值）。证明是先把 $\Lambda_x$ 的求和点各自换回本来的 $W$，误差仅来自 $i(a,b)=0$ 的项。此时 $W_1=4X_1$，$n\le4X_1$。晚窗的改动不动这些分母的任何幂次，早窗改动在 $k\le4X_1$ 出现时，若 $p\nmid30n$ 则 $n\mid k-1$，违反 [THINBAND (2786)](THINBAND.md) 对早窗底素数和晚窗指定 $\ell\mid n$ 的条件。坏处始终保留真系数。因此这些 $y$ 在差额中的 $\overline{\widetilde c}_y=\bar c_y$。把它们相加，$i=0$ 的根分母层正是去掉晚窗后的域减去再去掉早窗后的域，得到 (2831)。最后才按分母反演。此处的跨窗项不能直接舍掉。

## 3. 反演时保留对真一次项的消去

仍取 $y=(n,a,b)$，$i=i(a,b)\ne\bot$，省略 $X=X_i,V=V_i,\eta=\eta_i$ 的下标。则
$$
 \frac{|R_y(W_i;s)+\bar J_y(s)|}{\bar d_y}
  \le\eta\left(2048L/U^5+
               \mathbf1_{n\le4X} X^{-.0002}D(s)\right).            \tag{2833}
$$
若只把 THINBAND (2792) 逐层取绝对值，就会多损失 $U$ 的四次方。以下先在根分母上消去没有改动的远处一次项。

对根分母的反演，逐项取绝对值时，次数之和除以 $\bar d$ 至多
$$
        \prod_{\ell\mid a}\frac{\ell+1}{\ell-1}
        \prod_{\ell\mid b}\frac{\ell+1}{\ell-1}\le (3U)^4 ,
$$
用 [EVENSPECTRUM §§2–3](EVENSPECTRUM.md)。以下每个部分都已含外因子 2。

1. 取 $k=p>4X,\ p\nmid30n$，若出现则 $k\le W'$，改动差为零，因为以后各窗不改变本分母涉及的阶分量。只需估计 $\eta\bar c$。在 $p\equiv1\bmod n$ 时，按根分母求和后的两个因子为
$\sum_{u\mid(a,(p-1)/h_p)}\mu(a/u)u$ 及另一轴相应的和，各自绝对值至多 $\varphi(a),\varphi(b)$。其余好素数项为零。故由 (2329) 证明中的进程和，除以 $\bar d$ 后至多 $2\eta(3Ln^{-1/4}+576L/U^5)<1200\eta L/U^5$。
2. 对全部 $p\mid30n$ 及全部高幂，真系数所乘 $\eta$ 部分按 THINBAND §5.2 的 5 给 $10\eta(3U)^4$。改动差在每个 $u\mid a,v\mid b$ 上以本次的 $n$ 和 $W_i$ 算，除以各自次数后小于 $\eta$。具体地，$n\le X^4$ 时 (2786) 排除了所有早窗改变，因为对应晚窗的指定因子整除 $n$，这里不要求它也整除 $uv$。本窗发生幂次变化需改变 $uv$ 中的指定因子，按该节至多 8 个，每个涉及少于 $2X^{.113}$ 颗，各自的高幂和至多 $4V X^{-.86}$。$n>X^4$ 时，任何有差的好处都须 $n\mid p^j-1$，按该节的 $2X^{.559}$ 颗和每颗 $4Vn^{-1/2}$ 即得。故两部分合计至多 $11\eta(3U)^4$。
3. 对 $k=p\le4X,\ p\nmid30n$，只在 $n\le4X$ 有项。对 $u\mid a,v\mid b$ 若 $i(u,v)=i$，按 [THINBAND §5.3](THINBAND.md)，这整个部分除以该域次数后至多 $\eta X^{-.0003}(1+D(s))$。若没有本窗指定因子，则本窗改动不动此域的系数。早窗位置均小于 $n$。剩下 $\eta$ 倍真一次项，按 $p=1+jn$ 求和，除以该域次数后至多 $16\eta V X^{.055}$。但此时 $d_{n,u,v}/d_{n,a,b}\le X^{-.445}$。为在反演中用这个因子，注意对被删的本窗素数幂，若幂次大于一则 Möbius 系数为零。因 $n\le4X$，$ab$ 中本窗**不同**素数至多两个。对每个这样的素数 $\ell$，在至少一条轴上必须取被除以 $\ell$ 的项，该轴的局部绝对权相对于两项之和至多 $1/\ell$。故这两种情形在根分母反演后除以 $\bar d$ 的合计至多
$$
       (3U)^4\eta\{X^{-.0003}(1+D(s))+16V X^{-.39}\}.
$$
4. 对 (2831) 非零时，$n\le4X,\ X=X_1$，$d_{n,u',v'}/d_{n,u,v}\le X^{-.445}$，对双撇域也成立。全部好素数的一次项除以各自次数后在未乘 2 前至多 $8V X^{.055}$，坏处与高幂合计至多 5。于是 $\bar J$ 的贡献至多 $(3U)^4\cdot4X^{-.445}(8V X^{.055}+5)$。这里仅用 $\eta_0\le1$，并未把它缩小成 $\eta_1$。

由 $U^{40}<L$ 和 $U>2^{100}$，第二项小于 $\eta L/U^5$。在后两项出现时有 $U\le V$ 且 $V^{10000}<X^{.00001}$，合计小于 $\eta X^{-.0002}(1+D(s))$。得到 (2833)。

## 4. 圆分反演与同时取整

对 $y=(n,a,b)$ 令 $D_y^*=\mathscr M\bar d_y$（此处为次数，不是 $D_p$）。仍固定 $i=i(a,b)\ne\bot$。由 [EVENSPECTRUM (2328)](EVENSPECTRUM.md) 和 (2820)，
$$
  D_y^*\ge\frac{\varphi(a)\varphi(b)n}{72U^2}
      \ge\frac{ab n}{648U^4},\qquad
 (\mathscr M\bar A)_y\ge D_y^*(L/4-2),\qquad
 (\mathscr M\bar\mu)_y=\mu_y^*\ge0 .
$$
反演 (2833) 时 $i,\eta$ 不变，次数之和至多 $\varphi(a)\varphi(b)n$，因 $\sum_{m\mid n}\varphi(m)=n$。$L/U^5$ 随 $L$ 递增，故第一个误差除以 $D_y^*$ 后至多 $72\cdot2048\eta L/U^3<.001\eta L$。第二个误差只在 $m\le4X$ 有贡献。若 $n\le X^8$ 则系数至多 $72U^2\eta X^{-.0002}<.001\eta$，否则只取 $m<\sqrt n$，次数之和多得因子 $\tau(n)/\sqrt n$，用 $\tau(n)\le96n^{1/4}$ 可得同一上界。由 THINBAND §5.4 的 $P(s)\ge D(s)/2-6$，
$$
          \Lambda_y^*:=(\mathscr M\bar\Lambda)_y
                \ge(1-\eta)\mu_y^*+\frac{\eta D_y^* L}{32}\,ds.       \tag{2834}
$$
这是因为 $L/4-8-.001L>.24L>2\pi L/32$。未影响的 $y$ 则恰为真 $\mu_y^*$。

**取整。** 按 $n$、再按 $a,b$ 递增。记 $z\le y$ 表示三坐标各自整除，$z<y$ 再排除全相等。在未受影响的层直接取 $\sigma_y=\mu_y^*$，误差 $\mathcal E_y=0$。在受影响的层，令 $d_y'=\varphi([a,b])$，并取 [ATOMROUND (2776)](ATOMROUND.md) 的平顶核 $K_B$。设
$$
   T_y=K_{B_i}*\sum_{z<y}\mathcal E_z,\quad
   \rho_y=\Lambda_y^*-(\mathscr M\bar T)_y\,ds,\quad
   \mathcal E_y=\sigma_y-\rho_y .                                   \tag{2835}
$$
未受影响的 $T_y=0$。已取层的区间误差为 $\le3d_z'$。在 $y$ 以下，$d_z'\le ab$，所有受影响的测试上端 $\le2.3L$。用有界原函数作分部积分，$\|K_B'\|_1\le20B$，每个 $T$ 所加层数和两次反演的项数都至多 $\tau(n)^3$，故
$$
 \|(\mathscr M\bar T)_y\|_\infty
       \le138\,ab L\tau(n)^6<\eta D_y^*L/1000 .
$$
确实 $\tau(n)\le n^{1/128}$。对小于 $2^{256}$ 的素因子用 $h+1\le512\cdot2^{h/256}$（前 511 项直接比较，之后比较相邻比），其余用 $h+1\le2^h$。乘开后 $2^{9\cdot2^{256}}<n^{1/256}$。最后用 $138\cdot648\cdot1000\,U^4<n^{.001}$ 和 $.445(1-6/128-.001)-.388>.035$。

所以 $\rho_y\ge\eta D_y^*L\,ds/40$，且 $\eta D_y^* L/40>10d_y' B_i$，由同一比较。真谱的 $(1+|s|)^{-4}$ 加权积分有限，见 [BANDMASS (2781)](BANDMASS.md) 对真域取 $T=1$。其余部分是有限三角和、至多对数增长的 Gamma 项和有界函数。对 $\rho_y/d_y'$ 用 (2774)–(2775) 后乘回 $d_y'$，得到对称正整数重数的 $\sigma_y$，每重数为 $d_y'$ 的倍数，区间误差不超过 $3d_y'$，且当前频带上误差为零。

将 $\sigma_y$ 按 (2828) 求和。由于 $u\mid n$、$v\mid n$，先对固定 $a,b$ 求和至 $m=n$，再对 $a,b$ 求和，恰好反演回 $\Lambda_x-T_x ds$。余下的误差之和中本层在当前支撑上为零，早层由 $T_x$ 消去。确实 $h$ 与 $h'$ 绝对可积，早层误差的区间原函数有界，对其分部积分，$K_{B_i}*h'=h'$，见 THINBAND §6。故 (2785) 对每个所要求的 $x$ 成立。未受影响的下集完全是真谱。受影响的高度权界直接用 BANDMASS (2781)，因 $B_i>100001$，系数与重数均非负。所有共同层均由 (2820) 或上述取整给出重数与整除性，证明 (2828)。

## 5. 逐行检验和限制

(2783) 用的是 THINBAND 的同一批面板和局部值，未动其中任何一颗。新增的补充改变仍在面板外。按 [EVENSPECTRUM §5](EVENSPECTRUM.md)，为用 [FLATHEIGHT (2312)–(2323)](FLATHEIGHT.md)，先核 (2314) 逐个高幂。$p\mid30m$ 时用真式。否则 $p^s=1+mj$ 保证 $p\nmid mj$，按同一处底数处理全部幂次，$d'\mid\operatorname{rad}m$ 下的附加条件仍恰是 $d'\mid j$。因此 (2314) 成立。该文涉及的 $x=m+1$、$b=\lceil\lg x\rceil$ 与 $n$ 为 $md'$ 的规范模数。若有新层，支撑右端
$$
        \log x+2b/3<2\log n<B_i,\qquad 32b\le\sqrt n .
$$
故对 $T=32k,\ 1\le k\le b$ 用上段的 $4L$ 高度权界，比 EVENSPECTRUM §4.1 的 $5L$ 还小。于是其 §5 的 $(10/6)\cdot.026<1$ 仍适用，未动域用第一族对应的真 GRH，得到表上的 (2312)。在新面板中 $D>300001$。补充位置两阶都只变成倍数，不破坏原来的小阶排除。故 (2292) 的非负真位版本包住 (2783) 的面板平方价。按 (2323) 的 $\eta=2^{-74}$ 转换至有重构误差的高度 32 表，得到 (2829)。

这说明即便在分轴的所有根分母间加入 (2820) 所保证的非负性和重数条件，仍不能单凭这些支撑、次数、真判别式、真无关域、相容重数和 (2231) 排除这个例子。限制同 THINBAND §7，在 $n=\ell$ 处的有限改动不可能使改后 Euler 乘积的开带零点发生变化，而 (2785) 在同一处已经要求点列变化。

## 6. 核验

查 [EVENSPECTRUM §§2–5](EVENSPECTRUM.md)、[ATOMROUND](ATOMROUND.md)、[THINBAND §§4–7](THINBAND.md) 和 [RAYTRACE](RAYTRACE.md)。这里用 (2820) 保留原子，分母同时反演，额外处理 (2831)。无外部未核实定理作为依据。

~~~sh
set -euo pipefail
for k in raytrace thinband jointband;do
  python3 -I -B -S "code/$k.py" | cmp - "code/receipts/$k.txt"
done
~~~

小参数以 3、5 为指定素数，按相同偏序，取非乘性的整数值检验两段差分和 (2831) 的还原。1955 个三元组中 1796 个受影响，累计 93218 次子层，851 个跨区间差额非零。另核 6400 条 Ramanujan 界与所有指数余量。不以小素数表替代 (2783) 的存在性证明。
