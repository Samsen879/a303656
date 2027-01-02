# 零型在 $1/4$ 附近的两个分支

## 1. 结论（P-GRH-120 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、原 schedule C、任意一个固定 parity、同一个新旧历史、每颗固定目标。按 [FIVEFACTORS §1](FIVEFACTORS.md) 的记号 $j\ge2^{15},\ X=2^j,\ V=\log X,\ X<p<2X$，仅计 $p\equiv3\bmod4$ 的素数，$D>300001$。令 $L=\lfloor\log_2 j\rfloor,\ \lambda(a)=\log_X a$。这里只看**零型**，因此用 $c=\lambda(C)$ 代替先前统一的 $x$，且 (904) 的常数可缩小。置
$$
       \beta=\frac{c+e_*}{1-s_*},\qquad
       \Delta_j=\frac{2^{16}(L+1)}j,\qquad
       w_j=\frac{2^{-983700}}{(L+1)^2}.                            \tag{908}
$$
$s_*,e_*$ 为 [ALLOWANCE (216)](ALLOWANCE.md) 的同一有理数。设执行 (336) 的基本删除，包含 (286)。增加下列两项，沿用 [FRONT §3.2](FRONT.md) 中 (486)–(488) 的同一笔 .00000141。记 $P^+(n)$ 为最大素因子。

1. 若 $\beta\le.27$，未付者必有 $c+\beta>1/2$，且只有以下两个分支。下表各 $a,\ell,\ell_i$ 中，只有 $\ell,\ell_i$ 要求为素数，余因子 $a$ 为正整数。$q=P^+(D)$。

|分支|指标的必要形状|其它必要条件|
|---|---|---|
|一颗大素因子|$C=\ell a,\quad \lambda(\ell)>1/2-\beta$|$\lambda(a)<c+\beta-1/2,\quad \lambda(q)<2\beta+\lambda(\ell)-1/2$|
|两颗相近的素因子|$C=\ell_1\ell_2 a,\quad \ell_1>\ell_2,\quad 1/2-3\beta/2<\lambda(\ell_i)<\beta/2-\lambda(a)$|$\lambda(a\ell_1/\ell_2)<\beta-c,\quad \lambda(q)<2\beta-1/4$|

   因此 $P^+(p-1)<X^{3\beta-1/2}$。在第二分支还有 §2 对 $k=AB/C^2$ 的限制。和 [ANGLEMEAN (491)](ANGLEMEAN.md) 比，这里直接说明大素数个数、限制额外的两轴因子，并可对第二分支作新的整体付款。

2. 对上述**第二分支**，下表给出已付范围。各行取并集，均只用于零型。第一行另适用于任何 $X^{.2}<C$ 且有 $u\mid C,\ \sqrt C\le u\le X^{.135}$ 的标签。

|起点|共同指标上界|额外检验内积|
|---|---|---:|
|$j\ge 2^{28}$|$C\le X^{1/4-\Delta_j}$|$<2^{-210}$|
|$j\ge 2^{1000000}$|$C\le X^{1/4+w_j}$|先用第一行，再加 $<2^{-210}$|

   其中第二行越过 $1/4$ 的宽度趋于 0。对 [BALANCED (493)](BALANCED.md) 留出的任意固定正宽度不作结论。在第二行的范围内，**未付的零型只能有一颗大素因子**，且 $C/\ell<X^{.000001}$、$P^+(p-1)<X^{.250001}$。这里既没有覆盖所有零型，也不改动非零型的价格。

### 1.1 第一行的端点

若 $j\ge2^L$，$x\le1/4$ 时 $(x+e_*)/(1-s_*)$ 的上界见第二列；第三列给出已付的第二分支所达范围。只在此表中 $L$ 用作固定下限，(908) 仍用实际值。由 FIVEFACTORS §4 的单调性及 $(L+1)2^{-L}$ 递减，只需在左端比较。

|$L$|$\beta$ 上界|$1/4-\Delta_j$ 下界|
|---:|---:|---:|
|28|.268766254911|.242919921875|
|29|.267639763815|.246337890625|
|30|.266635157835|.248107910156|
|32|.264921481100|.249496459960|
|40|.260500167327|.249997556209|
|48|.258054994990|.249999988591|
|64|.255457168595|.249999999999|

## 2. 指标与阶的必要形状

