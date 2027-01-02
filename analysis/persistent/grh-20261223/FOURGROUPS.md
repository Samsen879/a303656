# 五因子平方价和四组分裂计数

## 1. 结论（P-GRH-85 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [FIVEFACTORS §1](FIVEFACTORS.md) 的所有定义和 (336) 的基本删除。取原 schedule C、原 D-CRIT (12)，在同一新旧全体历史中计价。任取固定 parity、每颗一次指定的目标，均可同时使用以下删除。重列记号
$$
 \begin{gathered}
 j\ge2^{15},\quad L=\lfloor\log_2 j\rfloor,\quad X=2^j<p\le2X,\quad
 V=\log X,\quad p\text{ 为惰性素数},\\
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 n=(h,g),\quad D=[h,g]>300001,\quad q=P^+(D),\quad r=D/q^{v_q(D)},\\
 (A,B)=\operatorname{sort}(M/h,M/g),\qquad C=\gcd(A,B),\quad
 k=D/n=AB/C^2,\quad P=AB,\\
 Z=(P^2/M)^{1/3},\qquad Y=\max\{C,\min(A,Z)\},\qquad
 \lambda(t)=\log_X t,\quad x=\lambda(Y),\quad c=\lambda(C),\quad \rho=\lambda(P).
 \end{gathered}
$$
$\beta,b_5,x_5$ 均用逐窗的 (901)，$L$ 不换成固定起点。置 $\Delta_j=2^{13}(L+1)/j$。

**原 (336) 中相应类型可以删到下表所示。** 两行合计额外检验内积小于 $2^{-200}$，由 [FRONT §3.2](FRONT.md) 的 $2^{-90}$ 一项容纳，原额度不变。

|窗号|删除后每颗还须处理的必要条件|
|---|---|
|$2^{15}\le j<2^{128}$|$x>x_5$|
|$j\ge 2^{128}$|$x>1/5-2\Delta_j$|

第二行若 $x\le .20005$，还有以下限制。只能是非零型，存在四对正整数 $u_i\mid A,\ v_i\mid B$，使得
$$
 \boxed{\quad A=\prod_{i=1}^4 u_i,\quad B=\prod_{i=1}^4 v_i,\qquad
 \tfrac12-\tfrac32x-3\Delta_j-\tfrac1{2j}<\lambda(u_i v_i)< x+\Delta_j .\quad}       \tag{919}
$$
对**每个** $w\mid P$ 都有 $\lambda(w)\notin[x+\Delta_j,.202]$。特别地，$x=1/5$ 时四个因子都须在宽度 $4\Delta_j+1/(2j)$ 的区间内。没有假设这四组互素、只有四颗素因子或 $P$ 无平方因子。表中下界在 $j\ge2^{64}$ 可统一取 $.193241773$；在 $j\ge2^{128}$ 比 $1/5$ 少不到 $2^{-106}$，差额还随窗号趋零。未给出大于这些下界的全部费用。

前置 GRH 使用逐项见 [FIVEFACTORS §1.1](FIVEFACTORS.md)。下文的新增 GRH 仅用 [SPLIT (3)](SPLIT.md)，每次均取本节所列两域；三元组在 §3.1、§4.1、§5.2 各自指明。未排序的根次序始终对应 9、25，故分配到排序后的轴时要允许交换。

## 2. 先只看因子

若 $L<128$ 且 $x\le x_5$，直接用 (902)–(903)。这时剩下的素数全部归入下述五因子一类。这里不预先假定这种配置的出现次数很少。

以下设 $L\ge128$ 且 $x\le.20005$。由 (901)、FIVEFACTORS §4 的单调性和本篇末的有理数比较有 $\beta<.202$，$x>.184$。零型已由 $C\le X^{.2}$ 的删除及 [ZEROFRONT §2](ZEROFRONT.md) 处理。具体地，若 $c>.2$，以 (909) 的较小 $\beta$ 取 $d=C$，则 $\min(2c,.5-c)>.202$，矛盾；此推导只需 (904) 在零型的形式。下文对非零型由 (905) 取 $u=w=C$ 得 $2c<\beta$，所以 $Y>C$ 且 $Y=\min(A,Z)$。若 $Y=A$，按 $B$ 的上界；若 $Y=Z$，按精确公式。两种情况均有
$$
 \tfrac12+\tfrac32x-\tfrac1{2j}\ \le\ \rho
     \le \tfrac12+x+\tfrac12\beta<.80105,\qquad Z\le X^{.201}.                \tag{920}
