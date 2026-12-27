# 从近平衡指标到同阶同方向的重数

## 1. 剩下哪些零型（P-GRH-122 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [BLEND (336)](BLEND.md) 和 [ANGLEMEAN (486)–(488)](ANGLEMEAN.md) 的同一历史和原 schedule C 中再加一笔。对固定 parity，只处理**零目标**。下文 $p$ 总是惰性素数，
$$
 X=2^j,\quad X<p\le2X,\quad V=\log X,\quad L=\lceil\lg j\rceil,\quad
 M=(p-1)/2,\quad D=[\operatorname{ord}_p9,\operatorname{ord}_p25],\quad C=M/D,
 \quad q=P^+(D),\quad Q_D=q^{v_q(D)},\quad r=D/Q_D.
$$
$\lg$ 表示二进对数，$\tau$ 表示约数个数。对 $e\mid r$ 取 [SPREAD §1](SPREAD.md) 的原始方向 $\theta_p(e)$，$\theta_p(1)$ 只有一个值。$P_p$ 表示 ANGLEMEAN §1 在同一历史下本轮用 Haar 的单颗零型比例的期望。

### 1.1 逐颗可判定的版本

取整数 $j\ge2^{20},\ 6\le A\le j,\ 1\le b\le j$，置
$$
 \begin{gathered}
   U=2^b,\qquad k_A=2A^2+56\cdot2^A,\qquad N=A(k_A+16L),\\
   T=2^{2N+14+18L},\qquad W=T^3 2^{24L},\qquad
   Q=2^{5j/(6N)},\qquad F=\frac{\sqrt X}{U^3 W}.
 \end{gathered}
$$
要求
$$
 \boxed{\quad Q\ge W,\qquad
   U^3 (X/U)^{1/A} j^2\le\sqrt X .\quad}                       \tag{498}
$$
以 $\mathcal B$ 表示本窗满足下式的所有标签：
$$
             \exists u\mid C,\qquad U/2\le u<U,\qquad C\le j^2 u^2 .
                                                                        \tag{499}
$$
只数本窗本组。对 $p\in\mathcal B,\ e\mid r$ 定义
$$
 m_p(e)=\#\{t\in\mathcal B:D_t=D_p,\ \theta_t(e)=\theta_p(e)\}.
$$
凡满足下列三者中**任一**条件的 $p\in\mathcal B$，允许在 (336) 中将其零型置 0：
$$
 \boxed{\quad q\le Q\qquad\text{或}\qquad \tau(D)>T
       \qquad\text{或}\qquad
       \forall e\mid r,\ e>F,\quad m_p(e)\le Q_D/W .\quad}          \tag{500}
$$
取全部可用的 $(j,A,b)$ 的并集。它们对首次超支检验向量的内积合计小于 $2^{-110}$，不改变四种 $t_c$。可将 $\mathcal B$ 先限于真实待付的零型候选，再计重数。还允许指定某个子集，只在子集内要求第三个条件并删除该子集。没有声称能在每次删掉一个不合格项以后免费忽略该项的费用。

因此未付者在**每个**适用组中都有以下必要条件：
$$
 \begin{gathered}
   q>Q,\quad \tau(D)\le T,\qquad
   \exists e\mid r,\quad
   e>F,\quad m_p(e)>Q_D/W .                                       \tag{501}
 \end{gathered}
$$
这里特别保留了 $Q_D$ 的幂次。尽管 (336) 涉及**不同** $D,D'$ 在同一模数的交叉，(501) 只要求检查完全相同的 $D$。它不是对方向均匀的假设。§4 给出幂次范围。所有大小条件和重数检验都只需素数、阶、投影以及代数数比较。

### 1.2 零点使用范围

只在 (502) 的证明和 §3.1 使用 [SPLIT (3)](SPLIT.md) 的两个 $(uw,u,u)$ 域及 $(u,u,u)$、$(uqe,u,u)$ 域，分别为 $w\mid M/u$ 和 $e\mid r$ 的相应奇数；均指本篇开头真实的两族 Dedekind zeta 函数。与 (491) 联用时另取 ANGLEMEAN §§1、6.1 明列的那些域。没有对多颗标签的方向独立性作零点假设。

## 2. 小 top 或约数多时的一次估计

### 2.1 截点迟到

