# 在一个指定整数点检验混合阶的平方质量

本篇处理 [PROFILE §2](PROFILE.md) 中没有升共同幂时的平方和。把方向、重数和系数高度同时保留，得到双向判据。[JET_RECURRENCE](JET_RECURRENCE.md) 的 (JR6) 使用 a5c060179 修订版，本篇只用一次因子 $X-9$。这里的平方和可以充分控制零线的一阶量，**没有等同于 (9)**。若把所有方向和所有阶不加筛地送入，与真实素数的发散会冲突，见 §4。

## 1. 候选表（P-NTAIL-561 · PROVED）

令 $\ell=(g,k,r)$，其中 $g>1,k\ge1$ 均为奇数，$0\le r<g$，$D_\ell=gk$。取
$$
 {\cal P}_g=\{p>10^7:\ p\equiv3\bmod4\text{ 是素数},
                                  \ \operatorname{ord}_p25=g\}.
$$
可在任意预选的惰性素数子集上作同样检验。对 $p\in{\cal P}_g$ 取该标签的全部候选
$$
 T_{p,\ell}=\{t\in\mathbb F_p^\times:
       t^k=25^r,\quad t^j\notin\langle25\rangle\quad(1\le j<k)\}.
                                                                    \tag{AX1}
$$
表的构造只用 25。表内的指定点将用 9。准确地，
$$
  P_\ell=\prod_{p\in{\cal P}_g:\ 9\in T_{p,\ell}}p,\qquad
  \gamma_\ell=\ln P_\ell,\qquad
  X_{\cal A}=\sum_{\ell\in{\cal A}}\frac{\gamma_\ell^2}{D_\ell}
                                                                    \tag{AX2}
$$
对任意标签族 $\mathcal A$，按非负项取上确界。空积为 1。

**检验。** 模素数的乘法群为循环群。初等地，每个素数幂部取阶达到该部最大值的一个元素再取幂分离该部，乘起来得到阶为全群元素阶的 lcm 的一个元素。该 lcm 至少是群大小，因 $X^s-1$ 最多有 $s$ 个根。故若 $t$ 的阶为 $h$，其幂首次进入 $\langle25\rangle$ 的次数为 $h/(h,g)$。在 (AX1) 中
$$
              |T_{p,\ell}|\le k,\qquad
              h=kg/(r,g),\qquad [h,g]=kg .
$$
因为 $t^k$ 的阶是 $h/k=g/(r,g)$。不同标签在同一个 $p$ 的候选互斥。9 的阶为奇数且非零，故每颗 $p$ 给 9 恰一个标签。$g=1$ 不出现，因 $p\nmid24$。在 $(\mathbb Z/D_\ell)^2$ 上
$$
       9^A=25^B\bmod p\quad\Longleftrightarrow\quad
                 k\mid A,\quad B\equiv r A/k\bmod g                \tag{AX3}
$$
（$9\in T_{p,\ell}$）。从而是否同标签正是完整方向是否相同，且保持真实 [fibrekit](../../wave4/tools/fibrekit.py) 阶。每个 $\mathcal P_g$ 有限，由
$$
 \sum_{p\in{\cal P}_g}\ln p\le\ln(25^g-1)<g\beta,\qquad
          \sum_{\ell:\,g_\ell=g}\gamma_\ell<g\beta,\qquad
                         \beta=\ln25.                              \tag{AX4}
$$

对 $\mathcal A$ 中任意有限支撑的非负整数 $u_\ell$，给 (AX1) 的每个 $(p,t)$ 以厚度 $u_\ell$，忽略零权。设
$$
  W(u)=\Big\lceil\max\Big(16,\sqrt{\beta\sum_\ell D_\ell u_\ell^2},
                       \ \max_g\sum_{\ell:\,g_\ell=g}k_\ell u_\ell
                     \Big)\Big\rceil .
$$
权重取整不影响 $(p,X-t)^{u_\ell}$ 只依赖模 $p$ 的事实。则 [P558](JET_RECURRENCE.md) 的参数满足
$$
       m\le W,\qquad U\le\beta\sum_\ell D_\ell u_\ell^2\le W^2,\qquad
       g(X-9)=G_u:=\sum_\ell u_\ell\gamma_\ell.                      \tag{AX5}
$$
前二式用候选数、(AX4) 和 $u(u+1)/2\le u^2$。末式用 (JR1)。$g(X-9)$ 是对数，与整数阶 $g$ 分开使用。

## 2. 一致短向量问题（P-NTAIL-562 · PROVED）

