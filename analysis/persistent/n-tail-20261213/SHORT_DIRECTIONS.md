# 固定低位后的三种求和

设 $p>5$ 为惰性素数，$h,g,H,D$ 依次为 9 的阶、25 的阶、二者最大值和最小公倍数。写 $D=Qr$，$q=P^+(D),\ Q=q^\nu,\ q\nmid r$。按升序读完整 prime-primary 块，两轴补到相同精度。全篇只看每步条件密度对新块 Haar 不超过 2 的任意过程 $P$，允许明知先前所有 targets。每个 $z_p$ 在各行固定。

## 1. 一个固定子格所收的全部素数（P-NTAIL-350 · PROVED）

取 $R\ge1$，固定正整数 $Q$。先不要求 $Q$ 为素数幂。设有限个不同 $p$ 对应的格
$$
       \Lambda_p=\{(i,j)\in\mathbb Z^2:9^{Qi}=25^{Qj}\bmod p\}
$$
指数为 $r_p\le R$，且全包含于同一个指数 $t$ 的整子格 $\Gamma\subset\mathbb Z^2$。那么
$$
              \sum_p\ln p\le1000 Q R^{3/2}/t .                    \tag{L5}
$$
只读协作者提出短向量的两种取法。这里直接用 Euclidean 长度，允许一条关系被多颗素数共用。

**证明。** 非空时 $t\mid r_p$。非零向量 $(i,j)$ 对应的整数
$$
 N(i,j)=|9^{Q i_+}25^{Q j_-}-9^{Q i_-}25^{Q j_+}|
$$
用 $i_\pm=\max(0,\pm i)$ 等。由唯一分解非零，且 $\ln N(i,j)\le6Q\|(i,j)\|_2$。指定这一向量的所有不同素数之积都整除 $N(i,j)$。

记 $\lambda$ 为 $\Gamma$ 最短非零向量 $w$ 的长度。任一指数 $l$ 的格中有长至多 $\sqrt{2l}$ 的非零向量，在 $[0,\lfloor\sqrt l\rfloor]^2$ 整点取同陪集的两点差即可。

