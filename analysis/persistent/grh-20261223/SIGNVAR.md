# 用实际小约数和相对符号重计非零方差

## 1. 条件及进入四列表的上界（P-GRH-116 续）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [NONZERO §§1、3、6](NONZERO.md) 的范围和原 (12)。$p>2^{39}$、$C=1,\ k=D/n\le K=31$、$q=P^+(D)>97$、**非零目标**，面板有限、任意共同 parity，旧、新标签共用同一历史。§§1–2 在 $q\le2^{64}$ 不用 GRH；$q>2^{64}$ 的三行按 NONZERO §3.3 仅用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。仍按原公式给完整均值和偏差分别作上界。只改 (435) 的 $B_*$。

在真实有序对中，$d=(r_p,r_t),\ D=dq f,\ P=2.001,\ b=.5001,\ m=(k,q f)=(k,f)$，因为 $q>K$。设
$$
    g(f)=\max\{j:1\le j\le31,\ j\mid f\},\qquad
    x=\sqrt{g(f)/(q f)},\qquad y^2=K/(2d).
$$
此处 $g(f)$ 是小约数，区别于单颗第二轴的阶。按 [SIGNENERGY (793)](SIGNENERGY.md)，在
$(d,n)/n=m/(q f)$ 中取 $m\le g(f)$，有
$$
  V_p(d)\le\min(P K x^2,\ b x^2+y^2).
$$
于是
$$
 \boxed{\quad
  \sqrt{V_p(d)}\le \sqrt b\,x+
       \min\left\{\sqrt{.42 K/d},\,\sqrt{52}\,x,\,
             \left(\frac{.42\cdot52 K^2}{dq}\right)^{1/4}
                      \left(\frac{g(f)}{Kf}\right)^{1/4}\right\}.
             \quad}                                                \tag{800}
$$

**证明。** 减去 $\sqrt b\,x$ 后第二个上界只须 $\sqrt{PK}-\sqrt b\le\sqrt{52}$，等价于此处 $(PK-52-b)^2\le208b$。第一个上界除以 $y$ 后，固定 $x$，在 $y/x\le\sqrt{PK-b}$ 时 $\big(\sqrt{b x^2+y^2}-\sqrt b\,x\big)/y$ 非降（分子有理化），之后取 $(\sqrt{PK}-\sqrt b)x/y$ 非增。最大值平方为
$(\sqrt{PK}-\sqrt b)/(\sqrt{PK}+\sqrt b)\le .84$，只需 $4^2 P K\le46^2 b$。最后取几何平均即得第三项。

### 1.1 不需要对每个小约数单独存表

和 (439) 一样，表的入口是下限 $L(f)\ge h$ 和余类 $a$，还须 $(2af+1,R)=1$，$R=15015$。权 $I_a(f)/f$ 取 (438) 的放大版。设 $f_>$ 去尽所有不超过 31 的素因子。使用四列非负尾和 $(A,L_0,V,Z)$，对应四个乘数
$$
      1,\quad f_>^{-1/2},\quad \left(\frac{g(f)}{Kf}\right)^{1/2},
                    \quad \left(\frac{g(f)}{Kf}\right)^{1/4}.
$$
因为 $g(f)\mid f/f_>$，取 $U=\min(L_0,\sqrt K V)$ 足够。把 (439) 及所有后续 Hölder 界中的函数改为
$$
 \boxed{\quad
 \sqrt{b\rho}\,U+
      \min\{\sqrt{.42K Z_i}\,A,\ \sqrt{52\rho}\,U,\
                       (.42\cdot52 K^2\rho Z_i)^{1/4} Z\}.
       \quad}                                                       \tag{801}
$$
这里 $\rho\ge1/q,\ Z_i\ge1/d$ 仍如 NONZERO §3.1。对每一支取和再取小，都上界逐项的最小值。$q>251$ 的组里分别取三个范数组合时，先用每支按分量的上界，再作其范数的三角不等式和取小。所有乘数非负，正齐次。$d$ 只在放大前要求是真实的 gcd。

写 $f=l\,s$，其中 $l$ 的全部素因子 $\le31$，$s$ 的全部素因子 $>31$，则 $g(f)=g(l)$。因此只须在处理完 31 时改一次表。先照旧计第三、四列，在 $r=2,4$ 两列各减去
$$
  \sum_{\substack{1\le l\le B,\; l\ \mathrm{odd},\;P^+(l)\le31\\
      L(l)\ge h,\ (2al+1,R)=1}}
   \frac{(4/3)^{\,\omega(l)-\omega((a,l,R))}}{l^{1+1/r}}
               \left(1-\left(\frac{g(l)}{31}\right)^{1/r}\right),
    \qquad B=10^6.                                                   \tag{802}
$$
包括 $l=1$。这是从原四列**精确的放大定义**中只扣有限个非负差。所有被扣的 $l$ 均已在原表计过，且 $I_a(l)$ 就是分子的那次幂。对 $l>B$ 仍取旧乘数即可。再乘素数 $>31$ 时，已选的小因子和 $g(l)$ 都不变。因而各列的其余正递推，$q>251$ 的分组上界和更大 top 的处理原样可用。

## 2. 舍入和检查

整数单位 $U_*=2^{44}$。$t=\omega(l)-\omega((a,l,R))$，设
$$
   B_0=(4^t U_*)^r,\qquad C_0=3^{tr}l^{r+1}.
$$
对每项实扣整数为
$$
  \max\left(0,\left\lfloor (B_0/C_0)^{1/r}\right\rfloor-
                 \left\lceil (B_0g(l)/(31 C_0))^{1/r}\right\rceil\right).