$$

给定任意 $w\mid P$，按素数重数拆成 $u\mid A,v\mid B,\ uv=w$。因为 $[u,v]\le w$，(905) 直接给出
$$
 \lambda(w)\notin[\beta,1/2-\beta]\qquad(w\mid P).                            \tag{921}
$$
每个素因子都在此区间之下。对 $C$ 的因子这是显然的。对 $k$ 的素因子 $\ell$，若在区间之上，$q\ge\ell$，(905) 用 $\ell,1$ 或交换，给 $1/2<2\beta$，矛盾。

令 $G_0=1/2-2\beta>.096$。保留 $P$ 中指数 $\lambda(\ell)>G_0$ 的全部素因子（计重数），称其指数为 $f_i$。其余因子的乘积记为 $v_0$。从任意在 (921) 下方的保留因子子积出发，乘上 $v_0$ 仍在下方，因为每一步长度都不超过被排除区间的长度。至少有一个保留因子，否则与 (920) 冲突。

* 若保留因子数至多四，逐个成组，再把 $v_0$ 添到任一组。
* 若有两项 $f_i+f_t<\beta$，将所有 $f_i<\beta-G_0$ 归为一列，个数记 $s$。两项都在此列，且列中任意两项的和小于 $2(\beta-G_0)\le.212<1/2-\beta$，故小于 $\beta$。余列任一项与首列任一项的和都超过 $\beta$，从而超过 $1/2-\beta$，所以余列各项大于 $1/2-\beta-(\beta-G_0)=2G_0$。若有 $b$ 项在余列，$s+2b\le8$，因为 $9G_0>.864>\rho$。首列两两组对，若有一项剩余则单列，加余列的 $b$ 组，只需 $\lceil s/2\rceil+b\le4$ 组。$v_0$ 仍可添到任一组。
* 余下是至少五项，而且任两项之和都超过 $1/2-\beta$。三对总和超过 $.894$，故恰有五项。$2c<\beta$ 排除共同因子在这五项中出现。如果某颗重复，则其平方整除某一轴指标，用 (49) 的 $\ell^2,1$ 或交换，$R(\ell^2)=\ell/16$ 给 $W\ge\sqrt X/(16\ell)>X^\beta$，矛盾。所以这五个素数互异，都在 $k$ 中恰出现一次。

前两种为四组情形，每组指数小于 $\beta$，不足四组补 1。每个出现的原素因子可保留它在 $A$ 或 $B$ 中的归属。后一种和 $L<128$ 时的 (902) 一样，交给 §4–5。

## 3. 只要有一组够大

对 $L\ge128$，给上述所有候选同时删除满足下式的非零型
$$
             \exists w\mid P,\qquad Y X^{\Delta_j}\le w\le X^{.202}.             \tag{922}
$$
不论组数和其它因子的情形，只在这一节计一次。

### 3.1 一个小模数的条件计数

固定 $w=uv$ 及未排序的轴分配 $u\mid M/h,\ v\mid M/g$，$m=[u,v]$。若 $f\mid M/m$，$f\le X^{1/11}$，只对 $(mf,u,v)$ 的两域用 (3)。有 $mfuv\le X^{.404+1/11}<\sqrt X/(60V)$，故
$$
  \#\{p:\ u\mid M/h,\ v\mid M/g,\ mf\mid M\}\le
                 \frac{X}{Vuv\varphi(m)\varphi(f)} .                          \tag{923}
