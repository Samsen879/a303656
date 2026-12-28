# 给行和保留一个真实指标的平均

## 1. 可直接删去的集合（P-GRH-32 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

考虑 [D-CRIT §10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 原 schedule C，同一 parity、每颗一次选定的目标，同一有限面板的全体新旧历史。写 $M=(p-1)/2,\ A=\min(M/h,M/g),\ B=\max(M/h,M/g),\ D=[h,g],\ C=M/D,\ q=P^+(D),\ r=D/q^{v_q(D)}$，只取惰性素数。下文 $\lg=\log_2$。取任意
$$
   39\le j<768,\quad X=2^j,\quad X<p\le 2X,\quad
   2^a\le C<2^{a+1},\quad q>2^b,\quad 32\le b\le80 .                \tag{1333}
$$
$j,a,b$ 都是整数，$a\ge0$。所付标签是所有可解零目标及 $AB\le\sqrt M/20$ 的非零目标。已经付过的可略。允许 $j,a$ 只取给定子集，$b$ 也可依赖于 $j,a$。不改变 schedule、投影或历史。

记 $h_a,m_a$ 分别为本段**奇** $C$ 的 $\sum 1/C,\sum 1/\varphi(C)$ 的上界。定义 $T(j,a,b,d)$ 如下文 (1340)，$d=0$ 表示不截顶，$d=80$ 时需 $b<80$。则所取标签的 (12) 范数至多
$$
 \mathcal R=\sum_a \sqrt{h_a m_a
       \sum_{j}\left(\mathbf1_{b<80}T(j,a,b,80)+T(j,a,80,0)\right)} .
                                                                        \tag{1334}
$$
这里是包括所有窗之间交叉的同一范数。不需前缀和这些标签具有同一 top 分布。在 (336) 中可以从可用范数先扣除 $\mathcal R$，再删 (1333) 所付的这些类型；也可以在 [CHARGED §4](CHARGED.md) 的高 top 组一起计价。下文 (1340) 在 $w\mid r,\ w\le2^u$ 用 [LOGSPLIT (1144)–(1145)](LOGSPLIT.md) 的两个域 $(Cw,C,C)$ 的 GRH。除此以外只在 [EDGEWEIGHT (1209)–(1210)](EDGEWEIGHT.md) 用第一族 $(1,1,1)$ 的 Riemann zeta 零点假设。

## 2. 为何保留一个真实指标

固定 $a$，使用 [TWOSIDES (1227)](TWOSIDES.md) 的非负核 $K(D,D')$。对每个 $e\mid r$，$W_p(e)\le1$，零型由整线直接成立，非零型用 [PROJECT (129)](PROJECT.md)。因此 [MIXED (234)](MIXED.md) 给这一段的范数平方上界 $\sum_{p,p'}K(D_p,D_{p'})$。两端系数都是 1。没有把一次均值当成二阶矩。用
$$
     1\le\tfrac12(C/C'+C'/C)
$$
及对称性，右侧至多 $h_a\sum_p C\lambda_{D_p}$。事实上对每个 $D'$，$C'$ 给出唯一的 $2C'D'+1$，而 $\lambda_D$ 为所有 $D'$ 的完整行和。两段不交的 top 可各自计价后平方相加。不同 $a$ 最后取范数三角不等式。

[ROWENERGY (860)](ROWENERGY.md) 在 $q>31$（$\kappa_q=1$）给出
$$
 C\lambda_D=\frac{2C^2}{p-1}\frac{Q(q^-)}{q-1}\mathcal H(r),\quad
 Q(y)=\prod_{2<\ell\le y}\left(1+\frac{I(\ell)}{\ell-1}\right),\quad
 \mathcal H(\ell^n)=\frac{I(\ell)((\ell-1)(n+1)+1)}{\ell-1+I(\ell)}
         \quad(n\ge1).                                                \tag{1335}
$$
$\mathcal H$ 为乘法函数，$\ell$ 取素数。相邻奇素数相差至少 2，故 $Q(q^-)/(q-1)\le Q(2^b)/2^b$，因为跨过 $q$ 的乘子恰为 $(q+1)/(q-1)$。在 $q>2^b$ 还可用 $r<2^H,\ H=j-a-b$。在 $H\le0$ 无需付款。若直接对 $C,C'$ 都用候选整数计数，则所付的数量级会随可用的 $C$ 个数增长。这里仍可对 $C$ 要求两底数的真实分裂条件。

## 3. 有重数的短约数

### 3.1 先截断，再估余下的乘积

写 $g=\mathcal H*\mu$。在素数幂上
$$
    g(\ell)=\frac{2I(\ell)-1}{1+I(\ell)/(\ell-1)},\quad
    g(\ell^n)=\frac{I(\ell)}{1+I(\ell)/(\ell-1)}
       \quad(n\ge2).                                                  \tag{1336}
$$
均非负。将 $g(3^n)$ 对 $n\ge2$ 从 $4/5$ 改成 1，得 $g^*$，置 $\mathcal H^*=g^**1$，即只对 3 改成 $\mathcal H^*(3^n)=n+1$。于是 $g(wv)\le g(w)g^*(v)$，对每个素数逐项核对即可。这里不能漏掉 3。

给定整数 $0\le u\le\min(H,360)$。对每个 $s\mid r$，从小到大乘其素因子，带重数，一直到再加一个就会超过 $2^u$，记已有积 $w$，$s=wv$。令
$$
   L=H-u,\qquad i=\left\lceil8\lg\max(P^+(w),2^u/w)\right\rceil ,
       \qquad P^+(1)=1.                                              \tag{1337}
$$
若 $v>1$，每个素因子都至少为 $P^+(w)$ 且严格大于 $2^u/w$。令 $R$ 为 $r/w$ 中满足这两个条件的素因子组成的全部素数幂之积。固定 $w$，对应的总权至多 $g(w)\mathcal H^*(R)$。有 $R<2^{L+i/8}$，若 $R>1$ 则去掉它的一个素因子后余下部分小于 $2^L$。每个素因子都大于 $2^{\max(i-1,12)/8}$。故 $L>0$ 时 $\mathcal H^*(R)$ 可以用下列两种数估计：
$$
  4^{1+\lfloor 8L/\max(i-1,12)\rfloor},\qquad
  2^{(L+i/8)t/32}
    \prod_{\ell>2,\ \ell^8>2^{i-1}}
          \max_{n\ge0}\mathcal H^*(\ell^n)\ell^{-nt/32}.               \tag{1338}
$$
第一种因 $\mathcal H^*(\ell^n)\le4^n$。第二种只对 $0\le i<90$ 使用，取 $t=6,7,\ldots,14,16,18,20$。当 $\ell^t\ge2^{64}$ 局部最大为 1，故仅需 $\ell\le2048$。$n\ge8$ 时相邻比至多 $(10/9)3^{-6/32}<1$，所以 $0\le n\le8$ 足够。

用 (1338) 的各上界取小，再从右至左取累计最大得到非增上界 $F_i$，$0\le i\le641$；对更大的 $i$ 仍可用 $F_{641}$，因为第一种界非增。$L=0$ 时只需取 1。若 $u=0$，只需 $F_0$，此时 $H>0$。

### 3.2 前段的尾和与 telescoping

对 $1\le i\le640$，$0\le k\le2880$，令
$$
 E_i(k)\ \ge\sum_{w\ {\rm odd},\,P^+(w)\le2^{i/8},\,w\ge2^{k/8}}
                              \frac{g(w)}{\varphi(w)}.
$$
定义 $h=8\min(u,d)$ 当 $d=80$，而 $d=0$ 仍取 $h=8\min(u,80)$。先设 $u>0$。当 $d=0,\ u>80$ 时令
$$
    E=E_{640}(0)\exp\left(3(1+(2^{80}-1)^{-1})^2
       \left(\log(u/80)+\frac{2.25}{2^{20}\,80\log2}\right)\right),
      \qquad F_{h+1}'=F_{641}.
$$
其它情形 $E=E_h(0),\ F_{h+1}'=1$。令 $F_i'=F_i$ 对 $1\le i\le h$，定义
$$
         \mathcal D(L,u,d)=
         F_{h+1}'E+\sum_{i=1}^{h}(F_i'-F_{i+1}')E_i(8u-i).
                                                                        \tag{1339}
$$
$u=0$ 时另取 $\mathcal D=F_0$。有 $L=0$ 时式子只余 $E$。

**解释。** 对每个真实标签，$\mathcal H(r)$ 至多
$\sum_{w\mid r,\ w\le2^u} g(w)F'(w)$，其中若 (1337) 的 $i$ 不超过 $h$，则 $F'(w)=F_i'$，否则取 $F_{h+1}'$。$u>0$ 时必有 $i\ge1$。仅在 $d=80,\ u>80$ 时需要核对后一值 1 的适用性，此时 $P^+(w)<2^{80}$ 且若 $i>h$ 则 $2^u/w>2^{80}$，没有可用的后段。若 $d=0$，$u>80$，即使 $i>641$ 仍可用 (1338) 的第一种界。

把 $w\mid r$ 的价格换为 $1/\varphi(w)$ 后，总和至多 (1339)。对 $i$ 以下的前段，$P^+(w)\le2^{i/8}$ 且 $w\ge2^{u-i/8}$，于是可用 $E_i$。只需对基准项额外估计 $2^{80}<\ell\le2^u$。用 $g(\ell^n)\le3$，其 Euler 积的对数至多 $3\sum \ell/(\ell-1)^2$，用 (1209) 第一种权即得上式 $E$。这里的上界舍掉了 $w\le2^u$，但没有对超长 $w$ 应用分裂定理。

### 3.3 价格公式

写 $x=z_a+u,\ V=j\log2$，其中 $z_0=0,z_1=5$（两段分别只有 1、3），$a\ge2$ 时 $z_a=3(a+1)$。定义
$$
 \begin{split}
 \eta(j,x)&=.351+2.222(6.9+.693148x)2^{x-j/2},\\
 T(j,a,b,d)&=\frac{2Q(2^b)}{2^b j\cdot.693147}
                \min_u\eta(j,x)\mathcal D(H-u,u,d) .                  \tag{1340}
 \end{split}
$$
$H\le0$ 时 $T=0$。若 $2^x\le\sqrt X/(64V)$ 允许 $\eta$ 再与 $.3691$ 取小。程序所取的 $u$ 是把 $\lfloor j/2-\lg(.693148j)\rfloor-z_a-z$ 截至 $[0,\min(H,360)]$ 的整数，其中 $z=0,1,2,3,4,5,6,8,10$。

固定 $C,w$，对每个真实的 $w\mid r$，有 $Cw\mid M$，两轴半指数都可被 $C$ 整除。域次数满足
$$
   C^2\varphi(C)\varphi(w)\le C^2\varphi(Cw)\le 2^x .
$$
由 (1144) 第二行与 (1145)，对这些素数有
$$
  \sum\frac1{p-1}\le
        \frac{\eta(j,x)}{VC^2\varphi(C)\varphi(w)} .
$$
这里 $V>20,\ p/(p-1)\le1+2^{-39}$，
$(1+2^{-39})(.35056+2^{-40})<.351$，$\log 960<6.9$。对 $w$ 求和，再对 $C$ 求和，(1335)、(1339) 给出 (1334)。不同窗的 $u$ 可独立选择，因为放宽到整行在最开始已经完成。

## 4. 数值实现的上下界方向

* $a=0$ 时 $h_a=m_a=1$；$1\le a\le16$ 实筛逐项累加；更大时用
$$
 h_a=.346574,\qquad
 m_a=1.296\left(.346574+2^{-a}(1+.346574(a+1))\right).
$$
前一个用凸函数在间距 2 的中点积分。后一个如 (1238)，展开 $C/\varphi(C)$，在 $(N,2N),\ N=2^a$ 上按奇倍数积分 $1/x$ 付 $(\log 2)/(2r)+1/N$，主项和误差均可用 (1157) 的 Euler 积。
* [rowkernel.py](code/rowkernel.py) 中 $S=2^{120}$ 是 $E_i$ 的单位分母，$U=2^{80}$ 是 $Q,F,\eta,h_a,m_a,T$ 的单位分母。所有非负量上整。对精确素数 $\ell<256$，尾列 $v$ 初始在 0 放 1，其余为 0。$k=\lceil8\lg\ell\rceil$。对 $\ell$ 的一次以 $x=g(\ell)/(\ell-1)$ 乘 $v_{(n-k)_+}$；对高次令 $y=g(\ell^2)/(\ell(\ell-1))$，$R_0=yv_0\ell/(\ell-1)$，$R_n=yv_n+R_{(n-k)_+}/\ell$。则高次部分为 $R_{(n-2k)_+}$。两部分均加回原尾列，长度至 2880。此为沿指数累积的正递推。
* 其余素数至 $2^{18}$ 用实筛分组，取 $A=\sum1/(\ell-1)$ 及组内最小素数 $m$。超过 $2^{18}$ 取 $A=a_1(k;i)$、$m=2^{18}$，由 (1210)。如 [TWOSIDES (1228)](TWOSIDES.md)，先以 $\exp(3Az^k/(1-z^k/m))$ 控制，再按系数用 $1+3Az^k/(1-(1/m+3A/2)z^k)$。在指数形式下即已用右端累计，因为每个幂次是否落入尾段随位移不减。$Q$ 是另一乘积，用 $e^{2A}\le(1+A)/(1-A)$。这一步允许的 $A$ 均小于 1。
* (1338) 的根用整数比较上整，幂用 [CAPACITY §1.3](CAPACITY.md) 的 $2^{-80}$ 有理上界。对 $F_i$ 先全部上整再取累计最大，(1339) 用这些**确定的上界**之差。这里先按 $w$ 核得上界再 telescoping。在 (1340) 对 $T$ 上整后，(1334) 的各平方根用整数平方根上整。程序在 $1/120$ 位格取 $j/2-\lg(.693148j)$ 下整（整数幂比较）。余下 $\log,\exp$ 调用 [complement.py](code/complement.py) 的有理上界。

## 5. 扩大非零型的付款

对 (1334) 的每个 $(j,a,b,d)$ 固定一次达到 (1340) **程序上界**的 $u$ 和那组 $F_i'$，并令
$$
  P_u(r)=\sum_{w\mid r,\ w\le2^u}g(w)F'(w),\qquad
  E_b(q)=\max\left\{1,\frac{(q-1)b^2}{1.001\cdot 2^b\lceil\lg q\rceil^2}\right\}.
$$
$u=0$ 用 $P_0=F_0$，$L=0$ 用 $F'=1$。对 $q>2^{80}$ 这一支，式中 $b=80$。除 (1333) 所列类型外，**同一笔**还允许所有满足下式的非零型：
$$
               \boxed{\qquad
        \Gamma_p^2\mathcal H(r)\le E_b(q)P_u(r) .\qquad}                 \tag{1341}
$$
这里 $\Gamma_p$ 是 (173) 的有理数。只用 $P_u(r)\ge\mathcal H(r)$ 时已有简单版本 $\Gamma_p^2\le E_b(q)$，例如非零型 $16k_p^2\le D$ 可无条件加入 (1333) 的各个窗与 $C,q$ 截断。另一种只含位数的充分条件为
$$
         (21/8)^2 D^{2/3}\le E_b(q),
$$
由于 $k_p\le D$。不要求 $q$ 与两个指标互素。

**证明。** (1209) 在第一族 $(1,1,1)$ 的 RH 下给
$$
 \log\frac{Q(q^-)}{Q(2^b)}
 \le\frac{2}{1-2^{-b}}\left(\log\frac{\lg q}{b}
                    +\frac{2.25}{2^{b/4} b\log2}\right)
 \le 2\log\frac{\lg q}{b}+\log(1.001).
$$
后一步取 $b\ge32,\ \log(767/32)<3.2$。与 (1335) 后的单调界并用，得 $Q(q^-)/(q-1)\le Q(2^b)/(2^b E_b(q))$。在 §2 两端改取 $\gamma_p,\gamma_{p'}$，旧类型权 1，其余用 $\Gamma_p$。对称分配时改用
$$
         2\gamma_p\gamma_{p'}\le
                 \gamma_p^2 C/C'+\gamma_{p'}^2 C'/C .
$$
于是只将 (1335) 的 $\mathcal H(r)$ 改成了 $\gamma_p^2\mathcal H(r)$。用 (1341) 后 (1339) 的证明完整保留。若某些 $u$ 也达到同一程序上界，不能按标签各自挑选不同的 $u$。若只用简单版本则不必指定最小值平局如何处理。

## 6. 部分数值和重放

下表在 $39\le j<256$ 的前两列分别取 $C<16$、$C<2^{\lfloor j/12\rfloor}$；最后一列是在 $256\le j<768$ 取 $C<2^{14+\lceil(j-256)/40\rceil}$。每格为 (1334) 范数的 $10^{12}$ 倍上整，**不是平方价**。

|$b$|早段 4 位|早段随窗|后段随窗|
|---:|---:|---:|---:|
|48|1208988683|31242048750|83269430240|
|52|299116219|6415817822|20825923943|
|56|73742711|1320261013|5189793944|
|60|18112249|273889099|1289398856|
|64|4431520|57190770|319568292|
|80|17567|123599|3704074|

前两列互为备选，不应把较小一列当作较大范围的上界。后两列可先在 (1334) 内合并 $j$，再取根，见后文。这里的 $q>2^b$ 不能去掉。

~~~sh
python3 -I -B -S code/rowkernel.py | cmp - code/receipts/rowkernel.txt
python3 -I -B -S code/schurcheck.py | cmp - code/receipts/schurcheck.txt
python3 -I -B -S code/schurprice.py 39 256 44 48 52 56 60 64 68 72 76 80 | cmp - code/receipts/schurearly.txt
python3 -I -B -S code/schurprice.py 256 768 48 52 56 60 64 68 72 76 80 | cmp - code/receipts/schurlate.txt
~~~

[schurcheck.py](code/schurcheck.py) 核 30492 个带重数的局部项、两种奇数质量、16641 个截断尾和、至 $2^{21}$ 的 136 个素数积端点。用 fibrekit 的真阶对 $5<p<2^{16}$、$31<q<257$ 的 1040 颗分 90 组，24722 个有序对与 (1335) 做有理比较。含 $3^{49}5^3$ 的 2586 次前后段逐约数验证也通过。此类小测试只检验恒等式或计价方向，实际 (1333) 不以这些小数为样本外推。