按 [FIVEFACTORS §1.1](FIVEFACTORS.md)，先用 [EARLY (74)](EARLY.md) 的 $C\le X^{.2}$ 零型付款，对 $(Cd,C,C),(Ad,A,1),(u_1\ell,u_1,\ell)$ 及交换两根的两个域使用 GRH，参数按 (75)–(84)。再用 [POWER (286)](POWER.md) 及 [PRICE (49)](PRICE.md)，仅需 $([u,v],u,v)$ 及交换两根的两个域，$u\mid A,v\mid B$。这一步的 $R(m)=\prod_{\ell^h\Vert m}\ell^{h-1}/h^4$。因零型 $b=G=1$ 且 $j e_*>1$，(904) 仍对新的 $\beta$ 成立，即
$$
   W<X^\beta,\qquad q W <\tfrac32 X^{2\beta-e_*}\le X^{2\beta}.
                                                                    \tag{909}
$$
取每个 $d\mid C$ 的分裂项 $u=v=d$，则
$$
      \lambda(d)\notin[\beta/2,1/2-\beta].                         \tag{910}
$$
因为 $.2<c\le\beta\le.27$，$C$ 在该区间之上。若某颗素因子已在区间之上，只能有一颗；用该素数 $d=\ell$ 时 $W\ge\sqrt X/\ell$，得第一分支。

若都在区间之下，设 $g=1/2-3\beta/2\ge.095$。把所有 $\lambda(\ell)\le g$ 的因子（含重数）相乘为 $a$。从 1 或单个较大因子开始，乘进这些因子不会越过整个禁区，故对其余每个 $\ell_i$ 有
$$
      g<\lambda(\ell_i)<\beta/2-\lambda(a).
$$
至少有两个，否则 $C$ 在区间之下。任意两个的指数和大于 $2g>\beta/2$，由 (910) 必大于 $1/2-\beta$。若有三个，三对相加除以 2 得 $c>3(1/2-\beta)/2>\beta$。因此只有两个。若重复为同一颗 $\ell$，取 $d=\ell^2$，$R(d)=\ell/16$，得
$$
 W\ge\sqrt X/(16\ell)>X^{1/2-\beta/2-4/j}>X^\beta .
$$
故两者互异。取 $u=\ell_1 a$，$u^2<X^\beta$，且 $\lambda(u)<.135<1/6$。于是
$$
    W\ \ge\ \max\big\{u^2,\sqrt X/(\ell_1\ell_2)\big\}
        \ \ge\ X^{1/4},\qquad
          \frac{u^2}C=\frac{a\ell_1}{\ell_2}.                        \tag{911}
$$
这就是第二分支表中的两个界。两行都有 $\beta>1/4$，且 $M=CD$，故 $P^+(p-1)<X^{3\beta-1/2}$。

### 2.1 第二分支对 $k$ 的另一项限制

令 $r=\lambda(u)$（本小节非去 top 部分），$u=\ell_1 a$ 如上。对 $d\mid k$，同 (906) 取 $u d_1,u d_2$ 两个分母，$d=d_1d_2,\ d_1\mid A/C,\ d_2\mid B/C$。得到
$$
      \lambda(d)\notin[\beta-2r,\ 1/2-\beta-r] .
$$
其长度 $1/2-2\beta+r>0$，因为 $r\ge c/2>(1/2-\beta)/2$。故存在 $k=k_0 k_1$，将指数不超过区间长度的素因子连同重数都放入 $k_0$ 后，
$$
   \lambda(k_0)<\beta-2r\le\beta-c,\qquad
   \ell\mid k_1\ \Longrightarrow\ \lambda(\ell)>1/2-\beta-r>g
   \quad(\ell\ \text{素}).                                         \tag{912}
$$
而且 $k_1$ 平方自由并与 $\ell_1\ell_2$ 互素。若其中一颗 $\ell$ 重复，因两轴除以 $C$ 后互素，某轴指标被 $C\ell^2$ 整除，故 $2\lambda(\ell)<(1+\beta)/2-c<3\beta/2$，用的是 (905) 第一式和 $c>1/2-\beta$。取分母 $\ell^2,1$ 或交换，$W$ 的指数至少为
$\min(3\lambda(\ell),1/2-\lambda(\ell))-4/j>\beta$。若 $\ell_i\mid k_1$，则分母可取 $\ell_i^2,\ell_i$ 或交换，同样的下界更强。这里用 $3g\ge.285,\ 1/2-3\beta/4\ge.2975$。以上与 (909) 冲突。若 $\ell_i\mid k_0$ 也不可能，因为 $\beta-c<2\beta-1/2\le.04$。