$$
事实上，令 $d_0=uv\varphi(mf)$。(3) 除以 $V$ 后主项连端点项至多 $.726 X/(Vd_0)$，误差不超过 $14\sqrt X$，因 $d_0<X^2$ 且根判别式系数不超过 15。$.726+14/60<1$，且 $\varphi(mf)\ge\varphi(m)\varphi(f)$，不要求互素。

令 $f$ 为 $M/m$ 最小的 $\lfloor\omega(M/m)/11\rfloor$ 个不同素因子之积。对数均值保证 $f\le X^{1/11}$，且
$$
 I(D)\le I(m) I(M/m)\le I(m) 2^{11} 2048^{\omega(f)}.
$$
$q$ 轮取 Haar，在该公共历史上记该颗非零目标的单独平均比例为 $P_p$。由 (4)、(285) 及 FIVEFACTORS §2 有 $5\kappa_q P_p\le 35 I(D)Y/X$，因为 $M\ge X/2,\ \kappa_q\le4/3,\ Cb\le(21/8)Y$。检验向量不超过 5。现在以 $Y\le uv X^{-\Delta_j}$ 取代 $Y$，对所有允许的 $u,v,f$ 用 (923)，允许多计。每窗所得上界为
$$
 \frac{35\cdot2^{11} X^{-\Delta_j}}V
 \sum_{m\le X}\frac{\tau(m)^2 I(m)}{\varphi(m)}
 \sum_{\substack{f\le X\\ f\ \text{平方自由}}}\frac{2048^{\omega(f)}}{\varphi(f)}
 \ \le\ \frac{35\cdot2^{11} X^{-\Delta_j}}V\, j^{16+4096}.                     \tag{924}
$$
第一和只取奇数 $m$，$\tau$ 在此为约数个数。用 $I(m),m/\varphi(m)\le\tau(m)$ 及 $\tau(m)^4\le\tau_{16}(m)$。最后一式逐素幂比较，相邻系数之比满足 $(1+1/(a+1))^4\le1+15/(a+1)$。第二和用平方自由 $f$ 的 $f/\varphi(f)\le2^{\omega(f)}$。每个 $\sum_{n\le X}\tau_k(n)/n$ 上界都是 $(1+V)^k\le j^k$，按有序乘积分解即可。于是 (924) 小于 $j^{-4000}$，全和小于 $2^{-300}$。

### 3.2 余下的四组

每组 $\lambda(u_i v_i)<\beta<.202$，未过 (922) 就都小于 $x+\Delta_j$。总和至少是 (920) 左边，因此每组还有 (919) 的下界。又 $\rho<4(x+\Delta_j)$，即
$$
 x>1/5-\tfrac85\Delta_j-\tfrac1{5j}>1/5-2\Delta_j.
$$
这部分不需五因子人数估计。

## 4. 固定 top 和共同低位后的两种节省

以下先给一条独立的非零型平方价公式。令 $1<T\le X$，$T\ge X^{.14}$。取本窗中满足 $P^+(k)\ge T$、$Z\ge C$ 的任意非零型子集（约定 $P^+(1)=1$）。按
$$
 \delta=\begin{cases}0,&q\mid k,\\1,&q\nmid k\end{cases}
$$
分成两表。此处 $\delta$ 只用来标记表，与 schedule 的 $\delta_q$ 无关。在每张表内按 $q$ 计 (12) 的范数，最后对两表用三角不等式。即便两表均有同一轮的标签也适用。

### 4.1 计同列素数时使用哪一个分裂条件

固定 $\delta,q$ 和正奇整数 $d$，$q\nmid d$。以 $N_\delta(q,d)$ 记同表中 $q$ 相同且 $d\mid r$ 的人数。则
$$
 \boxed{\quad
       \frac{d N_\delta(q,d)}X
       \le \min\left(\frac1q,\ \frac{64j}{qT}+
                              \frac{64 d q^\delta}{\sqrt X}\right).\quad}       \tag{925}
