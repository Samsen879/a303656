# 只在必要的分母上计均方，越过四次根

## 1. 远段的另一个显式规模（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍用 [REPORT §§3–4](REPORT.md) 的 D-CRIT §10 原 (12)、schedule C、固定 parity、各颗一次给定的目标、全体新旧一份历史。保持 $\mathfrak G_{\rm ax}$ 的区间 $(2^{41},2^{256}]$、(2664) 的 $z$、(2743a) 的 $\beta(j)$。对每个整数 $j\ge256$ 令 $X=2^j,V=\log X,\ L=\lg j$。取下表参数，第三列记为 $\gamma$，与零点纵坐标无关。

|$j$|$\sigma$|$\gamma$|$A_*$|
|---|---:|---:|---:|
|$256\le j<1024$|$1/7$|$1/3$|3|
|$1024\le j<4096$|$1/8$|$.36$|40|
|$4096\le j<65536$|$1/9$|$3/8$|4096|
|$j\ge65536$|$1/(L-2\lg L)$|$1/2-(3/4+4/L)\sigma$|$2^{j/L^2}$|

在 $u,v$ 有序正奇数，$m=[u,v]<X,\ P=uv,\ c=(u,v)$ 的范围，只看下列两组
$$
 \begin{array}{ll}
 \mathcal D:&u=v=c>X^{\beta(j)},\\[2pt]
 \mathcal U:&u\ne v,\quad 2P^2>X^{1+3z},\quad
               \min(u,v)>2.1 X^z,\\[-2pt]
             &\hspace{14mm} c\le X^{1/6}\quad\text{或}\quad
                            18522P^2>1000 X c^3 .
 \end{array}                                                        \tag{2896}
$$
第二组最后一行的“或”只在该行内。置
$$
\begin{gathered}
 b=P\varphi(m),\quad
 n_{uv}=\#\{X<p\le2X:\ p\equiv3\bmod4\text{ 是素数},\
                      u\mid M/h_p,\ v\mid M/g_p\},\\
 \nu_{uv}=\frac{.54 X}{b V},\qquad e_{uv}=[n_{uv}-\nu_{uv}]_+,\\
 E=X^{1+\gamma}/V^2,\quad R=\tfrac85 E^{1/3},\quad
 \lambda=1.001 R^{-1-\sigma},\quad Y=E^{1/2},\\
 J_{uv}(t)=
 \begin{cases}
   \min(Pt^2,\ c^{1-\sigma}t/\lambda),&(u,v)\in\mathcal D,\\
   \min(Pt^2,\ Y^{1/3}P^{2/3}t),&(u,v)\in\mathcal U .
 \end{cases}
\end{gathered}                                                       \tag{2897}
$$
$n_{uv}$ 不要求分母恰为指标，不要求 $p<2P^3$，不读方向。后文的求和都只过 (2896)。

**定理。** 这三个数值输入任选一行，与上列 GRH 合起来就足以推出原 (12)、(N)、LP，再加 A2、V 得密度结论。每行都另取 $\sqrt{\mathfrak G_{\rm ax}}\le.0946$。这里仍是 **C 档**，桥段和各行的全称估计未证。
$$
 \boxed{\quad\begin{array}{cl}
    &\text{每个整数 }j\ge256\\
  {\rm i}&\displaystyle\sum_{u,v} J_{uv}(e_{uv})\le E,\\
  {\rm ii}&\displaystyle\sum_{u,v}
      J_{uv}\!\left(\frac{\sqrt X}V[Z^{\rm prim}_{uv}+X^{-16}]_+\right)
             \le E,\\
  {\rm iii}&\displaystyle\sum_{u,v}uv[Z^{\rm prim}_{uv}]_+^2
                     \le .99 X^{\gamma}.
 \end{array}\quad}                                                   \tag{2898}
$$
$Z^{\rm prim}_{uv}$ 取 [CYCLICPRIMES (2890)](CYCLICPRIMES.md)。iii 蕴涵 ii，因 $\sum uv<X^4$，开平方和范数后误差至多 $X^{-14}$。ii 蕴涵 i，由 (2891) 和 $\alpha\sqrt X<.54 X/b$。因此 iii 与 (2895) 的均方相较，行数减少且上端增加，代价是有限段要用较紧上界。确实 $\mathcal D,\mathcal U$ 都有 $2P^3>X$，而 $V^2<X^{1/12}$ 从 $j=256$ 起成立。也可把 ii、iii 中的 $\left[Z^{\rm prim}_{uv}+X^{-16}\right]_+$、$\left[Z^{\rm prim}_{uv}\right]_+$ 换成 [POWERCORR (1930)](POWERCORR.md) 的 $[Z-H+X^{-7}]_+$、$[Z-H]_+$，这时只取高度 $2048j$，须恢复 $H$。由 (1934) 中包含全部一次项且各项非负，扣掉 $S$ 外的限制后仍是上界；误差范数至多 $X^{-5}$。