设
$$
 Z=\sqrt{X_{\cal A}/\beta},\qquad S=\sup_u G_u/W(u),\qquad
 B=\sup_u\ \min_{\substack{F\in{\cal I}(u),\,\deg F<3W(u)\\F(9)\ne0}}
                   \frac{\ln\|F\|_1}{W(u)} ,
$$
其中 $\mathcal I(u)$ 为 (AX5) 的整式理想。内层非空由 P558，整数一范数保证最小值可取。$Z,S,B$ 均允许无穷大。有
$$
 \boxed{\quad \min(Z,Z^2)\le S\le Z,\qquad
          S-3\ln9\ \le\ B\ \le\ \max(9,S-1).\quad}                \tag{AX6}
$$
特别地，平方质量有限当且仅当存在一个固定高度常数，允许在**每一张表**上找到不消失的短向量。无需假设素数比厚度大，也无需各个共同周期能在同一大小的窗口或有大公因数。

等价的一个版本只检验极小式 $Q$。取任意 $\sigma\ge8$，$c=\sigma W$，每张表任选一个 [P559](JET_RECURRENCE.md) 的稳定长度。
$$
 \begin{split}
 Z\le\sigma+2&\ \Longrightarrow\
       \text{每张表每个稳定长度都有 }Q(9)\ne0 ,\\
 \text{每张表至少有一个稳定长度使 }Q(9)\ne0
        &\ \Longrightarrow\quad Z\le\sigma+3\ln9 .
 \end{split}                                                       \tag{AX7}
$$

### 2.1 线性化的上下界

$G_u^2\le X_{\cal A}\sum D_\ell u_\ell^2$，得 $S\le Z$。反之任取有限非空标签子表 $E$，$x=X_E$，取 $u_\ell=\lfloor T\gamma_\ell/D_\ell\rfloor$ 在 $E$ 上，其余为零，$T\ge1$。则
$$
 G_u\ge Tx-\sum_E\gamma_\ell,\qquad
        W\le T\max(\sqrt{\beta x},\beta)+17 .
$$
因为每个 $g$ 处 $\sum k_\ell u_\ell\le T\sum\gamma_\ell/g\le T\beta$。令 $T$ 增大得 $S\ge\min(\sqrt{x/\beta},x/\beta)$。取全部有限部分即得 (AX6) 第一个界。这是有显式见证的比较。若想超过 $s\ge0$ 且 $x>s\max(\sqrt{\beta x},\beta)$，任取整数
$$
       T>\frac{\sum_E\gamma_\ell+17s}{x-s\max(\sqrt{\beta x},\beta)}
$$
即足够。可把分子内求和用 (AX4) 上界。

### 2.2 恢复有界高度

每个允许的 $F$ 给
$G_u\le\ln|F(9)|\le\ln\|F\|_1+(3W-1)\ln9$。
故有 $B$ 下界。若 $Z$ 有限，可用 $S$ 取 $\sigma=\max(8,S-2)$。由 (JR7)，若 $Q(9)=0$，则
$$
      G_u/W\ \ge\ \sigma+\tfrac{15}8\ln9-1>\sigma+2,
$$
矛盾。这一式也直接给 (AX7) 上行。于是每张表存在 $F(9)\ne0$，次数 $<n\le3W$，对数一范数至多 $\sigma W+\ln(144 W^2)\le(\sigma+1)W$。末步 $W=16$ 用 $(8/3)^{16}>144\cdot16^2$，递增时右侧只乘 $(1+1/W)^2<8/3$。这证明 (AX6) 上界。若只知有一个稳定长度满足 $Q(9)\ne0$，则
$$
    G_u<\sigma W+\tfrac12\ln\!\left((81^n-1)/80\right)
                                 <(\sigma+3\ln9)W
$$
由 (JR7) 第二行。代 (AX6) 得 (AX7) 下行。当 $Z=\infty$ 时上下界按单调有限部分读。

### 2.3 用途和限制

若有明示 $B\le b$，则对 $D_*>1$，
$$
 \sum_{\substack{p:\ell(p)\in{\cal A}\\D_p\ge D_*}}\frac1{D_p}
   \ \le\ \frac{X_{\cal A}}{\ln^2 D_*}
   \ \le\ \frac{\beta(b+3\ln9)^2}{\ln^2 D_*}.                      \tag{AX8}