## 3. 有一个近平方根因子时的条件矩

这里固定同一历史，$P_p$ 如 [ANGLEMEAN §1](ANGLEMEAN.md)，只检验该颗的零型，在原来 $q$ 轮取 Haar。于是
$$
 D P_p\le I(D),\qquad 5\kappa_q P_p
           \le\frac{40}{3X}\,C D P_p .                            \tag{913}
$$
第一式用 D-CRIT (4) 和零线的 Haar 比例不超过 $1/D$。**以下价格都是检验函数不超过 5 的一次内积上界。** 不作为 T 的平方价。

取 $j\ge2^{28}$，本窗 $X^{.2}<C\le X^{1/4-\Delta_j}$ 且有 $u\mid C,\sqrt C\le u\le X^{.135}$，合称 $\mathcal B$。由 [QUARTER §2.1](QUARTER.md) 在 $(C,C,C)$ 两个域的 GRH，每个实际共同指标至多 $4\sqrt X$ 颗。故
$$
 \frac1X\sum_{\mathcal B} C\le4\cdot 2^{-2\cdot 2^{16}(L+1)} .
                                                                    \tag{914}
$$
仅以这个人数估计不能丢掉 $I(D)$。另作**对 $u$ 条件化**的估计。设 $d\mid D$，$d\le X^{1/11}$，则 $ud\mid M$。对 $u\mid C$ 的素数使用 [BANDS (138)](BANDS.md) 证明中的 $(ud,u,u)$ 两域 GRH，得
$$
  \#\{p:u\mid C,\ d\mid D\}\le
               X/(V u^2\varphi(u)\varphi(d)).
$$
这里放宽 (138) 的原集合，只使用 $ud\mid M$ 及两轴指标都被 $u$ 整除的分裂条件。该证明自始就对这些条件用 (3)。次数限制由
$u^3d\le X^{.405+1/11}\le\sqrt X/(60V)$ 保证，$60V<2^6j$。

选 $D$ 最小的 $\lfloor\omega(D)/11\rfloor$ 个不同素因子之积为 $d$，空积为 1。它不超过 $X^{1/11}$，因为这部分素数的对数均值不大于全体不同素因子的对数均值。故
$$
  I(D)^{12/11}\le2^{12}\cdot4096^{\omega(d)} .
$$
按所有可能的 $u,d$ 取和，只在这里允许重复计数，用 $C\le u^2$，得
$$
 \begin{split}
 \frac1X\sum_{\mathcal B} C I(D)^{12/11}
   &\le\frac{2^{12}}{V}
          \sum_{u\le X,\ u\ \text{奇}}\frac1{\varphi(u)}
          \sum_{d\le X,\ d\ \text{平方自由}}\frac{4096^{\omega(d)}}{\varphi(d)}
    \le 2^{12} j^{8193}.                                         \tag{915}
 \end{split}
$$
第一和用 QUARTER §2.1 的 $1.36(1+V/2)<j$。第二和把 $d/\varphi(d)$ 换为 $2^{\omega(d)}$，$8192^{\omega(d)}$ 对平方自由数为 8192 个有序因子的分解数，按每个因子求调和和得 $(1+V)^{8192}\le j^{8192}$。

对以 $C/X$ 为质量的和用 (914)–(915) 及 Hölder 指数 $12,12/11$，则
$$
  \sum_{\mathcal B}5\kappa_qP_p
 \le \tfrac{40}3\big(4\cdot2^{-2\cdot 2^{16}(L+1)}\big)^{1/12}
             (2^{12}j^{8193})^{11/12}<j^{-100}.
$$
从 $2^{28}$ 起按积分总和 $<2^{-210}$。对第二分支，$u=\ell_1a$ 有 $u\ge\sqrt C$ 及 $u\le X^{.135}$，从而得到第一行。

## 4. 用同一历史的方向平均越过 $1/4$

令 $L\ge1000000$。由 $2^{16}(L+1)^3\le2^{L-983700}$ 有 $\Delta_j\le w_j$，故只须再付
$$
                X^{1/4-w_j}\le C\le X^{1/4+w_j} .                 \tag{916}
