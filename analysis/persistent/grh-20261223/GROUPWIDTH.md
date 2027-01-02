# 同轮子表中的素因子和投影必须分散

## 1. 新限制（P-GRH-85 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [DENSE §1、§3](DENSE.md) 的原 D-CRIT (12)、schedule C、固定一个 parity、各颗一次指定的目标及同一新旧历史，惰性 $X<p\le2X,\ D>300001,\ X=2^j,\ j\ge 2^{262},\ L=\lfloor\log_2j\rfloor,\ \lambda=\log_X$。沿用 [OUTERSHAPE (950)](OUTERSHAPE.md) 两种非零配置，$x=\lambda((P^2/M)^{1/3})=\lambda Y\le.201$。本文**只把 (984) 的标记选得更细**，不付第二次。可与 (1017) 等同时使用。记号与 (987)–(992) 相同，摘录如下，
$$
 \begin{gathered}
  A\le B,\quad P=AB,\quad C=(A,B),\quad D=M/C=n k,\quad
    n=(\operatorname{ord}_p9,\operatorname{ord}_p25),\quad k=P/C^2,\quad q=P^+(D),\\
   f=\lambda q,\quad c=\lambda C,\quad \rho=\lambda P,\quad
    \sigma=x-.2,\quad \eta=\lambda s,\quad
    \gamma=\lambda([A,B],n),\quad
       \epsilon=(2^{34}+4608)(L+1)/j<2^{-219}.
 \end{gathered}
$$
$M=(p-1)/2$，$A,B$ 是两个排序后的半指标。$\lambda([A,B],n)$ 表示最大公约数的对数。$s$ 为 $P$ 的小因子积。令 $S=\rho-\eta$，令 $R$ 为 (988) 最大组的指数，$y=\eta+R$。取
$$
                       T=.1+\sigma/2-\eta/2-\gamma .
$$

每颗最终未删者选取 (990) 前的一组见证 $d,N$。$d\mid r=D/q$，$N$ 为对应组内剩余素数总数。令 $\delta=\mathbf1_{q\nmid k},\ \alpha=\lambda(d/(n,d))$。下表和 (1030) 各不等式中每个写出的**上界加 $20\epsilon$、下界减 $20\epsilon$** 后严格使用。表中指数从小到大，I 的 $t_i$ 为八颗，II 的 $t_0$ 为共同一颗，$t_1,t_2,f$ 为另外三颗。

|情形|大因子在 $d$ 中的个数|必要条件|
|---|---:|---|
|I|0|$R=t_7+t_8,\quad R-t_1+\delta(f-t_2)\le T,\quad f\le T,\quad t_1\ge.1-\sigma/18+\eta/6+7\gamma/9$|
|I|2|$R=t_7+t_8,\quad 2R-t_6-t_7\le 2T,\quad f=t_8\le T,\quad t_1\ge.1-2\sigma+5\eta/2+7\gamma$|
|II|0|$R=\max(2t_0,f),\quad R-t_0\le T,\quad .1+\eta/10+3\gamma/5\le t_0\le T,\quad .2+\sigma/6+2\gamma/3\le f\le 2T$|

还有
$$
 \begin{array}{ll}
   \mathrm I,\ \delta=1:&t_1+t_2\ge .2+\sigma/6+2\gamma/3,\\
   \mathrm {II}:& t_1\ge .2-3\sigma/2+2\eta+6\gamma,\\
   \text{全部}:& 3\eta+8\gamma\le 5\sigma/2 .
 \end{array}                                                                  \tag{1030}
$$
同用上述误差。故 I 的 top 必小于 $X^{.100501}$，第一行每颗都超过 $X^{.099944}$；II 的共同素数大于 $X^{.099999}$，另三颗各大于 $X^{.198499}$。这里没有把其中任一行宣称为空。

下文只在 §2.2、§3.2 以 [SUBFIELD (255)](SUBFIELD.md) 第一式计数，明确使用两域 $(b,u,u),\ u\mid m$，其中 §2.2 的 $b=qdv,\ m=q^{1-\delta}v$，§3.2 的 $b,m$ 在该处列出。其余只用 DENSE §1、§3 各节已列的前置 GRH 和整数计数。

## 2. 保留最小的一个或两个素因子

### 2.1 标记