$$
因每个标签的 $\gamma_\ell^2$ 至少为各 $\ln^2 p$ 之和，$p>D_p$。对零目标，平方后需要 (AX3) 且每个模 $D_p$ 的解比例为 $1/D_p$。这直接适用于四类固定 targets 的 Haar 计数，不作历史条件下的密度承诺。即使全部 $h=g=D=3^a5^b$ 且 $b>0$，原 (9) 的同阶项仍按个数平方除以 $D5^b$ 再乘 inflation 及轮权，完整方向分开求平方不会给出这个界。非零目标、历史分布和 P-proj 的问题没有在这里解除。

## 3. 反查（P-NTAIL-563 · FINITE COMPUTATION）

本目录 `python3 -I -B -S code/axis_mass.py`。§1 的局部检验先在 $7\le p\le500$ 的 49 颗惰性素数上对全体 5759 个非零平方元检查首次进入、准确阶和所有标签（共 4972 个非空的素数与标签对）。再读 [COMPRESS §5–6](COMPRESS.md) 与 [HEIGHT §4](HEIGHT.md) 的 `native200.csv` 和 `native300.csv`。本次重做分解、试除素性、阶与方向，区间完整性沿用该两次 native 计算。原始 gcd 表重放见该两文。下表对 $p>10^7,\ D_p\le300001$，只取惰性。以 $25^r=9^k$ 作 baby-step giant-step，独立核对 (AX1) 与 (AX3) 的参数。最小 $(D,g,k,r,p)=(13791,13791,1,5316,10619071)$。

|数据|值或外向区间|
|---|---:|
|素数数、不同 $D$ 数、不同标签数|各 345|
|$h=g$、$k>1$ 各自个数|224、66|
|$X$|$[0.6400045696596566737407,\,0.6400045696596566737418]$|
|其中 $h=g$ 的 $X$|$[0.4026023046336763310811,\,0.4026023046336763310819]$|
|$\sum_p 1/D_p$|$[0.00217838151659383643,\,0.00217838151659383644]$|

按 [code/rms_window.py](code/rms_window.py) 的 $10^{-26}$ 定点区间，$\ln x$ 先除以 2 的整数幂，再用 $t=(x-1)/(x+1)$ 的 $2\operatorname{arctanh}t$ 奇次级数，余项上界 $4t^{105}$，全程向外。最后一行由有理数求和。另核 9 次 (AX6) 的取整方向 $T=10^j,3\le j\le11$，不对数值作外推。

## 4. 必须限制标签族（P-NTAIL-564 · NEGATIVE STRUCTURAL）

不加筛时即便把多项式的次数和高度常数任取为固定正数，也不能保证全部表都有不消失的式子。给出显式范围说明。取实 $y\ge2$，$s=1+1/y,\ M=\lceil e^{y^2}\rceil$，$P=10^7$。则
$$
 \sum_{\substack{P<p\le M\\p\equiv3\bmod4}}\frac1p
 \ \ge\ \frac49\ln(y/2)-(1+\ln P)-ye^{-y}.                      \tag{AX9}
$$
事实上 $\zeta(s)=\sum n^{-s}\ge y$ 由积分，模 4 非主实特征 $\chi$ 的 $L(s)=1-3^{-s}+5^{-s}-\ldots$ 在 $(0,1)$。因绝对收敛，展开有限 Euler 乘积并用总级数的尾部控制遗漏，即可取两者的乘积式。相除后
$$
 \ln y\le\ln(\zeta(s)/L(s))
 =-\ln(1-2^{-s})+\sum_{p\equiv3\bmod4}\ln\frac{1+p^{-s}}{1-p^{-s}}
 \le\ln2+\tfrac94\sum_{p\equiv3\bmod4} p^{-s}.
$$
末式用 $2t/(1-t^2)\le(9/4)t$ 对 $0\le t\le1/3$。删去小素数至多 $1+\ln P$，大于 $M$ 的总和至多 $\int_M^\infty x^{-s}\,dx\le ye^{-y}$。这是 (AX9)。

取全部 $D_\ell\le M$ 的标签。因 $D_p<p$，其 $X$ 至少是 (AX9) 右侧乘 $\ln^2 P$。若每张表存在次数 $\le aW$、对数一范数 $\le bW$ 的 $F(9)\ne0$，就有 $S\le a\ln9+b$，故 (AX6) 给 $X\le\beta(1+a\ln9+b)^2$。为得到严格反例，可取
$$
   y=2\exp\!\left(\frac94\left(
        3+\ln P+\frac{\beta(1+a\ln9+b)^2}{\ln^2 P}\right)\right).
$$
再用 §2.1 的显式 $T$ 取整数表即可。这里是真实模数的证伪。它不触及只含 3、5 的标签，也不触及大 top 可获额外因子的 (9)。