$$
这是 (802) 的逐项下界。按 $\min(N,L(l))$ 记账，再作后缀和。每次加法和 $0\le\text{扣款}\le\text{原列}$ 逐项检查。后续仍取 (801) 向上舍入，按 NONZERO §3.2 的位宽和溢出检查。$l$ 用非降素因子序列生成，$l\le10^6$ 有 3839 个 $g(l)<31$ 的非零候选。

在 $R=105,\ u=4,\ N=40,\ P_{\rm end}=113,\ B=1000$ 的检验中，独立 Python 用试除得到 147 个候选，用纯整数上下幂检验实扣项，遍历 8610 个扣款格。对其余 624225 个局部幂次格，以模 $R$ 处的幂次周期直接作几何级数，检查最大差为 3 个整数单位（核法同 NONZERO §5）。全部 231 个尾组独立重算相同。主表总 CPU 时间 46.103 秒以内。

全表各片与 [NONZERO (446)](NONZERO.md) 的旧版逐一相较，偏差项含三笔大 top 完整价合计从 $.000013643770037606$ 降至 $.000006061091743519$ 以内。原均值平方上界仍取 $.000161048107975580$，用未显示的有理数合并，得到
$$
       \nu_1^*\le\boxed{.012927072356845}.                          \tag{803}
$$
该结论未用 ROTATION 的折减。

## 3. 与首轮、真前缀合并

仍用 §1 逐字的 GRH。在 [THREE §§7–8](THREE.md) 和 [PAIREDSIFT §8.4](PAIREDSIFT.md) 的 (12) 付款中，按 [TWOMARKS §6](TWOMARKS.md) 和 THREE §7，各自只用两族 $(Cd,C,C),([u,v],u,v),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,v],u,v),(\ell d,\ell,1),(u,u,1)$ 及交换两根分母的域，参数与每笔使用范围保持原状。有理素数的尾和（含 (715)）只用第一族 $(1,1,1)$。以下组合不另调用 GRH。

新旧全体历史、前缀 $2^{39}$、$J$、相应余表 $R'$ 和 $R_M$ 全取 [ROTATION (718)–(719)](ROTATION.md) 及 PAIREDSIFT §8 的原定义。列 $T_0$ 是对每个截断仍须证明的相应余表上界。只作以下替换。

1. 对第 3 至 29 片，保留 ROTATION 原先 (708)–(709) 所取均值，另一项换为本篇的偏差平方上界，再合成范数。第 30 片及更大 top 完全照旧。
2. 以 [TOPPAIR §5](TOPPAIR.md) 重算 $q\le31$ 前缀价，按 [SIGNENERGY §6](SIGNENERGY.md) 取 $s=2,3$ 的较小前缀价，方向折扣取空森林及同权集合。**在 (652) 中也可以这样做。** 事实上先按 (779)–(780) 对单片作两份独立终止坐标的并集估计，得到原单颗条件率乘积的非负加权和。对每个权分别作 (653)。读 3 的第一项按原折扣收全表的 Haar 放大价，第二项只余完全不读 3 的子表；后者可再放大成原来未扣权的子表，也可用已扣权的第一项的全表界，故两者取小。这里没有从实际并集的两个上界相减。首轮自身的新质量仍用 (732) 的原值。
3. 10、$J=46,47$ 取 combined 的 $(u,B)=(12,50)$ 和 (733) 的 7 个分支。01、$J=38$ 取 manyline 的 $(15,50)$，以 filter3 的 $(6,44)$ 界住不读 3 的子表，按 (734) 及 (733) 的 5 个分支。01、11 的 $J=46$ 用原 manyline $(12,50)$，不作首轮折减。$R_M$ 采用 $R=255255,P_{\rm end}=251,\delta=6$ 的 (717) 高价表，与 [PAIREDSIFT §8.4](PAIREDSIFT.md) 同样逐段取小。两种余表不可互换。

下表全部数字均向上取整，显示的是所有所用分支、且**含 $.4 T_0$** 的最大上界。每个 parity 可独立选一行。仍须验证四类余表才有 (12)；00 可沿用 PAIREDSIFT §8.4 的既有行。

|$c$|$J$|$R'$ 的 $T_0$|合计|$R_M$ 的 $T_0$|合计|
|:---:|---:|---:|---:|---:|---:|
|10|46|.0022|.039984234931816|.0022|.039966376026442|
|10|47|.0081|.039956848278684|.0082|.039979760548451|
|01|38|.0045|.039969502124245|.0038|.039959590947204|
|01|46|.0467|.039977424071188|.0460|.039993239656896|
|11|46|.0015|.039973876971218|.0014|.039980668602605|

## 4. 重放

从本目录执行。前置收据按 NONZERO §6.2、THREE §§7–8、PAIREDSIFT §8.4 和 SIGNENERGY §§5–6。第二次合成用到第 3 片，第一次仅到第 2 片。脚本在替换之前还会逐项核对原总表。收据的第 5 列为 0 或 6，分别指 $R'$ 或 $R_M$。

~~~sh
bash code/signvar.sh 105 113 4 1000 test
python3 -I -B -S code/signvar.py test 1000 | cmp - code/receipts/signvar_test.txt
bash code/signvar.sh 15015 251 12 1000000
cmp .work/signvar_15015_251_12_1000000.csv code/receipts/signvar_15015_251_12_1000000.csv
python3 -I -B -S code/signvar.py report 1000000 | cmp - code/receipts/signvar_report.txt
python3 -I -B -S code/signprice.py 3 1000000 | cmp - code/receipts/signprice3.txt
python3 -I -B -S code/signprice.py 4 1000000 | cmp - code/receipts/signprice4.txt
~~~