固定 $u$ 满足 (499) 中的区间条件，暂时只筛 $u\mid C$。写
$$
 H=\log(X/u),\quad Y=\exp(H/A),\quad
 Z=\exp(H/N),\qquad E=\prod_{\ell\le Z}\ell^{v_\ell(M/u)} .
$$
因为 $3>1/A$，(498) 对 $u$ 同样成立，且 $U\le X^{1/6}$。有 $Z\ge Q\ge W$ 和
$$
 H\ge N\log W\ge 4N^2\ge\max(2A^2,2(A+1)(A+2)N/A).
$$
对任意奇数 $w\le Y$，条件 $u\mid C,\ uw\mid M$ 的人数至多
$$
             \frac{2X}{V u^2\varphi(u)\varphi(w)} .
$$
确实对 $m=uw$ 用本篇开头两个 $(m,u,u)$ 域的 (3)，$d=\varphi(m)u^2\le u^3Y\le \sqrt X/j^2$。在 (504) 前的计数中 $15\sqrt X\le X/(Vd)$，再用 $\varphi(uw)\ge\varphi(u)\varphi(w)$。这一处只筛整除，未同时指定小素数的方向，所以只花 $Y$ 而非 (478) 中的 $Y^2 y_0^2$。这里容许损失固定次幂的 $\log X$。

要证对固定见证 $u$ 及 (499) 的标签有
$$
       \sum_{q\le Q\ \mathrm{or}\ \tau(D)>T} I(r)
                    \le \frac{2j^{-12}X}{V u^2\varphi(u)}.         \tag{502}
$$
如 $E>Y$，照 [ANGLEMEAN (479)](ANGLEMEAN.md) 选第一个 $h>N$，使 $M/u$ 的完整 $y=\exp(H/h)$-smooth 部不超过 $Y$。写 $z=\exp(H/(h-1))$。从该部起继续乘入 $y<\ell\le z$ 的因子直至首次过 $Y$ 的前一步，得到
$Y/z<w\le Y,\ P^+(w)\le z,\ w\mid M/u$。因 $D\mid M/u$，其余大素数有至多 $h$ 个，有
$$
   I(r)\le \tau(w) R_h,\qquad
   R_h=\min(2^h,2^{2^{A+2}} \exp(H/(A+2))) .
$$
其中第二项是对 $>2^{A+2}$ 的每个因子用 $\ell^{1/(A+2)}$ 代替 2。于是可按 $h,w$ 使用上述整除计数。

令 $B_*(w)=\prod_{\ell\mid w}(1+5/\ell)\ge w/\varphi(w)$，
$s=\min((A+1)\log 2/\log z,A/(A+1))$。由 ANGLEMEAN (485) 得
$$
 \sum_{P^+(w)\le z}\frac{\tau(w)}{\varphi(w)}w^s
    \le\left(\sum_{P^+(w)\le z}\frac{B_*(w)}{w^{1-s}}\right)^2
    \le (2^{24\cdot2^A}2\log z)^2.
$$
两和只计正奇数并包括 1。第一步用 $B_*(ab)\le B_*(a)B_*(b)$。对 $w>Y/z$ 提出 $(z/Y)^s$，$\log z\le H\le j$。依 $s$ 的两支分别求和，(502) 在提出 $X/(V u^2\varphi(u))$ 后，这部分的系数至多
$$
  8j^2\,2^{A+1+48\cdot2^A}
  \left(4A\cdot2^{-N/A}
      + 2^{4\cdot2^A}2H\exp\left(-\frac{H}{(A+1)(A+2)}\right)\right)
 \le j^2 2^{k_A-N/A}\le j^{-14}.
$$
确实 $z^s\le2^{A+1}$。第一支 $R_hY^{-s}\le 2^{1-(h-1)/A}$，求几何尾。第二支 $z\ge3$，合计至多 $2H$ 个 $h$，置 $d=(A+1)(A+2)$，则 $2H e^{-H/(2d)}\le2d$，另半指数至多 $2^{-N/A}$。最后用
$8(4A+2d)\le 2^{2A^2-A-1+4\cdot 2^A}$，$A\ge6$ 时由 $4A+2d\le5A^2$ 即可。

### 2.2 到达截点但小因子有太多约数

若 $E\le Y$，直接取 $w=E$。$M/u$ 的其余部分有至多 $N$ 个带重数的素因子，所以 $I(r)\le\tau(D)\le 2^N\tau(w)$。当 $\tau(D)>T$ 时必有 $\tau(w)>T/2^N$。用 (485) 中 $s=0$ 的较小常数和 $(a+1)^2\le\binom{a+3}{3}$，有
$$
 \sum_{P^+(w)\le Z}\frac{\tau(w)^2}{\varphi(w)}
    \le\left(\sum_{P^+(w)\le Z}\frac{B_*(w)}{w}\right)^4
    \le (8\log Z)^4 .