证明 i 代入 (2743a) 时用 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 以及 [ENVELOPE §1](ENVELOPE.md) 的完整 GRH 清单。下面 i 到远段上界本身不用零点条件。ii、iii 及两个高度版本的新调用都仅为 (2896) 各行两族 $([u,v],u,v)$，子域按 CYCLICPRIMES §2 推出。

## 2. 只收两类分母

记 $K=\kappa_q I(r)$，$C=M/D$。同 [SPLITVARIANCE (1916)](SPLITVARIANCE.md) 检查
$$
                      K\le A_* D^\sigma .                           \tag{2899}
$$
前三行在 $q\le31$ 时只乘 $3\le l\le31$ 中大于 1 的 $4/(3l^\sigma)$；在 $q>31$ 时再乘 $37\le l<2^{1/\sigma}$ 中大于 1 的 $2/l^\sigma$，并除以 2。各乘子只过素数，取 $1/\sigma$ 次方核验即可。末行除至多 10 个小素数外，大于 1 的乘子只来自小于 $2^{1/\sigma}=j/L^2$ 的奇素数；至多 $(j/L^2+1)/2$ 个，连同 $(4/3)^{10}$ 足够，因为 $j/L^2\ge256$。

对一颗实际位置，若 $C>X^{\beta(j)}$，先按对角行 $C,C$ 收零型。再按**有序**实际指标 $u=M/h,\ v=M/g$ 收仍有需要的非零型。若 $u=v=C$，则 $2.1(P^2/M)^{1/3}/C=2.1D^{-1/3}<1$，因 P208 给 $D>300001$。若 $C\le X^{1/6}$，此时也不可能有 $P^2>MX^{3z}$。若 $u\ne v$ 且 $C>X^{1/6}$，非零项不超过零型时不必另收，即使后者在 (2743a) 已被全扣除。因此需要再收必有 $9.261 P^2> M C^3$，而 $c=C,\ M\ge X/2$。其余限制都是 (2664) 的必要条件。这证明 (2896) 的范围够用。

对各实际标签先用 (2899) 及 $D=M/C$，非零项仅用 $D\le X$。以 $Q_j$ 记 (2743a) 括号内本窗费用（含 5），放宽到整行计数，得
$$
 Q_j\le B X^{\sigma-1}\sum_{\mathcal D}c^{1-\sigma} n_{cc}
       + B' X^{\sigma-4/3}\sum_{\mathcal U}P^{2/3} n_{uv},
 \quad
 B=5\cdot2^{1-\sigma}A_*,\qquad B'=10.5\cdot2^{4/3} A_* .          \tag{2900}
$$

## 3. 共同指标只出现一份计数

下面假设 (2898) 的 i。对 $\mathcal D$ 有
$$
 \sum_{\mathcal D} c^{1-\sigma}n_{cc}
 \le \frac{.54X}V\sum_{\substack{c>X^{1/6}\\c\ {\rm odd}}}
                         \frac{c^{-1-\sigma}}{\varphi(c)}
      +T_\sigma E^{(2-\sigma)/3},\quad
 T_\sigma=
 \begin{cases}
  1.005&\sigma=1/7,\\
  2&0<\sigma\le1/8 .
 \end{cases}                                                        \tag{2901}
$$
先在 $c<R$ 用
$$
   c^{1-\sigma} e_{cc}\le\lambda J_{cc}(e_{cc})+
                                    c^{-2\sigma}/(4\lambda)
$$
（平方支配方，线性支相等于首项）。在 $c\ge R$ 不用第二项。事实上 $c/\varphi(c)<j$，见 [HIGHDEGREE (1708)](HIGHDEGREE.md)，所以
$$
  \nu_{cc}<.54 j X/(V R^3)<.2 V^2 X^{-\gamma}<.0001 .
$$
检查 $j=256,\ \gamma=1/3$ 及 $j^2 2^{-j/3}$ 递减。正的 $e_{cc}$ 至少 $.9999$，由 $\lambda c^{1+\sigma}\ge1.001$ 即可。对 $c<R$ 的奇数用凸函数 $t^{-2\sigma}$ 在 $[c-1,c+1]$ 上的中点界，得
$$
  \sum_{c<R,\ c\ {\rm odd}} c^{-2\sigma}
 \le\frac{(R+1)^{1-2\sigma}}{2(1-2\sigma)}
 \le .701 R^{1-2\sigma}.
$$
因为 $R>10^4$ 而 $\sigma\le1/7$。两项之和的系数至多
$1.001(5/8)^{1+\sigma}+.701(8/5)^{2-\sigma}/4$，这证明 (2901)。