原 (984) 各标记保持，I 另标记按大小排序的八颗大素因子各自 $\lfloor\log_2\ell_i\rfloor$。这次附加标记合计至多 $3^{11}(j+1)^{10}<j^{32}$。取 (989) 删后表，(984) 删至无法继续，再取见证。若还用不保持单调的其它删除，均先固定一次候选表，或在停止前再将 (984) 删至不能继续。这样 [DENSE (992)](DENSE.md) 给
$$
 \begin{split}
      \lambda (dN/X)&>y+\gamma-2x+\alpha/2-\epsilon,\\
      \lambda N &>\rho+y-c-2x+\gamma-\alpha/2+\delta f-\epsilon .
 \end{split}                                                                  \tag{1031}
$$
由 $c+\alpha/2\le\eta/2$（I 第一行）以及 $y=\eta+R$，该行有
$$
 \begin{split}
       \lambda N&>.5+R+\delta f-T-\epsilon-1/(2j),\\
       \lambda N&>.6-\sigma/8+\eta/4+\gamma+\delta f-2\epsilon .
 \end{split}                                                                  \tag{1032}
$$
第二式由 $R\ge S/4$。用 $f\ge S/8$，$\delta=1$ 时右侧又至少为 $.7+\sigma/16+\eta/8+\gamma-3\epsilon$。另外两行的 $N$ 未必大于 $\sqrt X$，不能在那两行如此使用下面的误差项。

### 2.2 第一行

$\delta=0$ 时在每颗组员取 $v$ 为其最小的大素因子，$\delta=1$ 时取最小两颗之积。组内 $q,d,\delta$ 相同。$q^\delta d$ 的任何素因子都不是这些 $v$ 的因子，且 $q\nmid v$。理由为 $q$ 在 $k$ 时是最大那颗，否则不在八颗内；(989) 排除大因子再除 $n$，组内标记已排除任何大因子在 $d$。有
$$
                 qdv\mid M,\qquad H=q^{1-\delta}v\mid [A,B].
$$
分别对 $H$ 的素因子指定分裂轴，至多四种，$m=H$。对一种分配，(255) 的两域 $(qdv,u,u),\ u\mid m$ 给人数至多 $2jX/(qdv H)+16\sqrt X$，因为 $(qdv) H\le X^2$，同 (1019)。$qdv>X$ 时人数为零。把 $\omega=t_1+\delta t_2$ 定在要检验的这一颗，由档位，组员的 $v$ 满足 $X^\omega/4<v<4 X^\omega$。

每一个**不同的 $v$** 都有 $H>X^{.194}$，$f>.0998$。将第一项按所有 $v$ 求和，乘 $d/X$ 后小于 $8 j^2 X^{-.194-.0998}$，这里用 $\sum_{v\le X}1/v\le j$。这小于 $(dN/X)/2$，用 (1031) 及 $2x-y<.2021$。故组成该组的不同 $v$ 至少有 $N/(128\sqrt X)$ 个，特别有
$$
       X^\omega> N/(512\sqrt X),
       \qquad R-t_1+\delta(f-t_2)<T+2\epsilon .                               \tag{1033}
$$
这一步必须区分指定一个 $q$ 与另选两个自由素因子。

当 $\delta=0$，$R-t_1\ge t_8=f$。当 $\delta=1$，$R\ge t_1+t_2$ 且 $f>t_2$。故两支都有 $f<T+2\epsilon,\ R-t_1<T+2\epsilon$。由 $R\ge 2(S-t_1)/7$ 得 $9t_1>2S-7T-14\epsilon$。另在 $\delta=1$，$f\ge R/2,\ 3R\ge S-t_1-t_2$，故 $3(t_1+t_2)> S-2T-4\epsilon$。分别代入 $S=.8+1.5\sigma-\eta+(\lambda M-1)/2$ 即可。

### 2.3 后两行

I 第二行的两颗被标记者不含 $q$，故 $\alpha\le t_6+t_7+\eta-2c$。由 (994) 后式、
$y=\eta+R$ 得
$$
       2R-t_6-t_7 < 2T+5\epsilon.
$$
左侧至少为 $2t_8$，故 $f=t_8<T+2.5\epsilon$。$t_1\ge S-7f$ 给表内下界，因 $7\cdot 2.5\epsilon+1/(2j)<20\epsilon$。

II 有 $c+\alpha/2\le t_0+\eta/2$。将 (993) 和 $z\le1+c-\rho+\alpha$ 合并得 $R-t_0<T+3\epsilon$，所以 $t_0<T+3\epsilon,\ f<t_0+T+3\epsilon<2T+6\epsilon$。$S\le 2t_0+3f\le 5t_0+3T+9\epsilon$ 给 $t_0$ 下界。用 $3f\ge S-2t_0$ 得 $f$ 下界，$t_1\ge S-2t_0-2f$ 得 (1030) 第二行。