$$
这用的是分成四个有序因子的方式数。再用 §2.1 的整除计数，同一系数至多
$$
                   2\cdot 2^{2N}(8\log Z)^4/T\le j^{-14}.
$$
此外 $D> X^{2/3}/(2j^2)>X^{1/6}\ge Y$ 对 (499) 成立，故 $q\le Q$ 时 $D\mid E$，必已在 §2.1 计入。这就证明 (502)。

由 (488) 证明中的 $\sum_{v\le t}v/\varphi(v)\le e^1 t$，分部求和得
$\sum_{u\le U}1/\varphi(u)\le e^1(1+\log U)\le V$。用 D-CRIT (4) 的 $P_p\le I(r)/D$ 及 $1/D<2j^2u^2/X$，对全部见证求和后乘 $5\kappa_q\le20/3$，本组前两个条件在实际检验向量上的内积不超过 $27j^{-10}$。这里乘 5 用的是 [BLEND §2](BLEND.md) 的停时整轮检验向量。

## 3. 不同阶的交叉

只考虑本组 $q>Q,\ \tau(D)\le T$ 且满足第三个条件的某个子集 $\mathcal P$。可以在 $\mathcal P$ 内计 $m_p(e)$。令 $a_p=I(r_p)/D_p\le T/D_p$。记 $\mathcal N_{\rm sum}(\mathcal P)$ 为每轮使用**单颗比例之和**所得的范数，先前历史不变。用 [SPREAD §1.2](SPREAD.md) 的纯零零项（包括分母 1），取 $j(e)=\sum_{d\mid e}\mu(e/d)d/I(d)$，有
$$
 \begin{split}
 \mathcal N_{\rm sum}(\mathcal P)^2
    &\le\sum_{p\in\mathcal P}\kappa_{q_p}a_p
        \sum_{e\mid r_p} j(e)\,S_p(e),\\
 S_p(e)&=\sum_{\substack{t\in\mathcal P,\ q_t=q_p,\ e\mid r_t\\
                              \theta_t(e)=\theta_p(e)}}a_t .
 \end{split}                                                       \tag{503}
$$
局部 $0\le j(\ell^i)\le\ell^i$，故 $0\le j(e)\le e$。同方向是在共同投影上检验，不要求整个低位模数相同。

### 3.1 小分母不查方向

任给见证 $u$ 和同一 $q,e$，必有 $u q e\mid M_t$ 及 $u\mid C_t$，即使 $u$ 与 $qe$ 有公因子也一样。对 $m=u q e$ 或 $m=u$ 使用 (3) 中真实的两个 $(m,u,u)$ 域的 GRH。若 $m>X$ 则无候选，否则 $d=\varphi(m)u^2\le X^3$。除以 $V$ 后，计数至多
$$
               \frac{X}{V\varphi(m)u^2}+15\sqrt X .
$$
这是由 $.725X+1/2\le X$ 和 $4.5\log(60X^3)\le15 V$ 得到。按见证求和，用 $\varphi(uqe)\ge\varphi(u)\varphi(qe)$，$\sum_{u<U}u^2\le U^3$ 及 §2.2，有
$$
 \sum_{t\in\mathcal P}a_t
       \le j^2T(2+30U^3/\sqrt X)\le3j^2T,\qquad
 S_p(e)\le j^2T\left(\frac{2}{\varphi(qe)}
                                +\frac{30U^3}{\sqrt X}\right).      \tag{504}
$$
在 $e\le F$ 时，$qe/\varphi(qe)\le 2V$ 用 ANGLEMEAN §4.1 的奇素数积上界。因为 $q>Q\ge W$，
$$
                 e\,S_p(e)\le j^2T(4V+30)/W\le 5j^3T/W .
$$

### 3.2 大分母只核同一阶

现在 $e>F$。对 (503) 中的每个 $D'$，若有一颗命中，选其中一颗作该阶的代表。此代表也满足第三个条件，故该阶最多有 $q^{v_q(D')}/W$ 颗命中。按 $D'=q^a e n$ 展开，$a\le j$，于是
$$
  e S_p(e)\le e\sum_{a=1}^{j}\sum_{n\le X/(e q^a)}
                   \frac{q^a}{W}\,\frac{T}{q^a e n}
      \le \frac{j(1+V)T}{W}\le \frac{2j^2 T}{W} .                 \tag{505}