$$
$L=1000000$ 核上式的整数条件，之后多项式增长率小于 2。$\beta\le.250000250377$，例如用 $w_j<2^{-64}$、(216) 中第一项分母的 $2^L\ge2^{64}$、$T=.693L-.367$ 在左端时 $\log^+T<14$ 及 FIVEFACTORS §4 的单调性。第二分支的 $a<X^{.002}$，$u=\ell_1 a\le X^{.126}$。

对每个固定 $u$ 使用 [ANGLEMEAN (478)](ANGLEMEAN.md)，$A_0=15$，$K=2^{983490}$。设 $H=\log(X/u)$，有 $H\ge450$ 且
$$
 u^3\exp((2/15+1/225)H)V^2\le\sqrt X .
$$
确实最大指数可取 $.378+(2/15+1/225)\cdot.874+128/2^{64}<.5$。这里所涉及的 GRH 是 (482) 对 $m=u w [a',b'],\,v\mid ue'$ 的**两族 $(m,v,v)$**，其中 $e',w,y$ 是 ANGLEMEAN (479) 的整段素数幂、扩充因子和筛界，$a',b'\le y$ 为奇平方自由数。该文 (485) 调用的 EARLY (65) 只用阶乘和有限核验。特别地，(478) 是在同一份历史上计入 $D P_p$，不把此处 $I(D)$ 的均值当作常数。

写 $\ell=\ell_1$，固定 $a$。令
$$
      U=X^{1/8-w_j/2}/\sqrt a,\qquad T=X^{1/8+w_j/2}/\sqrt a .
$$
则 $\ell\ge U\ge X^{.12}$ 且 $C/u^2\le a^{-1}\min(1,T^2/\ell^2)$。由 (913)、(478) 及 $\varphi(\ell a)\ge(\ell-1)\varphi(a)$，本窗所需价格至多
$$
 \frac{40K}{3V}\sum_a\frac1{a\varphi(a)}
     \sum_{\ell\ge U,\ \ell\ \rm prime}
                    \frac{\min(1,T^2/\ell^2)}{\ell-1}.              \tag{917}
$$
外层只计 $a<X^{.002}$，内层在应用 (478) **之后**才延长至无穷。对每个 $(a,\ell)$ 统一取 $C/u^2$ 的上界，因而不再乘可能的 $\ell_2$ 数目。

对 $Z\ge U$，$[Z,2Z)$ 上 $\sum 1/(\ell-1)\le54/V$。由基线 [EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\theta(2Z)\le3.2Z$，有至多 $3.2Z/(.12V)$ 颗，且 $1/(\ell-1)\le 2/Z$。从 $U$ 到 $T$ 取至多 $\lceil jw_j\rceil$ 个二倍段，此后从 $T$ 起的各段乘 $4^{-i}$，得内和不超过 $54(jw_j+3)/V\le80(w_j+3/j)$。外层系数和小于 4，由 $a/\varphi(a)=\sum_{d\mid a}\mu^2(d)/\varphi(d)$ 展开后用 $\zeta(2)<2$ 及 $\varphi(d)\ge1$。因此 (917) 至多 $2^{14}K(w_j+3/j)/j$。按 $2^L\le j<2^{L+1}$ 合并第一项，第二项用积分，得
$$
   2^{14}K\left(\frac{2^{-983700}}{1000000}
                   +\frac6{2^{1000000}}\right)<2^{-210}.            \tag{918}
$$
这证明第二行。结合 §2 也得到 §1 末句两个小数。原 ANGLEMEAN §5 两种付款的未截整上界合计不超过 $1.4/2^{20}+.00000007$，再加 $2^{-209}$ 仍小于 $.00000141$。所有标签只付一次。

## 5. 复核

[zeroforms.py](code/zeroforms.py) 按有理数验证上述起点、分段常数和 (918)，不生成 $2^{1000000}$ 位的素数。另取指数网格分母 100 和 160，按非降因子表枚举、用位集核所有子积的 (910)；共访问 9644 个状态，余下第一、第二分支各 42、23 个，并检验 1354 个可能的额外子积。小网格只检验分支划分，不解释为素数存在性。在 46030 个实际小 top 样本上验证 (915) 的选因子法和 7686 个 $(u,\ell)$ 的 $C/u^2$ 系数上界。大数常数的比较直接按指数差计算。

~~~sh
python3 -I -B -S code/zeroforms.py | cmp - code/receipts/zeroforms.txt
~~~