* 若 $\lambda<t/\sqrt R$，每个 $\Lambda_p$ 都含 $(r_p/t)w$，因为商群阶为 $r_p/t$。只需把 $N(jw)$ 从 $j=1$ 收到 $\lfloor R/t\rfloor$，对数至多 $6 Q\lambda(R/t)^2<6 Q R^{3/2}/t$。
* 否则对每格取一条长度至多 $B=\sqrt{2R}$ 的向量。$\Gamma$ 内在半径 $B$ 圆盘中的格点数不超过 $(1+2B\lambda/t)(1+2B/\lambda)$。确实行列式 $\det(w,w')$ 是 $t$ 的倍数，因整基行列式绝对值为指数（也可先取水平最小正步长，再取最小正高度构成三角基）。每个值上的点相距至少 $\lambda$。用 $t/\sqrt R\le\lambda\le\sqrt{2t}$，展开得格点数至多 $100R/t$。每个非零点至多收 $6QB$，故得 (L5)。

恢复 $Q=q^\nu$，于是 $r_p=r$。令 $(x,y)=(2a+c_1,2b+c_2)$，均为奇模数上的双射。$z_p=0$ 时实际新块比例至多 $\mathbf1_{\Lambda_p}(x,y)/Q$，符号合格时等号，见 [PROJECTIVE (L1)](PROJECTIVE.md)。模 $r$ 该线由原始向量生成，模任意 $d\mid r$ 投影仍原始。若固定 $(x,y)\bmod d$ 与投影相容，则
$$
        \Lambda_p\subset\Gamma=\{w:\det(w,(x,y))=0\bmod d\},
        \qquad t=d/(x,y,d).
$$
因为相容的两个向量都在一条线上，且该行列式的像由 $x,y$ 生成。即使 $(x,y,d)>1$，也能按 (L5) 一次收下**所有**这样的素数。

## 2. 实际过程的逐项条件积分（P-NTAIL-351 · PROVED）

固定 $q$，令 $F=\sum_i f_i$ 为非负函数，$f_i$ 只读模 $r_i\le R$ 的两轴低位，允许不同标签的 $r_i$ 相同。令 $k\ge1$ 为整数。取低位所有这些 $r_i$ 的公倍数 $L_*$，只用已读块。令 $G_*=(x,y,L_*)$。对 $L\mid L_*$ 且 $L\le R^k$ 定义
$$
 U=\max_{1\le l\le R^k}\#\{d\mid l:d\le R\},\qquad
 \mathcal H_L(x,y)=
 \sum_i 2^{\omega(r_i/(r_i,L))}
       \mathbb E_{\rm Haar}(f_i\mid (x,y)\bmod L).
$$
这里 $l,d$ 是正整数，$\omega$ 数不同素因子。若在 $(x,y,L)\le M$ 时总有 $\mathcal H_L\le Z$，且 $M\ge1$，则
$$
               \mathbb E_P\mathbf1_{G_*\le M} F^k\le Z^k.          \tag{L6}
$$
无截断时只需对所有状态验证同一假设。

**证明。** 展开有序元组 $(i_1,\ldots,i_k)$，记 $L_j=[r_{i_1},\ldots,r_{i_j}]$，$L_0=1$。保留全部前缀 $(x,y,L_j)\le M$，去掉其余限制。对这个元组，按涉及的素数块逐个以 2 控密度，其它块按原核逆向积分，得 Haar 乘 $2^{\omega(L_k)}$。此因子至多是各步 $2^{\omega(r_{i_j}/(r_{i_j},L_{j-1}))}$ 之积，因为初次出现的素数必被收费。现在从最后一项退掉，先丢掉该步的截断，给定模 $L_{k-1}$ 条件，前面因子及截断不变。求和 $i_k$ 至多 $Z$，反复后即得 (L6)。全程未把实际核在条件于未来好事件后当成有界密度核。

### 2.1 零线的两种界

记 $J(r)=r\prod_{\ell\mid r}(1+1/\ell)$，原始线条数见 [ANGLE_MOMENT §1](ANGLE_MOMENT.md)。给定模 $L$ 和一条模 $r$ 的线，令 $d=(r,L)$。条件概率是 0 或 $d/r$，因为相容时模 $d$ 该点恰有 $r/d$ 个线上提升，而所有点有 $(r/d)^2$ 个提升。这是 Haar 的计算。

第一种情形，$Q$ 固定，$R/e<r\le R$，所有 $\ln p\ge T>0$，取 $f_p=\mathbf1_{\Lambda_p}/Q$。按 $d$ 分组，用 §1 的 $\Gamma$ 及 $(x,y,d)\le M$，得到
$$
        Z=3000 M\sqrt R\,U \max_{r\le R}2^{\omega(r)}/T .         \tag{L7}
$$
每组先按 (L5) 求对数，再除以 $T$，最后乘 $ed/(QR)$。

第二种情形，给每一方向非负权 $w_{r\theta}$，取 $f_{r\theta}=w_{r\theta}\mathbf1_\theta$。令 $B_0=\sum w_{r\theta}^2/r$，则可取
$$
               Z^2=B_0 M R(1+\ln R)^4 U .                         \tag{L8}
$$
确实，写 $g_0=(x,y,d)$。相容线数是 $J(r)/J(d/g_0)$，因为模 $d/g_0$ 必须是 $(x/g_0,y/g_0)$ 的方向，且每一方向投影的纤维等大。此数至多 $r(1+\ln R)M/d$，由 $\prod(1+1/\ell)\le\sum_{m\le R}1/m$。对 $\mathcal H_L$ 作一次 Cauchy，除 $B_0$ 之外的因子为
$$
 \sum_{d\mid L,\ d\le R}\sum_{r\le R,\ (r,L)=d}
              4^{\omega(r/d)}\frac{d^2}r\frac{J(r)}{J(d/g_0)}.
$$
每个 $d$ 至多收 $M d(1+\ln R)\sum_{m\le R/d}4^{\omega(m)}$。用 $4^{\omega(m)}\le\tau_4(m)$，有序四因子分解先对前三个求倒数，得 $\sum_{m\le Y}\tau_4(m)\le Y(1+\ln Y)^3$。这就证明 (L8)。新素数的膨胀只在 $r/d$ 上收费，此处可以用平均。

### 2.2 非零目标的三个整除计数

固定 $Q$、两轴的排列、较短的 $q$ 部 $t\mid Q$，令两轴阶依次为 $Q u,t v$，$[u,v]=r\le R$。这里 $u,v$ 是去掉 $q$ 部的阶，较长的 $q$ 部所在轴未必有较大的全阶。只对 $z_p\ne0,\ p>(hg)^{2/3},\ \ln p\ge T>0$ 者求和，$f_p=\tau_p$ 取实际新块比例。无须限制 $G_*$，可取
$$
          Z=160 U(1+\ln R)^{4/3}\,R/(Q^{1/3}T) .                 \tag{L9}
$$
为证此式，固定 $d=(r,L)$，写 $u'=u/(u,d)$，$v'=v/(v,d)$。给定模 $L$ 并在 Haar 下无条件放开新块，两轴实际均匀跑过大小 $Q u',t v'$ 的两个乘法子群陪集，由 CRT 及阶的定义即得。用 [COSETS (C1)](COSETS.md) 的 $s=1$，因 $p>(Qt u'v')^{2/3}$，条件命中率至多 $5(Qt u'v')^{-2/3}$。

对这个 $d$，设 $W=1+\ln R$。有
$$
 \sum_p\frac{\ln p}{Q (u')^2}\le4d W^2,\quad
 \sum_p\frac{\ln p}{t (v')^2}\le4d W^2,\quad
 \sum_p\frac{\ln p}{Qt}\le\frac{4R^2}{Qd}.                        \tag{L10}
$$
第一式按 $(u,d)=h_0\mid d$ 与 $u'$ 求和，底数为 9 或 25，相应全部不同素数整除该底数的 $Q h_0 u'$ 次幂减一。故代价至多 $4\sum_{h_0\mid d}h_0\sum_{u'\le R}1/u'\le4dW^2$。第二式同理。第三式用第二轴全阶整除 $tr$，对 $d$ 的倍数 $r\le R$ 收 $4tr$ 即可。

取 (L10) 三个非负表的 Hölder 积，得到 $\sum_p(\ln p)(Qt u'v')^{-2/3}\le4W^{4/3}(dR^2/Q)^{1/3}$。对奇数 $m$ 有 $2^{\omega(m)}\le8m^{1/3}$，只有 $3,5,7$ 需额外常数。故膨胀至多 $8(R/d)^{1/3}$，乘前面的 $5/T$ 再收 $U$ 组即得 (L9)。不要求各颗在给定低位后仍然同概率，更未用一个完整周期上的稀疏率代替子陪集上的稀疏率。

### 2.3 数值反查

`python3 -I -B -S code/low_direction.py`。用 fibrekit 取 $5<p\le1201$、$r\le55$ 的 97 颗，枚举全部 $d\mid r$ 的投影坐标，1112 次向量整除，连同 5 个自造子格有长向量分支 614 次、短向量分支 388 次。$45,63,105$ 的约数及全部原始方向表核对了 2897 组条件 Haar、48 组一至六阶矩。$5<p\le211$ 的惰性素数上全部四类、非零 targets、$d\mid r$ 上的 87356 个非空投影，包含两轴模数不同的 37242 个，逐个核 (C1) 及适用的常数 5。扩至 1103，134 组核 (L10) 的宽常数版本，以 bit length 向上放大对数。

## 3. 对整个面板统一的三个门槛（P-NTAIL-352 · PROVED）

对每颗素数定义以下整数和实数。本节 $a$ 仅指对数层，不作指数坐标。
$$
 \begin{gathered}
 a=\lceil\ln r\rceil,\quad R=e^a,\quad
 s=\lfloor\log_2\nu\rfloor,\quad A=2^s,\quad
 j=\lfloor\log_2\lfloor\ln q\rfloor\rfloor,\quad X=2^j A,\\
 n=\max(a,\lceil\ln(2X)\rceil),\quad b=\ln n,\qquad
 B=b-3\ln b,\quad W_0=n/B,\quad \beta_q=1+\lceil\ln\ln q\rceil .
 \end{gathered}
$$
仅在 $b\ge40$ 时使用。$q\ge3$ 保证 $j\ge0$，$X\le\ln Q<4X$，$R/e<r\le R$ 包括 $r=1$。取任意有限面板的任意子集，每颗满足下表中相应的条件。**非零行均要求 $p>(hg)^{2/3}$。**

|条件|$X<10a$|$X\ge10a$|
|---|---|---|
|$z_p=0$|$\ln p\ge\sqrt R\exp((\ln b+7)W_0)$|$\ln p\ge\sqrt{AR}\exp((\tfrac12\ln b+3)W_0)$|
|$z_p\ne0$|$\ln p\ge RQ^{-1/3}\exp((\ln b+6)W_0)$|无其余条件|

将此表记为 **(L11)**。记这些标签在真实 top 新块的条件并比例为 $\alpha_q$，则
$$
             P\big(\exists q:\alpha_q>10^{-8}/\beta_q^2\big)
                         <2^{-139}.                             \tag{L12}
$$
没有逐颗要求做素因数分布假设。例如 $X<10a$ 时 $n=a$，若 $\ln Q\ge3a+3(\ln b+6)W_0$，则非零行的门槛已至多 1。零行右栏中当 $n$ 由 $\ln X$ 主导，损失指数只含 $\ln n$ 和 $\ln\ln n$ 的比值。仍然不能从 $p>2D$ 推出全表。

### 3.1 截断约数及费用

在 (L6) 取 $k=\lceil32 b\rceil$，$M=2^{300}$。有
$$
 \ln U\le(\ln b+4.7) W_0,\qquad
 \max_{m\le R}\omega(m)\ln2\le0.71 W_0.                         \tag{L13}
$$
给定 $l\le R^k$，将其素因子按 $Y=n/b^3$ 分小大，$\ln Y=B>b/2$。小素数部分至多 $(1+kn/\ln2)^Y$ 种，对数至多 $2n/b^2$，用 $k\le33 b$。对大素数部分，取 $\sigma=\ln(33 b)/B$，数到 $R$ 的正约数个数至多
$$
       e^{a\sigma}\prod_{\ell\mid l,\ \ell>Y}(1-\ell^{-\sigma})^{-1}.
$$
因这样的素数至多 $ka/B$ 个，每个对数至多 $1/(33 b-1)$。用 $2/b+\ln33+33b/(33b-1)<4.7$ 即得第一式。第二式至多 $(Y+a/B)\ln2$，由 $\ln2+1/b^2<0.71$。所有数值比较从 $b=40$ 用单调性。

以 $(q,s,a)$ 为组，每组零和非零各给
$$
         \eta=10^{-12}(a+1)^{-2}(s+1)^{-2}(j+1)^{-2}.
$$
有 $\ln\eta^{-1}\le40+6b$，因 $s,j\le2n$。对每个 $q$ 两种的合计小于 $10^{-8}/\beta_q^2$，用 $\sum_{i\ge1}1/i^2<2$ 和 $\beta_q\le3(j+1)$。全局坐标的公因数超过 $M$ 由 [ANGLE_MOMENT (A1)](ANGLE_MOMENT.md) 一次收费 $<2^{-140}$。下面算每组实际比例和 $F>\eta$ 且该组低位公因数至多 $M$ 的概率。用 (L6)，每个组只需在相应前缀验证 $Z$。

### 3.2 $X<10a$ 的部分

此时 $n=a$，否则 $n\le\ln(20n)+1$。固定 $(q,s,a)$，$A\le10n$。分 $\nu\in[A,2A)$ 后，零目标用 (L7)，至多 $A$ 项。非零用 (L9)，每个 $\nu$ 至多 $2(\nu+1)$ 个轴次和短阶。取相应表内门槛作 $T$，允许每项不同。$\mathcal H_L$ 是线性和，代入 (L13) 得两种均有
$$
              \ln(Z/\eta)\le -1.3 W_0+500+12b\le-1.2 W_0.
$$
具体地零目标的指数差为 $4.7+0.71-7=-1.59$，其余因子为 $3000M A/\eta$。非零的指数差为 $4.7-6=-1.3$，其余因子至多 $640 A^2(1+n)^{4/3}/\eta$。$500+12b\le0.1e^b/b$ 在 $b\ge40$ 成立。由 (L6) 和 Markov，概率均至多 $e^{-38n}$。同一 $(a,s,j)$ 下 $q$ 至多 $e^{2X}\le e^{20n}$ 个。

### 3.3 $X\ge10a$ 的部分

此时 $X\ge10n$，在 $n=\lceil\ln(2X)\rceil$ 的情形用 $X>e^{n-1}/2$。

对非零，给定全部低位后，固定 $\nu$、轴次和 $t$。按 (L10) 第三式取 $d=1$，因 $\ln p\ge1$ 至多 $4tR^2$ 颗。实际高部两陪集大小为 $Q,t$，由 (C1) 总比例至多 $20 t R^2(Qt)^{-2/3}\le20 R^2 Q^{-1/3}$。全组合计至多 $80 A^2 e^{-2X/15}<\eta$，用 $2\ln A\le2\ln X$，$X\ge10e^{40}$ 且 $40+6\ln n\le40+6\ln X$。

对零，按 [ANGLE_MOMENT §2](ANGLE_MOMENT.md) 的原证明可用 (A3)。说明放大 $R$ 的合法性。原文 $X$ 取 $A\lfloor\ln q\rfloor\ge X$，把 $\nu$ 切为四个长度 $A/4$ 的段，各段第一指数为 $t_0$，在非空段 $Z_0^2$ 即总类数平方根上取整再平方，至多 $8R^4 q^{A/2}$。原先 $R\le X^2$ 只用来保证 $q^{t_0}\ge1200(42Z_0)^2$。这里
$$
        q^{A/2}/R^4\ge e^{X/2-4a}\ge e^{X/10}>2\cdot10^7,
$$
故仍成立。每个 $\nu,r,\theta$ 用这组选中素数的乘积 $P_{\nu r\theta}$。该证明先按每段给平方和 36，再对 $\nu$ 用 Cauchy，故仍有
$$
 \sum_{r,\theta}\frac1r\left(\sum_{\nu=A}^{2A-1}
       \frac{\ln P_{\nu r\theta}}{\nu q^\nu}\right)^2\le144/A.
$$
零线的总表权 $w_{r\theta}=\sum_{p\text{ 在该行}}1/Q$，按方向合并各 $\nu$。因 $\nu<2A$ 且 $\ln p\ge T$，$B_0\le576 A/T^2$。代 (L8) 和 (L13)，得到
$$
 \ln(Z/\eta)\le -0.65 W_0+\ln(24\sqrt M (1+n)^2/\eta)
                 \le-0.6 W_0.
$$
对数正项至多 $500+12b\le0.05e^b/b$。每组概率至多 $e^{-19n}$。

剩下要限制危险的 $q$。若有一状态零线和大于 $\eta$，则 $\sum_{p\text{ 在组内}}\ln p/Q>\eta T$。所有这些素数均整除 $G(D)=\gcd(9^D-1,25^D-1)$，所以某个实际出现的 $D=Qr$ 有
$$
               \log_3 G(D)\ge\epsilon D,\qquad
               \epsilon=\eta T/(2AR^2).
$$
否则用 $\sum_{r\le R}r\le R^2$ 得总和至多 $\eta T(\ln3)/2$。这些 $D$ 落在 $[e^X,e^{5X}]$，每个只决定一个 top。用 [DIFFERENCE (D6)](DIFFERENCE.md) 的至多 $10X$ 个二进窗，$\epsilon>2$ 时为空，其余情形对每个 $(a,s,j)$ 只有
$$
        10X\cdot4096\,(2 A R^2/(\eta T))^4\le e^{10n}
$$
个可能的 $q$。末步用 $T\ge\sqrt{AR}$，取对数至多 $9n+180+24b$。这里没有对 $G(D)$ 的单点节省作假设。

### 3.4 求和与核验

每个整数 $n$ 的三元组 $(a,s,j)$ 至多 $(2n+1)^3$ 个。两栏合计不超过
$$
    \sum_{n\ge e^{40}} (2n+1)^3 (2 e^{-18n}+e^{-9n})<2^{-300}
$$
（被 $\sum_{n\ge100}e^{-4n}$ 控制）。加上全局公因数的费用即 (L12)。`code/low_direction.py` 的 `scales` 在 $b=40,41,70,512,1000,10000$ 取外向有理区间验 (L13) 各项和矩的倍率。小整例没有到达 (L11) 的起点。

## 4. 同一过程中的余集（P-NTAIL-353 · CONDITIONAL）

**假设 $S_{\rm dir}$。** 对每个 $c\in\{0,1\}^2$ 和整数 $N\ge1$，取 $p>4\cdot10^9,\ p\equiv3\bmod4,\ 300001<D_p\le N$，在该类存在一个 $z_p\in\mathbb F_p$ 同时不通过 [INDEX_FLOW §5](INDEX_FLOW.md) 三项、[TWO_INDEX (B17)](TWO_INDEX.md)、[NEWTON_BOX (U13)](NEWTON_BOX.md) 和 (L11) 的全部素数，其真实阶对重数记 $v_{c,N}$。要求
$$
       \mathcal Y(v_{c,N})+2\sum_x L_{A_{4,*}}(x)v_{c,N}(x)
                      \le 0.038818519988250877.                   \tag{L14}
$$
核与一端和为 [SHAPES (Y3)](SHAPES.md)、[WEIGHTED (W5)](WEIGHTED.md)，(U13) 的 $P_\Lambda$ 用完整同核素数集。假设至此结束。**$S_{\rm dir}\Rightarrow(\mathrm N)$。尚未证明 (L14)。**

**证明。** 给定整个有限面板、parity 及实际固定 targets。扩充面板及普通 $V$ 的办法同 (B18)。若一颗在该类存在不通过的目标，无论实际目标为何均可收普通费。其余按实际目标顺序用原测试、(U13)、(L11) 中的首个。普通组 $B_V\le0.044$ 仍包括与 $A_{4,*}$ 的全部有序交叉。

(U13) 的真实并费 $<2^{-380}$，不进入核。对 (L11) 每个 top 给 $10^{-8}/\beta_q^2$ 的新强制比例。只用已读状态计算该组实际新块并比例，未超支就强制删除整个组，超支就整组交给 (L12) 的低位例外。停后仍做此举。所有概率均在同一实际过程上。小轮有
$$
   (0.78+0.219)\delta_q+1/25000+10^{-8}<\delta_q.
$$
$q>4\cdot10^9$ 时，$1/6+1/25000+2/(4\cdot10^9)+10^{-8}<0.167$，$0.219/2+1/20+0.167<1/3$。在 $q>Q_*$ 处原有 (B18) 的高轮费用系数加上新强制项仍满足
$$
  1/25000000+2^{-22}+6\cdot10^{-8}<10^{-6}.
$$
故原有的停止、分位及 (D6) 实际历史界全适用。原 $2^{-88}$ 换为 $2^{-87}$，总价仍小于 $0.99961$。不用将任何一种改变核后的概率重新解释成独立事件。避点是对这一共同面板的单点，投影回原环面即可。

`python3 -I -B -S code/low_direction.py` 的 `budget` 核四项阈值及总价有理上界 $0.99960489825914$。这里的上界只在 (L14) 下使用。有限部分和原阈值不动，重放见 [RESERVE §2](RESERVE.md) 与 [SMOOTH §5.4](SMOOTH.md)。