取 $H=X^{1/6}$。对 $t\ge H$ 有
$$
 \sum_{\substack{H<c\le t\\ c\ {\rm odd}}}\frac c{\varphi(c)}
      \le .68(t-H)+1.36(1+\log t) .
$$
把 $c/\varphi(c)$ 展成 $\sum_{d\mid c}\mu^2(d)/\varphi(d)$，奇数倍数至多 $(t-H)/(2d)+1$。按 [RESIDUALPRICE §2](RESIDUALPRICE.md) 奇数的 $\sum_d\mu^2(d)/(d\varphi(d))\le1.36$，而 $\sum_{d\le t,\ d\ {\rm odd}}1/\varphi(d)\le1.36(1+\log t)$，由同一展开。对 $t^{-2-\sigma}$ 作分部求和，故
$$
 \sum_{c>H,\ c\ {\rm odd}}\frac{c^{-1-\sigma}}{\varphi(c)}
  \le H^{-1-\sigma}\left(\frac{.68}{1+\sigma}
       +\frac{1.36(1+\log H+1/(2+\sigma))}{H}\right)
  \le H^{-1-\sigma}\begin{cases}.596&\sigma=1/7,\\ .681&\text{其余}.\end{cases}
                                                                       \tag{2902}
$$
只须代 $H\ge2^{42}$，第二项递减。这一步不用再按 $k=uv/c^2$ 分摊共同指标，因为原价只在一条对角行收一次。

## 4. 非零型保留的行

同样有
$$
  \sum_{\mathcal U}P^{2/3}n_{uv}
      \le 1.2j^3 X^{5/6}+(\sqrt j+4/3) E^{5/6}.                    \tag{2903}
$$
先估中心。$P>\sqrt{X/2}$，给定 $m$，$[u,v]=m$ 的有序对个数为 $\tau(m^2)\le\tau_3(m)$，按素数幂比较 $2a+1\le\binom{a+2}2$。这里 $\tau_3$ 数三个有序正因子。利用 $m/\varphi(m)<j$ 得
$$
 \sum_{\mathcal U}P^{2/3}\nu_{uv}
 \le \frac{.54X}V (2/X)^{1/6} j (1+V)^3
 <.9 j^3 X^{5/6}.
$$
$P\le Y$ 且 $J_{uv}$ 取平方支的误差，用 Cauchy 和
$\sum_{uv\le Y}(uv)^{1/3}\le (1+\log Y)Y^{4/3}\le jY^{4/3}$，总计 $\le\sqrt j E^{5/6}$。在 $P>Y$ 的平方支直接用整数不等式 $n\le(4/3)(\nu+[n-\nu]_+^2)$，这是 (1917)，因此除去中心后至多 $(4/3)Y^{-1/3}J_{uv}$。**全部**线性支的误差也满足此界。相加使后两部分合计至多 $(4/3)E^{5/6}$，中心用 $4/3$ 倍即得 (2903)。

## 5. 显式无穷和

