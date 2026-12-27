# 未付表的两个指标与非零表示数

## 1. 一次逐颗的平方和检验（P-GRH-126 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [BLEND (336)](BLEND.md) 的原 schedule C 和原 (12)，同一个新旧历史，固定 $c=(c_1,c_2)$，每颗一次指定一个固定目标。只在该充分条件中增加一笔可选扣除，价格小于 $2^{-22}$。以下 $p$ 都是惰性素数，$j\ge2048,\ X=2^j<p\le2X,\ V=\log X$，$D>300001$。写
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,
 \quad D=[h,g],\quad n=(h,g),\quad a_1=M/h,\quad a_2=M/g,
 \quad C=(a_1,a_2)=M/D,\quad q=P^+(D),\quad Q=q^a\Vert D,\quad r=D/Q .
$$
用 [GRH §2](GRH.md) 的 $I,\kappa$，定义
$$
 \begin{split}
 R&=\max_{z\in\mathbb F_p^\times}
   \#\{(x,y)\in 3^{c_1}\langle9\rangle\times5^{c_2}\langle25\rangle:x+y=z\},\\
 B_{0p}&=1,\qquad B_{1p}=\min\{G,(n,r)R^2/n^2\},\\
 J_I(e)&=\sum_{d\mid e}\mu(e/d)d/I(d),\qquad
 T_I(r)=\sum_{e\mid r}J_I(e)/e .
 \end{split}                                                       \tag{541}
$$
这里 $R$ 不表示 [POWER](POWER.md) 中最短关系的长度。$G$ 取 [KERNELPRICE §1](KERNELPRICE.md) 的非零局部上界，也可不取此最小值。$R$ 可用任一逐颗上界代替，或在 $\mathbb F_p$ 上直接枚举，因已取最大而不依赖面板的目标。

每颗选择要移出的类型集合 $S_p\subseteq\{0,1\}$，可以为空。若逐窗满足
$$
 H_j=\sum_{X<p\le 2X}
     a^2\kappa_q I(r)^2 T_I(r)\frac{X}{Q D^2}
                       \max_{i\in S_p}B_{ip}\le j^{-6},             \tag{542}
$$
则可在 (336) 前将这些类型移出。空集取 0。选取必须与其余付款和份额同时存在；以下 §2、§3 的两种自动通过条件可以一起取并。任一有限面板上的选择用整窗上界。

**证明。** 本节不需要 GRH。用 (46) 的记号，先在 Haar 下对 $d\mid r$ 条件化。非零型有
$$
 \int\eta_{p,d}\le R/(hg),\qquad
 \|\eta_{p,d}\|_\infty\le(h,d)(g,d)R/(hg)=d(n,d)R/(hg).