$$
第一项用 $qd\mid M<X$。第二项逐人放宽分裂条件。以下每次用 (3) 的两个域，若 $m>X$，对应人数为零，无需调用。若 $m\le X,\ uv\le X$，与 (923) 同理由 (3) 得人数至多 $X/(uv\varphi(m))+14\sqrt X$。用 $m/\varphi(m)\le 2(1+\log m)\le2j$，因 $\prod_{\ell\mid m}(1+1/\ell)\le\sum_{a\le m}1/a$，其余因子不超过 $\prod_{a\ge2}(1-a^{-2})^{-1}=2$。

* 若 $\delta=0$，每颗必在某一侧指标含 $q$，只用 $(qd,q,1),(qd,1,q)$，主项合计 $\le4jX/(dq^2)$，误差 $\le28\sqrt X$。这里 $q\ge T$。
* 若 $\delta=1$，取该颗 $\ell=P^+(k)$，$T\le \ell<q$。在两种轴向上分别用 $(q[d,\ell],\ell,1),(q[d,\ell],1,\ell)$。$\ell\nmid d$ 时主项合计至多 $4jX/(qd)\sum_{b\ge T}b^{-2}\le8jX/(qdT)$，和对整数 $b$。$\ell\mid d$ 时 $d<X$，至多七个不同的 $\ell$，主项合计不超过 $28jX/(qdT)$。两情况合起来至多 $q$ 个 $\ell$，误差之和 $\le28q\sqrt X$。若第一项已给零人直接结束。

以上不以有关 $\ell$ 的独立性换取任何因子。第二张表的误差多了 $q$，但该表的 $n$ 一定含 $q$，而 $d$ 不含它。

### 4.2 用低位二阶矩抵消误差

取一颗 $p$ 和 $d\mid r$。记 $v=(n,d),\ a=d/v$。有
$$
 q^\delta v\mid n,\qquad
 n=MC/P=\sqrt M\, C/Z^{3/2},\qquad
 C^2W_p(d)\le16\left(CZ+\frac{Z^2}{\sqrt a}\right).                             \tag{926}
$$
前两式直接。第三式中 $W_p(d)=D^2\int\eta_{p,d}^2/d$ 用 [UNIFORM §2](UNIFORM.md) 的 Haar 定义。令 $b$ 为完整命中均值乘 $D$。$Cb\le(21/8)Y\le(21/8)Z$，$d=1$ 时直接用 $W_p(1)=b^2$。在 $d>1$ 时使用 (167) 证明内的第一式
$$
 C^2 W_p(d)\le\tfrac43 C^2 b\,v/n+
    \max\left\{\frac{4C^2 k\sqrt b}{\sqrt D\sqrt a},
                     \frac{8Cb}{3d}\right\}.
$$
中间项用 $C^2 k\sqrt b/\sqrt D=Z^{3/2}\sqrt{Cb}$ 即得。保留 $a$ 的依赖很重要。

定义
$$
  H_p=\frac{C Z}{q}+\frac{64j Z^2}{q T}
                      +\frac{8 Z^{5/4}\sqrt C}{\sqrt q}.
$$
由 (925)–(926)，在每个实际约数 $d$ 都有
$$
      \frac{d N_\delta(q,d)}X\, C^2 W_p(d)\le16 H_p.                            \tag{927}
$$
第一项用 $1/q$ 即可。第二部分的分裂主项直接用 $a\ge1$，余下用 $\min(b_1,b_2+b_3)\le b_2+\sqrt{b_1 b_3}$ 得
$$
   \frac{Z^2}{\sqrt a}
      \sqrt{\frac1q\frac{64 d q^\delta}{\sqrt X}}
     \le 8 Z^2\sqrt{\frac{n}{q\sqrt X}}
     \le 8 Z^{5/4}\sqrt{C/q}.
$$
所以 $\delta=1$ 时计数的额外误差已抵消。这一步在 $q$ 只整除一个轴指标和同时整除 $n$ 的情况下也适用。