$$
原来 $n$ 不含 $q$，扩大非负和后允许所有 $n$。此处保留同一 $D'$ 中的全 top 幂，跨阶之间只用调和和。小分母中不这样做，因为在小分母上众多标签天然会同向。

### 3.3 合计

(503) 内每颗有至多 $T$ 个约数。由 (504)–(505) 得
$$
     \mathcal N_{\rm sum}(\mathcal P)^2
       \le (4/3)\,3j^2 T\cdot T\cdot5j^3T/W
       \le20j^{-19}.                                               \tag{506}
$$
内积至多 $5j^{-9}$。对每颗实际零型只需指定一组以及一种付款，先前分布仍在同一面板上取值。若只须在一份指定子集中验重数，则先一次选定该子集，不把其补集无条件加入。每窗至多 $j^2$ 个组，加上 §2 的内积费用，全部增加项小于
$$
    \sum_{j\ge2^{20}} j^2 (27j^{-10}+5j^{-9})
     \le 6\sum_{j\ge2^{20}} j^{-7}
     \le (2^{20}-1)^{-6}<2^{-110}.
$$
(336) 的原预算连同已列 (463)、(464)、(473)、(486)–(488) 合计上界 $.199993354954742$，加这笔后可写成 $.199993354954743$。没有将新付款免费加到其它充分条件中。

## 4. 大小和意义

令 $\sigma=1/A$，$d_A=(1/2-\sigma)/(3-\sigma)$。在 (498) 的第一条成立时，(498) 的第二条有如下便于计算的充分条件：
$$
              (3-\sigma)b+\sigma j+2L\le j/2 .                    \tag{507}
$$
对于固定 $A$，$N$ 为 $L$ 的一次式，$\lg W=6N+42+78L$。因此 $W$ 只是 $j$ 的一个显式多项式上界以内的数，而 $Q$ 终将超过其任意固定幂。这不需要任何小量的非显式阈值。指定比值 $h\ge1$，要 $Q\ge W^h$ 只需 $5j\ge 6h N(6N+42+78L)$。

例如 $C=uv,\ u\ge v$，$u$ 取较大因子，$b=1+\lfloor\lg u\rfloor$，则 (499) 自动成立。若 $u/v\le2$，$C\le X^c$，则 $b\le cj/2+3/2$。当
$$
 \left(\tfrac12-\sigma-\tfrac{3-\sigma}{2}c\right)j
                       \ge 2L+5,                                 \tag{508}
$$
可用 (507)。两颗因子不必为素数。此时 $U^3\le 16\sqrt2\,C^{3/2}$，所以 (501) 中的模数满足
$$
              e>\frac{\sqrt X}{16\sqrt2\, C^{3/2} W}.
$$
特别是 (499) 不限制任一颗真阶等于 $D$。当 (498) 成立时总有 $F\ge X^{4/(5A)}$，因为 $U^3\le \sqrt X X^{-5\sigma/6}/j^2$，$W\le Q$，$N\ge25A$。

下表要求 $j\ge2^s$。给出 (508) 中允许的 $c$ 上端（向下六位），同时要求 $Q\ge W^h$。因此 $h>1$ 时 (501) 的重数必大于 $Q_D^{1-1/h}$。在 [收据](code/receipts/align.txt) 中逐格列了 $A$，缺项为 0。对 $j=2^s$ 用 $L=s+1$ 放宽，并以 $1+\lg j$ 代 $L$。因两个正系数一次式的乘积除以 $j$ 在 $\lg j\ge36$ 时下降，(498) 的第一条会一直成立。(508) 的右端与 $j$ 的比也下降。表内 (508) 蕴涵 (507) 的舍入方向取 $b\le cj/2+3/2$，没有减去最接近整数的误差。

|$s$|$h=1$|$h=4$|$h=64$|$h=1024$|
|---:|---:|---:|---:|---:|
|40|.269230|.260869|.235294|—|
|44|.281249|.275862|.260869|.235294|
|48|.289473|.285714|.275862|.260869|
|56|.297872|.295454|.289473|.285714|
|64|.305084|.303571|.299999|.295454|
|72|.309859|.308823|.306451|.303571|
|80|.312499|.312499|.310810|.308823|
|96|.317307|.316831|.315789|.314606|
|128|.322368|.322147|.321678|.321167|
|224|.327645|.327586|.327464|.327338|
|512|.331015|.331005|.330985|.330965|
|1024|.332210|.332207|.332203|.332198|