$$
因为固定两个余类后均匀分母分别缩小 $(h,d),(g,d)$，全周期命中数只能减少，乘积恒等式逐素幂成立。故 $\int\eta_{p,d}^2\le d B_{1p}/D^2$，其中 $G$ 支由 [POWER §1.1](POWER.md)。零型同理用直线的均值至多 $1/D$ 和条件上界 $d/D$。固定一窗和 $a$，在同一 $q$ 的一对标签上取 $d=(r,r')$，允许自对。由 [PRICE (46)](PRICE.md) 首步及 Cauchy，该项至多
$$
    \frac{d}{I(d)}\frac{I(r)\sqrt{B_{ip}}}D
                    \frac{I(r')\sqrt{B_{i'p'}}}{D'} .
$$
用 [P209 (W2)](../n-tail-20261213/WEIGHTED.md) 的 $0\le J_I(e)\le e$，$T_I(r)\le\tau(r)$。行和满足
$$
 \sum_{p':q'=q,a'=a}\frac{(r,r')}{I((r,r'))}
 \le\sum_{e\mid r}J_I(e)\frac{X}{Qe}=\frac{X T_I(r)}{Q},
$$
因为 $Qe\mid M'\le X$ 的每个 $M'$ 至多给一颗素数。两端权积按两平方的均值计，即得固定 $a$ 的平方价上界为 (542) 中相应项除以 $a^2$。移出的实际并集由各单颗比例之和控制。对 $a$ 用 $\sum_{a\ge1}a^{-2}<2$，再对窗求和，范数至多
$$
       \sum_{j\ge2048}\sqrt{2H_j}\le
          \frac{\sqrt2}{2\cdot2047^2}<2^{-22}.                     \tag{543}
$$
故 (337) 后可用同一个检验向量支付，不要求给剩余面板重建历史。

## 2. 同时用小的两个指标因子

定义逐颗权
$$
    W=\sum_{u\mid a_1,\ v\mid a_2}
              \min\left(uv,\frac{2^{\lfloor j/2\rfloor}}{32j[u,v]}\right).
$$
以下判据每窗可同时移出，合计给 (542) 左边的贡献至多 $.8j^{-6}$。
$$
    \boxed{\quad a^2\kappa_q I(r)^2 T_I(r) C^2 B_{ip}
                       \le Q W/j^8 .\quad}                         \tag{544}
$$
特别地，非零型可以只检验
$$
          R\le \frac{n\sqrt{Q W}}{a j^4 C I(r)\sqrt{\kappa_q T_I(r)(n,r)}} .
$$
这是 (49) 型权配上实际表示数和完整 top 幂。所有条件均可用有理运算判定。

**证明。** 这里和下节的两域都是篇首两个 Dedekind zeta 函数。固定 $u,v$ 及 $m=[u,v]$，只用 $(m,u,v)$ 的两域。因 $uv\varphi(m)\le X^3$，由 [SPLIT (3)](SPLIT.md) 除以 $V\ge1419$，相应人数至多
$$
      .726X/(Vuv\varphi(m))+14\sqrt X.
$$
对第一项用 $uv$、第二项用截断，按 $m$ 分组。由 [QUARTER §2.1](QUARTER.md) 及 $1/\varphi$ 的次乘性，得
$$
 \begin{split}
 \sum_{p} W
 &\le\left(.726+14V/(32j)\right)\frac XV
           \sum_{m\le X,\ m\ {\rm odd}}\frac{\tau(m^2)}{\varphi(m)}
 \\ &\le 1.04\frac XV [1.36(1+V/2)]^3
          \le .2 X j^2 .                                          \tag{545}
 \end{split}
$$
确实 $m$ 每个 $\ell^k$ 有 $2k+1\le\binom{k+2}2$ 种 lcm 分解，可按三个因子的有序乘积分解扩大。于是 (544) 在 (542) 的最大值处也有效，用 $M\ge X/2$ 即得 $4\sum W/(Xj^8)$。

## 3. 每窗至多 $10X^{.9}$ 个例外之外的必要条件

先按 [BLEND §1](BLEND.md) 三组规则删除。以下全程保留这些删除，也可同时使用 [REPORT §3.2](REPORT.md) 其它已付的类型。由 [ALLOWANCE 第四行](ALLOWANCE.md)，未付标签均满足两指标 $a_i>X^{.1}$。事实上非零型的较小指标 $>X^{.122}$，零型的共同指标 $C>X^{.2}$。定义例外素数集
$$
 \mathcal E_j=\{p:\ a_1,a_2>X^{.1},\
       C>X^{.4}\ \text{或存在 } d\in[X^{.1},X^{.4}]
                          \text{ 整除 }a_1\text{ 或 }a_2\}.          \tag{546}
$$
这里前提 $a_1,a_2>X^{.1}$ 对两种例外都要求。则
$$
                  \#\mathcal E_j\le10 X^{.9}.                      \tag{547}
$$
**这个人数界不支付其中的费用。** 其余未付标签必为非零型，具有下列形状，且在使用本节和 §2 的自动删除后还满足 (549)。
$$
 \begin{gathered}
   a_1=\ell_1 u,\quad a_2=\ell_2 v,\quad
   \ell_1,\ell_2>X^{.4}\ \text{为不同的素数},\quad u,v<X^{.1},
       \quad C=(u,v),\quad x=u/C,\quad y=v/C,\\
   q=\max(\ell_1,\ell_2),\quad t=\min(\ell_1,\ell_2),\quad Q=q,
       \quad M=q t b,\quad b=C n x y<X^{.2},\\
   h=\ell_2 n y,\quad g=\ell_1 n x,\qquad r=t n x y .              \tag{548}
 \end{gathered}
$$
$$
 \boxed{\quad
    R>\sqrt{q n x y}\ \max\left\{\frac{2^{54}}{j^{12}},
                       \frac{1}{j^4 I(r)\sqrt{T_I(r)}}\right\}.
 \quad}                                                           \tag{549}
$$
特别地， $\sqrt{q n x y}\ge(hgxy)^{1/4}$。

**人数和分解。** 对每个奇 $d\in[X^{.1},X^{.4}]$ 分别使用 $(d,d,1)$ 和 $(d,1,d)$ 的两域。每边由 (3) 及 (545) 证明所用 $d/\varphi(d)$ 上界，人数至多
$$
    \frac{.726X}{V d\varphi(d)}
       +\frac{4.5\sqrt X\log(60d^2)}V
       \le .28 X/d^2+3.62\sqrt X .
$$
用 $\sum_{d\ge X^{.1}}d^{-2}\le2X^{-.1}$，两边共 $\le8.36X^{.9}$。若 $C>X^{.4}$，则 $D<X^{.6}$。由 [POWER §1.1](POWER.md) 的混合关系计数，分最短关系长度 $l\le\sqrt D$，至多 $\sum_{l<X^{.3}}48l^2/V\le48 X^{.9}/V$，得 (547)。此计数本身不使用 GRH。

若两个指标中任一个的全部小于 $X^{.1}$ 的素因子（计重数）之积达到 $X^{.1}$，逐个相乘首次达到时即有中等因子。故避开 (546) 时每个指标都有一个大于 $X^{.4}$ 的素因子，且二者不能相等。因 $M\le X$，合计只有这两个大素因子，各一次。再用 $n=M/[a_1,a_2]$ 得 (548)。这也排除了未付零型。此时 $\kappa_q=1,\ (n,r)=n$，且 $uv[u,v]< X^{.4}\le 2^{\lfloor j/2\rfloor}/(32j)$，所以 $W\ge uv$，(544) 已给出 (549) 的第二项。

### 3.1 第一项的总价

只对满足 (548) 且 $R\le 2^{54}\sqrt{q n x y}/j^{12}$ 的非零型付款。对每颗，(542) 左边的贡献至多
$$
       \frac{4\cdot 2^{108}}{X j^{24}}\,uv\,I(r)^2 T_I(r).
$$
记 $\tau_l(w)$ 为有序 $l$ 重乘积表示数。逐素幂有
$$
 I(\ell)^2 T_I(\ell^s)
   =I(\ell)^2(1-1/\ell)+I(\ell)(s-(s-1)/\ell)
      \le4+2s\le\binom{s+5}5\qquad(s\ge1).
$$
由乘性、$t$ 单次以及 $\tau_6$ 的次乘性，$I(r)^2 T_I(r)\le6\tau_6(n)\tau_6(x)\tau_6(y)$。次乘性可在每个素幂上将一个有序分拆按坐标先后截到给定总量，分为两个分拆，原拆分可由相加恢复。

固定 $C,n,x,y$ 后，用 $(b,u,v)$ 的两域。确有 $u,v\mid b$，$uv\varphi(b)\le X^{.4}$。由 (3) 相应人数至多 $2X/(Vuv\varphi(b))$，因 $4.5\log(60 X^{.4})\le X^{.1}$。代入并按 $b=Cnxy$ 合并，总贡献至多
$$
 \frac{48\cdot 2^{108}}{V j^{24}}
       \sum_{b\le X^{.2},\ b\ {\rm odd}}\frac{\tau_{19}(b)}{\varphi(b)}
 \le\frac{48\cdot 2^{108}}{V j^{24}}
       \frac{1.36^{19}(19+V/10)^{19}}{19!}<.068 j^{-6}.             \tag{550}
$$
中间不等式可以直接用体积核实。按 $b$ 的 19 个因子分配 $1/\varphi$，每个奇因子 $w$ 按递增次序占一段长 $1/(1.36\varphi(w))$ 的区间，从 0 开始排。由 QUARTER §2.1，该段右端点至多 $1+(\log w)/2$。各盒内部不相交，且 19 坐标和至多 $19+V/10$。最后一步取 $.693<\log 2<.694,\ j\ge2048$ 即可。此项与 (544) 合计仍小于 $j^{-6}$，故 (549) 确为必要条件，不另收费。

(547) 仅给**计数**的幂次节省。(549) 的阈值随 $j$ 的多项式因子也不能省略。比如 $b=1$ 且 $q,t$ 接近平方根时，所需的表示数上界约为 $X^{1/4}$ 除以一个对数幂，现有非零点态界有 $X^{1/3}$ 量级的项。这里没有断言满足 (548) 的真实素数存在无穷多颗。

## 4. 有限检查及重放

只在已保存的 $10^7<p\le2^{39}$ 全表上检验 (546) 与 (548) 的划分，不把这些窗当作 $j\ge2048$ 的例子。各窗 $X^{.1},X^{.4}$ 的下整用十次、五次幂比较求得。两个端点若是整数则是偶数，绝不等于指标的奇因子。

* 先要求 $a_i>X^{.1}$，再分出 $C>X^{.4}$。对余下两数去掉小于 $X^{.1}$ 的所有素因子，剥去的积一旦越过 $X^{.1}$，必落入中等因子一类。两个余数必须各是大于 $X^{.4}$ 的素数，用整数试除。若有合数余数且所有质因子都超过上端，则因两个指标的公因数至多 $X^{.4}$，$M$ 至少含三个大因子，矛盾。
* 10575634156 颗中，37549415 颗同时超过下端。9 颗 $C>X^{.4}$，其余 37549406 颗都有中等约数，**没有** (548) 形状。[逐窗表](code/receipts/twoindices0_256.csv) 依次给出 $j$、总数、两个下整、双过下端、共同过上端、其余命中中等约数、(548) 人数。例如第 38 窗双过下端 15759316 颗。结果不排除远端出现 (548)。
* 复算小整数的卷积权，$1\le r\le20000$ 的 10000 个奇数均通过 $I(r)^2 T_I(r)\le\tau_6(r)$。用 fibrekit 对 $7\le p\le500$ 的全部惰性素数枚举 $h g$ 个点及每个 $d\mid r$ 上的格数，196 个 parity 面板、88770 个非零及 134 个零型条件二阶矩、55 个同窗同幂配对（含 6 个异素数有序对）通过。[数值收据](code/receipts/twoindices.txt) 还核对 (550) 的有理常数及 9 颗极端标签的真实阶。

用 [BRIDGE §9](BRIDGE.md) 的完整流及 [RARE §1](RARE.md) 的大指标文件，在本目录依次重放。第一次扫描 450.602 墙钟秒、185.055 CPU 秒，峰值 1664 KiB。第二步从大指标文件用另一解码器核对 9 颗的清单，只用第一参数可略过此步。

~~~sh
bash code/twoindices.sh 0 256
cmp .work/twoindices0_256.csv code/receipts/twoindices0_256.csv
python3 -I -B -S code/twoindices.py code/receipts/twoindices0_256.csv .work/rare0_256.pack | cmp - code/receipts/twoindices.txt
~~~