对本张表 $\mathcal T$ 的原 (12) 并集范数，由 [PRICE (46)](PRICE.md) 第一不等式、条件 Cauchy 和乘积不等式得
$$
 \begin{split}
 {\cal N}(\mathcal T)^2
 &\le \sum_{p\in\mathcal T}
   \frac{\kappa_q I(r)^2}{D^2}\sum_{d\mid r} d W_p(d)\, N_\delta(q,d)\\
 &\le\boxed{\quad\frac{128}{X}\sum_{p\in\mathcal T} I(r)^2\tau(r)\,H_p.\quad}       \tag{928}
 \end{split}
$$
确切地，在一对同轮标签 $p,p'$ 先固定真实的 $d=(r,r')$，用 $I([r,r'])\le I(r)I(r')$。乘积上界中除 $\kappa_q d$ 外的两因子分别为 $I(r)\sqrt{W_p(d)}/D$ 和带撇者。改成两端平方的均值，在有序和中两端相等。只在分给 $p$ 的平方项固定后，把 $d=(r,r')$ 的人数放宽到 $d\mid r'$ 的人数。对角也算一次。最后用 $D=M/C\ge X/(2C)$ 及 $\kappa_q\le 4/3$。全程估计同一历史中被删部分的并集比例，不重建任何历史。

## 5. 付清五因子情形

### 5.1 从两颗最小的因子取出权重

把五个素数按 $\ell_1<\cdots<\ell_5$ 排列，置 $a=\ell_1\ell_2$（与 §4 的临时符号分开），$k=v_1\prod_{i=1}^5\ell_i$。统一使用以下表：

|$L$|$B_*$|$z_*$|$t$|
|---|---|---|---|
|$29\le L<128$|$(.5-1.5e_*)/(2.5+1.5s_*)$|$(1-s_*)B_*-e_*$|$\min(L-12,100)$|
|$L\ge128$|$.202$|$.201$|114|

$L<29$ 时 (901) 中 $b_5\le b_0$，故五因子情形为空，见 §6。第一行由 $b_5\le B_*$、(903) 及 $x\le x_5$ 有 $Z=Y\le X^{z_*}$。第二行只用 $Z\le X^{z_*}$，不必断言 $Y=Z$。两者都有 $\beta\le B_*$、$Z\ge Y>C$ 和
$$
 X^{.5-B_*}<a,\quad a^{5/2}\le\prod_{i=1}^5\ell_i\le P/C^2,\quad
 \sqrt a\le\ell_5\le q,\qquad
 n v_1\le X/a^{5/2}\le X^{(5/2)B_*-.25}.                                         \tag{929}
$$
末项由 $n=M/(Ck)$。另有 $2c<.06$，因为 $\rho<.80105$ 且五项之和大于 $2.5(.5-.202)=.745$；第一行也可用 (902)。

取 $T=X^{.14}$。$\sqrt C\le Z^{1/4}\sqrt q$ 及 $Z^{3/4}\le T\sqrt q$，由 $q>X^{.149}$、$Z\le X^{.201}$ 和 $c<.03$ 足够。于是
$$
 H_p\le 128j Z^{5/4}\sqrt{C/q}
   \le128j Z^{13/8} X^{1/8} a^{-7/8}.                                           \tag{930}
$$
这是五因子计数中需要的幂。具体地，由 (929) 有 $\sqrt C\le P^{1/4} a^{-5/8}$、$\sqrt q\ge a^{1/4}$，再代入 $P=Z^{3/2}\sqrt M$。

### 5.2 分裂计数与约数损失

给定 $a$，$a$ 是两个不同素数之积，各一次，分给两轴有四种取法。用 (3) 的两个域 $(a,u,v)$，$uv=a$。因 $\varphi(a)\ge a/4,\ a>X^{.298}$，每个取法不超过 $4X/a^2+14\sqrt X$，总人数不超过 $128\sqrt X$。$a\le P^{2/5}\le X^{.2+.6z_*}$，从而
$$
 \sum_{p\in\mathcal T}a_p^{-7/8}\le
           2^{10} \sqrt X\, X^{.025+.075z_*}.                                     \tag{931}
$$
这里 $a_p$ 只指 (929) 的两素数乘积。用的是全部正整数上的 $\sum_{d\le H}d^{-7/8}\le8H^{1/8}$。

又 $I(r)^2\tau(r)\le\tau(D)^3\le2^{15}\tau(n v_1)^3$。对任何正奇 $w$ 和表中整数 $t$ 有
$$
 \tau(w)\le w^{1/t} t^{2^{t-1}} .
$$
对素数 $b\ge2^t$，$e+1\le2^e\le b^{e/t}$；较小的奇素数每个至多另乘 $t$，因为 $e+1\le t(1+\lfloor e/t\rfloor)\le t\,2^{e/t}$。奇数个数足够作上界。结合 (929)，可用
$$
  I(r)^2\tau(r)\le 2^{15} X^\eta,\qquad
  \eta=\frac{3(2.5B_*-.25)}t+
                  \frac{3\lceil\log_2 t\rceil}{2^{L+1-t}} .
$$
(928)、(930)–(931) 相乘，对每一张表给出
$$
  {\cal N}(\mathcal T)^2
 \le 2^{39}j\,X^{-.35+1.7z_*+\eta},\qquad
          .35-1.7 z_*-\eta>
      \begin{cases}.002,&29\le L<128,\\ .0009,&L\ge128.\end{cases}                \tag{932}
$$
两个幂差的有理数检验在 §6。每个 $j$ 有两张表。故总范数小于
$\sum_{j\ge2^{29}}2^{21}\sqrt j\,2^{-.00045j}<2^{-300}$。例如 $21+\tfrac12\log_2 j\le j/2^{18}$ 从 $2^{29}$ 起成立，余下等比级数首项至多 $2^{-2^{29}/4096}$，比值 $2^{-1/4096}$，和小于首项的 $2^{14}$ 倍。此范数也控制对同一单位检验向量的内积。与 (924) 的一次上界相加即得 §1。

## 6. 常数和独立检验

~~~sh
python3 -I -B -S code/fourgroups.py | cmp - code/receipts/fourgroups.txt
~~~

* [程序](code/fourgroups.py) 按 $L=15,\ldots,127$ 取 (216) 规定的有理值。$L<29$ 时比较 $B_*$ 与 $(.75+1.5e_*)/(4-1.5s_*)$ 即可，前者不超过后者。$29\le L<128$ 时 (932) 最小幂差位于 $L=29$，严格大于 $.002233697063$。$L\ge128$ 时 $\beta$ 仅在 $L=128,x=.20005$ 验上界；$\eta$ 第一项固定，第二项随 $L$ 单调减，(932) 幂差大于 $.000948604543$。三个上整列和末列下整均以 $10^{-12}$ 为单位。$60V\le2^{6+L+1}$ 及 $(L+1)2^{-L}$ 递减给 (923) 的全范围。
* 在步长 $1/500$、$\beta=.202$ 的形式网格，按非降次序加入大于 $G_0$ 的因子，用所有子积位集检验 (921)；对总指数在 $[.5,.80105]$ 的状态，从小到大只将能合并的相邻项配对。53369 个通过的状态中，48486 个分成不多于四组，4883 个正好五组且每对均越过禁区。小因子部分可加到任一组的论证按 §2，不把网格检验用作排除其它有理或无理指数的依据。
* 用 fibrekit 对 $j=8,\dots,18$ 真惰性素数中 $P^+(k)\ge X^{.14}$ 的标签检验 (925) 的模数、轴分配和 $q^\delta v\mid n$。两表有 228、2440 颗，含 $\ell\mid d$ 的键出现 7293 次。按各键人数平方作降序扣除，和逐对取公因数比较，含自项共 8044 个有序项，完全一致。在 $7\le p\le256$ 及另五颗 $271,547,1171,1783,1871$ 中取 $Z\ge C$ 的惰性素数，全枚举四种 parity 和全部非零表示，直接计出 106476 个投影二阶矩，其中 49638 个 $d/v>1$，均满足 (926)。这些检验覆盖局部代数及计数，未把小窗当成 $j\ge2^{15}$ 的实测。