令 $a=(1-5\sigma)/6,\ b_1=1-\sigma-(1+\gamma)(2-\sigma)/3,\ b_2=1/2-\sigma,\ b_3=4/3-\sigma-5(1+\gamma)/6$。以 $C_\sigma$ 记 (2902) 末常数。(2900)–(2903) 给
$$
 Q_j\le
 \frac{.54BC_\sigma}V X^{-a}
 +\frac{BT_\sigma}{V^{2(2-\sigma)/3}} X^{-b_1}
 +1.2B'j^3 X^{-b_2}
 +\frac{B'(\sqrt j+4/3)}{V^{5/3}}X^{-b_3}.                         \tag{2904}
$$

表中前三段分别用 $(27.2,80),(400,1080),(40960,110592)$ 上界 $(B,B')$。用 $V\ge.693j$，对首段每四个相邻整数一组，第二、三段直接从首项求到无穷。对各组的第一、二、四项取幂指数因子以外的左端值作上界（第四项的 $(\sqrt j+4/3)j^{-5/3}$ 递减）；第三项以首个 $j$ 的 $((j+1)/j)^3$ 控制三次因子的逐步增长。按 $10^{-15}$ 为单位分别上整，得到

|起点|$a,b_1,b_2,b_3$|第一项|第二项|第三项|第四项|
|---:|---|---:|---:|---:|---:|
|256|$1/21,2/63,5/14,5/63$|295577650451|6235004148816|192|3304020361|
|1024|$1/16,1/40,3/8,3/40$|1|249989968|1|1|
|4096|$2/27,5/216,7/18,11/144$|1|1|1|1|

对 $j\ge65536$，$L\ge16,\ \sigma L\le2,\ \sigma\le1/8$，$\gamma\ge3/8$。于是
$$
 b_1=\frac{\sigma}L\left(\frac83-\left(\frac14+\frac4{3L}\right)\sigma L\right)
         \ge 2/L^2,\qquad
 a\ge1/16,\quad b_2\ge3/8,\quad b_3\ge1/12-3\sigma/8\ge2/L^2 .
$$
乘 $A_*$ 后用 $j/L^2\ge\sqrt j$，四项合计至多 $1000 j^4\,2^{-\sqrt j}$。这里 $\lg L/L$ 递减，$2^{L/2}/L^2$ 递增，起点即满足两个所用界。以 $\lfloor\sqrt j\rfloor=k$ 分组，上界 $3000(k+1)^9 2^{-k}$，从 $k=256$ 起用首个比值求和小于 $2^{-120}$。因此
$$
 \boxed{\quad\sum_{j\ge256} Q_j\le.006534135809796,\qquad
 .0946+.006534135809796<.101304189611.\quad}                        \tag{2905}
$$
这完成 (2898) 的蕴涵。也可让 $\mathcal D$ 从 $X^{1/6}$ 起算，不用 (2743a) 而直接用 (2664)，同一左边仍小于 $.101267939787$。不可同时享受 (2743a) 的区间扣除和第二次预付。

## 6. 检验

~~~sh
python3 -I -B -S code/fieldmoment.py | cmp - code/receipts/fieldmoment.txt
~~~

以 $2^{-100}$ 格和整数幂比较作分数次幂的外舍入，二进幂另用 firstcap 的 $2^{-120}$ 尾数格。有限乘积的素数表用 fibrekit，核 (2899)、(2901)–(2905) 的常数及比值，不涉及浮点优化。方法依据是 SPLITVARIANCE §2、ROWCLIP §1 的整数计数与线性截断，未用外部猜想作证明。

## 7. 第 38–42 窗的计数检验（P-GRH-84 续，FINITE COMPUTATION）

不调用 GRH。在这五个**范围外的小例**中统一代 $\beta=1/6,\ z=0,\ \sigma=1/7,\ \gamma=1/3$。以 (2897) 的 $E=X^{4/3}/V^2$ 为分母，先算 $P e_{uv}^2$，再算 $J_{uv}$。最后四列为总平方价、截断后两组各自的价与截断后总价，均除以 $E$，向上取至 $10^{-9}$，同一量的下界比所列值小 $10^{-9}$。合计从未舍入结果直接算。截断行指线性支严格较小，正行指 $e_{uv}>0$；命中次数计入非极大约数，一颗可入多行。

|$j$|非空行|命中次数|正行|截断行|纯平方|$\mathcal D$|$\mathcal U$|合计|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|38|142341|415926|138697|42725|.505280720|.003715203|.110114087|.113829290|
|39|203160|624999|197787|57429|.646811634|.004962416|.101625036|.106587452|
|40|293359|933301|285559|77291|.562105440|.003211405|.089881309|.093092713|
|41|420922|1417768|409495|103425|.484840373|.002509599|.077297235|.079806834|
|42|598703|2139130|581742|135835|.236587275|.002226626|.061807160|.064033785|

原始数据按 [CENSUS §§2–5](CENSUS.md) 共 147447733437 颗。虽然入档前要求 $P^3>M$，(2896) 在这里有 $P^3>X$，因此表内的 $n_{uv}$ 是整窗的精确人数。共用 124313652 个原始约数命中。合计 1658485 个所需非空行，416705 行截断。低窗主要是 $\mathcal U$，并不预设远处也有同样比例。

第一遍按有序行归并，$V$ 用 moments 的有理数对数界，$E$、$e$ 及线性系数用 $2^{-68}$ 格包住。对角行线性系数取 21 次根（21 次幂为 $(1000/1001)^{21} c^{18}(8/5)^{24} E^8$），异轴取 6 次根。每个对角行及每 103 个输出候选抽一个位置另核 $\varphi$。第二遍独立读压缩表，用映射而非有序归并，重新按奇素数分解。取 $S=10^{45}$，$\log 2$ 由 $2\sum_{k=1,3,\dots,199}3^{-k}/k$ 逐项向下舍入到 $1/S$ 格，上界加 $101/S$，因尾小于 $3^{-200}$。先算 $R,Y$ 的上下格，再取 7 次根与 3 次根。按整数上下区间重算正行、截断行和表中各列。

~~~sh
set -euo pipefail
for j in 38 39 40 41 42; do
  bash code/fieldrows.sh "$j" |
    python3 -I -B -S code/fieldrows.py | cmp - "code/receipts/fieldrows$j.txt"
done
bash code/fieldaudit.sh | cmp - code/receipts/fieldaudit.txt
~~~

只核计数版，不是对低窗的子域零点作数值逼近。此表不能推出 (2898)，与未证的 $\sqrt{\mathfrak G_{\rm ax}}$ 也不是同一个归一量。