**同 (491) 的结合。** $j\ge2^{64}$，$C\le X^{.296329}$，未付零型若走 (491) 的 I，写最靠近平方根的两个因子为 $v\le u$。取 ANGLEMEAN (489) 的下限参数 64，于是 $\lambda<.000458$，$u^2=C(u/v)<C X^\lambda<X^{.299999}$。故不必假定 $u/v\le2$，本篇 $h=64,\ A=17$ 处的 (507) 仍成立。必有
$$
      e\mid r,\quad e>X^{.047},\qquad
                m_p(e)>Q_D^{63/64}.                              \tag{509}
$$
在这个例子里，$T,W,Q$ 用本篇的 $A=17$，与 (489) 用的 48 不同。又 $D_t=D$ 及同窗给出 $C_t<2C$，奇正数不到 $2C$ 的至多 $C$ 个，故 $Q_D^{63/64}<C$。分支 II 仍要求较大的互补因子是一颗素数。没有排除分支 II。

(500) 中只须验 $e>F$ 且 $e/P^-(e)\le F$ 的约数，因为每个 $e>F$ 有这样的因子 $e_0$，同向模 $e$ 蕴涵同向模 $e_0$。故 (509) 也可要求 $e/P^-(e)\le F$。同阶重数须在**组内全表**上取，或使用 §1.1 允许的子集版本。在 $j\ge2^{64}$ 的例子里，若 (509) 用全组给出，就不能另行声称相合的每颗也都未付。

## 5. 自检

~~~sh
python3 -I -B -S code/align.py | cmp - code/receipts/align.txt
# 重建同阶重复表。按 RARE §3 先准备 0 至 255 块
bash code/rare.sh 0 256
python3 -I -B -S code/alignsample.py .work/rare0_256.pack | cmp - code/receipts/aligndups.csv
~~~

使用真分数核 18 行 (498)、(508) 的端点及 (509) 的衔接。用 8999 个奇数缩小测试 (502) 中的截点，33243 个迟到实例中有 11005 个截在同一素数幂中间。取 $r=1,3,5,7,9,15,21,25,27,35$ 的全部原始方向，用解的实际低位投影逐对求交，40401 个有序对中 34040 对模数不同。逐对核对 (503) 的 $j(e)$ 和方向条件。

[RARE §1](RARE.md) 在 $10^7<p\le2^{39}$、$C>32$ 的 3242249 颗中有 1546 个重复的 $D$，3093 个标号。重新读压缩文件以 $D,C$ 排序得到上述全部重复表。对这 3093 个标号重新用 fibrekit 核 $h,g$，用 RARE §2 的程序逐对计算共同方向的最大模数 $m$。1548 个同阶异素数无序对中有 712 对同窗，其中 35 对的两个 $C$ 各自都有相差不超过两倍的两因子分解。以下按 $m>F_0$ 计数，右四列要求同一 parity 下均有零线，列间可重叠。「两颗均近平衡」不另限 parity。共用 7614 个最小约数测试，与取全体约数一致。

|$F_0$|同窗|两颗均近平衡|00|01|10|11|
|---:|---:|---:|---:|---:|---:|---:|
|1|139|6|0|20|114|52|
|3|71|5|0|7|46|28|
|9|26|2|0|5|15|10|
|31|6|0|0|0|3|3|
|127|0|0|0|0|0|0|

最大值 69 的实例为 $p=142790909431,\ t=208694406091$，共同 $D=1098391611=69\cdot15918719$，指标分别为 65、95。两颗均有 $h=D/3,\ g=D$，均在 10、11 有零线，且 $9^{D/69}=25^{33D/69}$ 在两颗上都成立，模 69 的右侧倍数只有 33。这是完整低位同向。上表没有使用 (498) 的真门槛，不能用来界定远窗的重数。

[BLEND (338)](BLEND.md) 和 [THRESHOLD (416)](THRESHOLD.md) 的局部表仍不受影响，相关改动处 $C>X^{.99}$，而 (498)–(499) 限制 $C\le j^2 X^{1/3}$。这里 (502) 和 (504) 使用的计数只在真实素数上作为付款依据。