最后，I 用 $S\le8 f$，II 用 $S\le 2t_0+3f$。为明确 (1030) 末行的 $20\epsilon$ 余量，I 第二行上式 $5\epsilon$ 可原样回代成 $4\epsilon+1/j$，II 的 $3\epsilon$ 可回代成 $2\epsilon+1/(2j)$。这给 $S<8T+16\epsilon+4/j$。以上加减误差只是在证明中各用一次。

## 3. 组员的额外因子与任意一条方向

固定 §1 的见证 $p,d$ 和相应的 $N$ 颗组员。以下 $\sigma,\eta,\gamma,f,\alpha$ 都在 $p$ 上取，不按组员取平均。令
$$
   Z_t=M_t/(qd),\quad
   N(v)=\#\{t:\ v\mid Z_t\},\qquad v\ge1 .
$$
因 $qd$ 对全组相同，$Z_t$ 是互异的正整数。所有结论对任意 $v$ 同时成立，包括 $(v,qd)>1$。以下显式书写误差，不附加 §1 的 $20\epsilon$。

### 3.1 第 2、3 行

对这两行有
$$
 \frac{N(v)}N\le\frac X{qdNv}<
 \begin{cases}
       X^{25\sigma/16-7\eta/8-2\gamma+4\epsilon}/v & \mathrm I,\ B_*>1,\\
       X^{5\sigma/4-\eta/2-\gamma+2\epsilon}/v &\mathrm {II}.
 \end{cases}                                                                  \tag{1034}
$$
这里 $B_*$ 是 (990) 的 $d$ 中所含大素因子之积。由 (1031)，$\lambda(X/(qdN))<2x-y-f-\gamma-\alpha/2+\epsilon$。I 第二行再用 (994) 的 $\alpha/2>\rho+y-c-2x-.5+\gamma-2\epsilon$、$y\ge\rho/4+3\eta/4,\ c\le\eta/2,\ f\ge S/8$。II 用 $f+y\ge S/2+\eta$。即得 (1034)。

所以两行都不能有 $X^{.001563}/v$ 以上比例含同一个额外约数 $v$。例如按任意一条规则在每个 II 组员上挑一颗共同大素数以外、也不是 $q$ 的大素数。每颗所挑素数都除 $Z_t$，因为不在 $d$、也不同于 $q$。同值的比例小于 $X^{-.196936}$，至少需 $X^{.196936}$ 个不同取值。I 第二行若只要求所选那颗不是 $q$ 或两颗标记者之一，也至少需 $X^{.096436}$ 个不同取值，使用 $t_1>.097999$。这些结论没有假定不同素因子相互独立。

### 3.2 第 1 行

