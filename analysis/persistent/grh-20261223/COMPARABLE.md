# 分母有整除关系时的全尾判据（P-GRH-60、126 续，CONDITIONAL）

## 1. 删去不可比的两个分母

> 对每个正奇数 $M$ 和每对正因子 $u,v\mid M$ 满足 $u\mid v$ 或 $v\mid u$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $K_{M,u,v}=\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇的归约只用所列第一族数域。与 [LINEARSPECTRUM (2283)](LINEARSPECTRUM.md) 的区别是对两颗不同候选作双线性检验，单颗只取一次项。这保留同一低位上的所有对，且允许舍去 $u,v$ 互不整除的域。不作分裂指示的舍入。

取所有 $2^{41}<N=2M+1\le Y$，$M$ 正奇，仍排除 $N$ 是完全幂。定义 [SPHERE (2273)](SPHERE.md) 中的 $\mathcal Z^0_{M,u,v}$，**取 $L(M)=0$**。这是无校准常数的版本，核依旧按 (2277) 构造。仅使用该次的 $\zeta_{K_{M,u,v}}$ 的 GRH，高度 $11\lceil\lg N\rceil$ 外仍须 GRH。

对形式指标 $x,y\mid M$，置
$$
 C=(x,y),\qquad h=M/x,\quad g=M/y,\quad D=M/C=[h,g],\quad
  a=x/C,\quad b=y/C,\qquad (a,b)=1,\quad ab\mid D.
$$
用 [BARE (1608)](BARE.md) 和 [LINEARSPECTRUM §1](LINEARSPECTRUM.md) 的 $q,Q=q^{v_q(D)},r=D/Q,I,\kappa_q,J$。若 $D\le300001$，本行的向量与标量均为零。否则定义
$$
 \psi(t)=\begin{cases}
              t^{4/3}/2&0\le t\le1,\\
              1-t^{-4/3}/2&t\ge1,
           \end{cases}
 \qquad
 G(D,a,b)=1+\frac{41}{16}D^{1/3}
                    \left(\psi(a/\sqrt D)+\psi(b/\sqrt D)\right).     \tag{2290}
$$
取向量 $X_M(x,y)$，仅在 $(q,e),\ e\mid r$ 上非零，另取标量 $l_M(x,y)$，
$$
 X_M(x,y)_{q,e}=\sqrt{\kappa_q J(e)}\,I(r)G(D,a,b)/D,\qquad
 l_M(x,y)=\frac{\kappa_q I(r)}{D Q}G(D,a,b).                         \tag{2291}
$$
对向量、标量均按 (2282) 的 $H^\Delta$ 取二重 Möbius 差分。令
$$
 \begin{split}
   (X^z_M,l^z_M)&=\sum_{\substack{u,v\mid M\\u\mid v\ \text{或}\ v\mid u}}
            (X_M^\Delta(u,v),l_M^\Delta(u,v))\,\mathcal Z^0_{M,u,v},\\
   \mathcal Q^z(Y)&=\sum_M l_M^z+
                        \sum_{M\ne M'}\langle X_M^z,X_{M'}^z\rangle .
 \end{split}                                                       \tag{2292}
$$
后一和有序。**一个充分条件**是
$$
    \boxed{\quad\mathbf S_{\rm GRH}^{\rm div}\colon\qquad
             \liminf_{n\to\infty}\mathcal Q^z(2^n)\le.02623338 .
          \quad}                                                   \tag{2293}
$$
在开头假设下，若 (2293) 成立，则在原 schedule C 下，对每个有限面板的同一全体历史、每颗一次指定的目标和每个固定 parity，有 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的新集费用小于 $1/25$。因此有 (N)、LP，再加 A2 和 V 则有 [REPORT §3.1](REPORT.md) 的密度结论。没有证明 (2293)。

## 2. 为什么只需这些域

对 $x_1,y_1\ge0,\ x_1 y_1\le1$，
$$
          (x_1 y_1)^{2/3}\le\psi(x_1)+\psi(y_1)\le1.               \tag{2294}
$$
两者均小于 1 时用算术几何平均。若 $x_1\ge1$，写 $z=y_1^{2/3}\le x_1^{-2/3}$，则 $x_1^{2/3}z-z^2/2$ 递增，最大值 $1-x_1^{-4/3}/2$。右端不等式也在 $x_1y_1=1$ 时达到。代入 $x_1=a/\sqrt D,y_1=b/\sqrt D$，于是
$$
        1\le\Gamma\le 1+(41/16)(ab)^{2/3}D^{-1/3}\le G(D,a,b)
                                     \le 3D^{1/3}\le\sqrt D .
$$
这里 $D>300001$，且 (1608) 的 $k=ab$。虽然 $\Gamma$ 混合了两个轴，上界 $G$ 给定 $D$ 后只含两个单轴函数之和。

具体地，任意只依赖 $(C,x)$ 的表达式都可由事件 $(C,x)=(C_0,x_0)$ 线性生成。其指示恰为
$$
 \sum_{i\mid M/x_0,\,j\mid M/C_0}
        \mu(i)\mu(j)\ \mathbf1_{[x_0i,C_0j]\mid x}\mathbf1_{C_0j\mid y}.
                                                                    \tag{2295}
$$
每一项的第二个分母整除第一个，$(C,y)$ 同理。由反演的唯一性，(2291) 两个差分在其余 $(u,v)$ 上都为零。$\Gamma$ 的原差分没有这个消失结论。若 $M=\prod\ell^k$，每一候选最多用 $2\prod\binom{k+2}2-\prod(k+1)$ 个域，代替 $\prod(k+1)^2$ 个。例如 $M$ 为 $s$ 个互异素数之积，上界占比 $2(3/4)^s-2^{-s}$。

## 3. 先分开对角线再估算

$X_M^*,l_M^*$ 在真素数上用真实阶代入 (2291)，在其它位置取零。用它们定义 $\mathcal Q^*(Y)$，即 (2292) 第二行去掉两个上标 $z$ 而改用 $*$。全是真非负项。给定截断，取任意实际面板。新集在 $2^{41}$ 之后到 $Y$ 的 (12) 费用至多 $\mathcal Q^*(Y)$。证明如下。

* 两颗不同的素数在同一轮的贡献按 [CAPPED (184)](CAPPED.md)、[UNIFORM (173)](UNIFORM.md) 及 [BARE §2.1](BARE.md) 的共同低位计算，以 $G$ 代 $\Gamma$。在 $e_0=(r,r')$ 上对两个投影作 Cauchy，只在 Haar 下用条件独立，原 (4) 收 $I([r,r'])$。所得上界正是 $\langle X_M^*,X_{M'}^*\rangle$，因为 $\sum_{e\mid e_0} J(e)=e_0/I(e_0)$。不同轮无该项。
* 同一颗在本轮的 Haar 条件比例 $\tau_p$ 至多 $1/Q$。因为两个轴至少一轴有完整 $Q$，固定另一轴时该轴至多一解。并且整周期比例至多 $\Gamma/D$，用 (184) 的 $l=1$。因此 $\kappa_q\mathbf E_P\tau_p^2\le\kappa_q I(r)G/(DQ)=l_M^*$，其中 $P$ 是新旧全体历史。这个界只有一次 $G$。若直接取 $\|X_M^*\|^2$，会多付 $G$ 倍，尤其在只有一个大缺阶因子的行上可能很贵。

没有依赖后续窗口的删点。P208 排除了所跳过的小阶与真素数相交。对角线和有序异对覆盖整个并集平方上界。

## 4. 不舍入时的总误差

每个正式非零行上，$\kappa_q I(r)\le 2^{\omega(D)}\le 2D^{1/3}$，后式只须检验奇素数 $3,5,7$ 的乘积。由 (1809) 同样的恒等式，
$$
  \|X_M(x,y)\|_\infty\le\|X_M(x,y)\|_2
         =G\sqrt{\kappa_q I(r)/(DQ)}\le 3\sqrt{2/q}<3,
   \qquad l_M(x,y)\le1.
$$
而 $G\le\sqrt D$ 又给出 $\|X_M(x,y)\|_1\le\sqrt{\tau(M)2^{\omega(M)}}$，此处 $\tau(M)$ 为约数个数。两者的差分后绝对和（向量取一范数）均至多
$$
 \prod_{\ell^k\Vert M} (2k+1)^2\sqrt{2(k+1)}\le160M .
$$
除以 $\ell^k$ 后，$\ell\ge5$ 从 $k=1$ 起递减，$\ell=3$ 的最大值在 $k=2$。只有至多 17 的奇素数要计，故乘积之比至多 $(18^6/255255)(25/27)\sqrt{3/2}<160$。

用 (2274)，与 (2285) 同一层和按 $160/24$ 放大，有
$$
      \sum_M\|X_M^z-X_M^*\|_1 <\eta,\qquad
      \sum_M|l_M^z-l_M^*| <\eta,\qquad \eta=2^{-40}.
$$
这只用了 (2295) 允许的域。对任一坐标，令 $z=\sum_M X_M^*(q,e)$。则 $z^2\le\mathcal Q^*(Y)+3z$，因为留在该坐标的对角平方和至多 $3z$；故 $z\le3+\sqrt{\mathcal Q^*(Y)}$。将两个误差交叉相乘得到
$$
          |\mathcal Q^z(Y)-\mathcal Q^*(Y)|
                    \le (7+2\sqrt{\mathcal Q^*(Y)})\eta+\eta^2 .    \tag{2296}
$$
这里没有用未截顶的对角平方总和有界。右边作为自变量 $\mathcal Q^*$ 的函数，从 $.026233381$ 起导数小于 1。在该点从 $\mathcal Q^*$ 减掉右边仍严格大于 $.02623338$。故 (2293) 和 $\mathcal Q^*$ 单调性推出所有有限面板的后段平方费用至多 $.026233381$。最后用 [FRONT §6.12](FRONT.md) 的前缀，$\sqrt{.001446490823011}+\sqrt{.026233381}<.2$，由 (12) 得证。


## 5. 局部核验

本目录运行

~~~sh
set -euo pipefail
python3 -I -B -S code/cmpverify.py | cmp - code/receipts/cmpverify.txt
~~~

对六个 $M$ 的 68239 对因子，先取任意的整数试函数只依赖 $(C,x)$ 或 $(C,y)$，不按 (2295) 生成，直接作双重反演。39662 对不可比分母的系数均为零，另作 1874 次复原。在 $D>300001$ 的 61343 项，(1608) 原 $\Gamma>1$ 有 27554 项。以整数根对 (2290) 向上取整，逐点检验与 (1608) 的大小关系。另核 §4 的常数，包括最后两个端点的严格性。

## 6. 真素数表（P-GRH-84 续，FINITE COMPUTATION）

### 6.1 $2^{41}<p\le2^{43}$，$q\le241$

直接计算 (2292) 用真 $X^*,l^*$ 的版本，只限表内 top 和两窗，含异窗的两种次序。没有加任何先前前缀项。沿用 [FOLD §4.3](FOLD.md) 的实际阶支撑和 [CELLBUDGET §7.4](CELLBUDGET.md) 的 $\Gamma$ 原表作对照。单位 $10^{-18}$，下端下取，上端上取。末列是如果单行也按 $\|X^*\|^2$ 计的整个费用上界。

|$q$|颗数|$\Gamma>1$|异对上端|一次对角上端|$\mathcal Q^*$ 下端|上端|全平方上端|
|---|---:|---:|---:|---:|---:|---:|---:|
|3–31|24601|20|1324025737313|8711941432|1332711110872|1332737678745|38167298569097|
|37–97|1499600|840|3073042152736|398200488648|3469444952249|3471242641384|1742567804751578|
|101–241|20596654|6622|26617551526326|2668373175646|29270348299357|29285924701972|13601367644225924|
|合计|22120855|7482|31014619416374|3075285605726|34072504362479|34089905022099|15382102747546598|

全平方下端 $15382081693741502$ 已大于 $\mathcal Q^*$ 上端的 451 倍。$\Gamma$ 原全平方上端只有 $7494028255655$。所以消去不可比分母时要核异对中的损失，但不能把本颗同样粗放大再平方。表内 $\mathcal Q^*$ 是上包费用，不是真实筛历史的下界。

**算法。** 在每颗上以 $A=2^{12}$ 为单位，夹住 $2D^{1/3}\psi(a/\sqrt D)$。若 $a\le\sqrt D$，该量为 $(a^4/D)^{1/3}$；否则为 $2D^{1/3}-((D/a)^4/D)^{1/3}$。以整数立方核相邻两端，减法异向。$b$ 同理，所以 $32A G$ 的两端均为整数。对 $w=2^{64}I(r)G/D$ 取向外整数端点。在 $(q,e)$ 按 $e\mid r$ 聚合。每一端分开算
$$
 T=\sum_e 2^{20}J(e)\Big(\sum_{e\mid r}w\Big)^2,\qquad
 D_0=\sum_p 2^{20}(r/I(r))w^2,\qquad W=\sum_p 2^{32}w/Q .
$$
$W$ 逐颗再沿同向舍入。每个 $q$ 收 $\kappa_q((T-D_0)2^{-148}+W2^{-96})$。**同一端的 $T$ 减同一端的 $D_0$**，两项用同一批舍入后的 $w$，差恰为非负异对多项式。故这个差关于每个 $w$ 单调。若按 $T$、$D_0$ 两个独立区间相减，在末列很大时会损失精度。

立方根初值由 long double 取，随即用无符号 128 位整数修正和验证。根号内 $x=\min(a,D/a)<2^{21}$，故 $x^4 A^3<2^{120}$，根的相邻立方小于 $2^{124}$。$32A G$ 上端经检查小于 $2^{34}$，权分子小于 $2^{118}$；分母的 3 次幂部分不超过 $3^{10}$，再乘 $32A D$ 小于 $2^{75}$。约数与大整数的算法和进位检查用 [cost39.cpp](code/cost39.cpp)。[cmpcost.py](code/cmpcost.py) 逐段读另一份按低位最大素因子聚合的收据，行数、约数访问数、非空格数、原 $\Gamma$ 的 $T,D_0$ 均须整数相等。$q\le7$ 的全部 23 颗再用 fibrekit 从头求阶，枚举 485 个同轮有序对，绕过 $J$ 卷积独立检查全部 15 列。

**重放。** 先按 FOLD §4 构建到第 4096 块的输入，按 CELLBUDGET §7 生成对应收据。最慢一批 CPU 524 秒内，墙钟 1934 秒内，峰值 770304 KiB。本目录运行

~~~sh
set -euo pipefail
for s in 0 1 2 3;do
  bash code/cmpcost.sh "$s"
  f="cmpcost_${s}_0_1.raw"
  cmp ".work/$f" "code/receipts/$f"
done
awk '$1=="prime"{print $2}' .work/cmpcost_1_0_1.log | cmp - code/receipts/cmpcost_small.txt
python3 -I -B -S code/cmpcost.py 4 | cmp - code/receipts/cmpcost4.txt
~~~