再给 $e\mid d q^\delta$，任选模 $e$ 的本原方向 $\theta$，即给出一对 $(i,k')$，$(i,k',e)=1$，取其张成的循环子群。定义
$$
  N(v;e,\theta)=\#\{t:\ v\mid Z_t,\quad
                        (9^i25^{k'})^{D_t/e}=1\bmod t\}.
$$
$D_t$ 总为 $e$ 的倍数，故此定义与代表无关。注意此处是同组成员实际**两底数**的方向，不要求非零目标的命中事件本身是一条直线。$e=1$ 给 $N(v)$。则
$$
 \boxed{\quad
   \frac{N(v;e,\theta)}N
    < \frac{X^{5\sigma/4-\eta/2-\gamma-\alpha/2+3\epsilon}}{ve}
       +X^{-.1+\sigma/8-\eta/4-\gamma+3\epsilon}.
       \quad}                                                                  \tag{1035}
$$
还可加上给定的 $w\mid v$，要求 $(w, qd)=1$ 且 $w$ 为若干个不在 $qd$ 的大素因子之积，它们在各轴的分配事先指定，检验对应的分裂。若 $\delta=1$，此加强版的人数占比也小于
$$
      \frac{X^{.1+23\sigma/16-5\eta/8-\gamma-\alpha/2+3\epsilon}}{vew}
                      +X^{-.2-\sigma/16-\eta/8-\gamma+4\epsilon}.              \tag{1036}
$$
允许 $w=1$。$\delta=0$ 时在 (1035) 第一项的分母中再乘 $w$ 即可。不同的轴分配若不预定，每个 $w$ 至多 $2^8$ 份。

**证明。** 取 $b=qdv,\ m=q^{1-\delta}ew$。在模 $m$ 用 CRT 同时取模 $e$ 的方向、模 $w$ 的分轴及 $\delta=0$ 时模 $q$ 的分轴。三部分模数互素，群大小为 $m$。实际条件蕴涵关于 $t-1$ 的混合分裂，因为 $D_t\mid t-1$。$b\le X$ 时用 (255) 两域 $(b,u,u),\ u\mid m$ 给 $2jX/(bm)+16\sqrt X$。$b>X$ 时人数为 0。除以 $N$，用 (1031)、(1032) 及
$$
   y\ge \rho/4+3\eta/4,\quad
   f\ge a:=S/8,\quad
   2x-y-2a\le 5\sigma/4-\eta/2+1/(4j),\quad
   2x-y-a\le .1+23\sigma/16-5\eta/8+3/(16j)
$$
得 $\delta=0$ 及 (1036)。此处 $\log_X(256j)<\epsilon/2$。

为在 $\delta=1$ 得 (1035)，先不要求 $w$。给每个组员取最大的大素因子 $\ell$。因 $P,s$ 两档给定，$\ell\ge X^a/2$，且 $\ell<q,\ \ell\nmid qd$。用
$$
       b=qd[v,\ell],\qquad m=e\ell
$$
的 (255) 两域 $(b,u,u),\ u\mid m$，取模 $e$ 所给的方向及模 $\ell$ 两轴之一。平凡情况 $qdv>X$ 可略。否则 $v$ 中有至多 11 个不同的 $\ell$，而 $\sum_{h\ge X^a/2}h^{-2}\le4 X^{-a}$，用整数 $h$ 求和。因此
$$
 \begin{split}
       N(v;e,\theta)
       &\le \frac{4j X}{qdve}
          \left(\sum_{\ell\mid v,\ \ell\ge X^a/2}1/\ell+4X^{-a}\right)
          +32q\sqrt X\\
       &\le\frac{104j X}{qdve X^a}+32q\sqrt X .
 \end{split}
$$
由 (1032) 可消掉误差中的 $q$。主项用 (1031) 和 $2x-y-f-a\le 2x-y-2a$ 即得 (1035)。这一步在 $\ell\mid v$ 时不假设 $\ell^2\mid Z_t$。

### 3.3 数值后果

第 1 行对每个 $e\mid dq^\delta,\ e\ge X^{.1}$，模 $e$ 至少有 $X^{.098749}$ 条不同的两底数方向。确实从 $9,25$ 在阶为 $D_t$ 的群中的指数出发，两指数及 $e$ 最大公约数为 1，故恰有一个本原核方向。取 $v=1$，(1035) 给任一方向的比例 $< X^{-.098749}$。不根据非零目标的选择来选 $t$。特别地，不能把整组的一条额外方向直接代入 (255)。

第 1 行 $\delta=1$ 时，在八颗中任选两颗的积 $w$，该值出现的比例小于 $X^{-.199999}$。用 (1036) 取 $e=1,\ v=w$，将至多四种轴分配合并。只对实际出现的 $w$ 计，该值大于 $X^{.19988}$，因为 (1030) 已有每颗都超过 $X^{.099944}$。主项指数小于 $-.298$，误差项用 $\sigma>-2\Delta$，合并后仍有上界。这里的结论比对单个因子分别估比例再取小更强。

## 4. 重放

~~~sh
python3 -I -B -S code/groupwidth.py | cmp - code/receipts/groupwidth.txt
~~~

程序使用 [code/dense.py](code/dense.py) 的有理线性组合验证器。四种情形的 32 个上、下界和中间比较都找到了非负系数并逐坐标重建原式。对 $7\le p\le300000$ 用 fibrekit 读两阶，取 $q\Vert D,\ k>1,\ d\mid D/q,\ d\le81$，$\delta=1$ 时要求 $k$ 最大素因子不除 $d$。再取 $v\le85,\ e\le17$ 验证 §3.2 取最大素因子时的分裂和分母。66589 个实例中 29878 个有 $\delta=1$ 且 $\ell\mid v$，36432 个模数不超过 13 的子群另逐个列出全部元素。57373 个格都检查了余商互异和整除计数。小样本只检验局部条件，不适用 §1 的大窗范围。

这里没有从方向分散推导非零目标的低位命中独立，也没有要求非零型的格按方向分组。(1035)–(1036) 的方向在选出同一组之后才用于上界；若预先把方向全部作为 (984) 的标记，需要另付标记数。
