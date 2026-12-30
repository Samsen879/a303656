# 用低阶矩预测远处分裂和

## 1. 较短的输入和可以跨过的距离（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这里先用 [PASTTRACE §1](PASTTRACE.md) 所列两族的**单个**域 $E$（$m\ge3$ 奇，$u,v\mid m$），$d=[E:\mathbb Q]$，$c$ 为 $-\zeta_E'/\zeta_E$ 系数，$\sigma$ 在纵坐标上按真重数计数。令 $T\ge1$，固定
$$
    U=d\big(12+\ln(15d)+\ln(3+T)\big).
$$
取 $L,\lambda$ 为实数，置
$$
 \begin{split}
 &256U\le L,\qquad L\le\lambda\le L\exp(L/(128U)),\\
 &k=\lfloor L/18\rfloor,\quad S=8k,\quad
       N=\lfloor2U\rfloor,\quad M=\lceil 2N\lambda/L\rceil,
       \qquad a=\lambda/M,\\
 &h(y)=(\sin(4y)/(4y))^{2k},\quad
 f(x)=(2\pi)^{-1}\int h(y)e^{-ixy}\,dy .
 \end{split}                                                       \tag{3110}
$$
$h(0)=1$，$f$ 支撑在 $[-S,S]$。在 $|\xi|\le T$，定义
$$
 \mathcal S(\lambda,\xi)=
       \sum_{|\ln j-\lambda|\le S}\frac{c(j)}{\sqrt j}
           f(\ln j-\lambda)e^{i\xi(\ln j-\lambda)} .
$$
**定理。** 只用 $d$、真实判别式及 $2\le j<e^L$ 的 $c(j)$，由 §2 的至多 $N$ 阶线性系统和多项式除法，能给出 $\mathcal P(\lambda,\xi)$，使
$$
   \boxed{\qquad |\mathcal S(\lambda,\xi)-\mathcal P(\lambda,\xi)|
                          \le 8U e^{-L/32} .\qquad}                 \tag{3111}
$$
精确积分和实数运算。若一张比较表保持 $j<e^L$ 的系数，用同一非算术项和任意非负实测度满足支撑在 $[-\lambda-S,\lambda+S]$ 的 (3075)，则它在 (3111) 使用**同一个预测值**。特别 $\lambda\ge2L$ 时所预测的整段严格离开输入。这里只写加权和，绝对误差的标度是 $(\ln p)/\sqrt p$ 那一层。给出误差并不控制预测值本身。

例如固定 $T=1$ 和 $d$，若 $\lambda\ge e^2$ 且 $128U\ln\lambda\le\lambda$，可取 $L=128U\ln\lambda$，只读 $j<\lambda^{128U}$ 的系数，系统维数仍至多 $\lfloor2U\rfloor$。精确输入的要求很强，未声称这种外推对低精度舍入稳定。$d=2,T=1$ 时 $N=67$。这里的 $f$、预测对象和 [PASTTRACE (3073)](PASTTRACE.md) 不同，尤其没有 $e^{-x}$。

## 2. 线性系统、除法与误差证明

### 2.1 只取已知系数的矩

用 PASTTRACE (3075) 的 $\mathcal A$，$g_{b,\xi}(x)=f(x-b)e^{i\xi(x-b)}$，$z=e^{iay}$，置
$$
 d\mu(y)=h(y+\xi)d\sigma(y),\qquad
 m_j=\int z^j d\mu(y)\qquad(-N\le j\le N).
$$
$\widehat g_{b,\xi}(y)=e^{iby}h(y+\xi)$，故 $m_j$ 可用 (3075) 对 $g_{ja,\xi}$ 计算。因 $Na+S\le L/2+4L/9<L$，这些输入只用 $c(b')$ 中 $b'<e^L$ 的项，取正、负两个对数位置。比较表的这些矩完全相同。改用 $g_{\lambda,\xi}$ 则只有正侧，得到
$$
        \mathcal S(\lambda,\xi)=\mathcal A(g_{\lambda,\xi})-
                                    \int z^M d\mu.                   \tag{3112}
$$
下面从 $m_{-N},\ldots,m_N$ 外推这个高阶矩。

取首一的 $N$ 次多项式 $q(z)=z^N+\sum_{j<N}q_jz^j$，使 $\int |q|^2d\mu$ 最小。若 $0\le i,j<N$ 的矩阵 $(m_{j-i})$ 正定，解
$$
              \sum_{j<N}m_{j-i}q_j=-m_{N-i},\qquad 0\le i<N .
$$
若奇异，则取最小次数的首一多项式 $q_0$ 满足 $\int|q_0|^2d\mu=0$，乘 $z^{N-\deg q_0}$。确实矩阵非负，奇异意味着有非零的次数低于 $N$ 的多项式在推到圆周的支撑上为零，最小的首一多项式就是不同支撑点的一次因子的乘积，空支撑时为 1。可按首个奇异主块的核算出。两种情形都只看给出的矩。正规方程由正交性给最小值，最小值也只由同一批矩决定。

$q$ 所有根都在闭单位圆盘内。奇异情形已说明。正定时若有根 $b$ 满足 $|b|>1$，在单位圆将 $z-b$ 换为 $z-1/\bar b$，模降为 $1/|b|$ 倍。若原最小值非零即矛盾。若为零，则去掉 $z-b$ 后已是次数小于 $N$ 的零范数多项式，也矛盾。

### 2.2 用真谱上的一个多项式估最小值

本处仅对 §1 指定的 $E$ 使用 GRH。按 [NEARSPLIT §2.1](NEARSPLIT.md) 对 $\xi$ 取移位，
$$
       \int\frac{d\sigma(y)}{1+(y+\xi)^2}\le U,\qquad
       \#\{y\in\operatorname{supp}\sigma:|y+\xi|\le1\}\le2U .         \tag{3113}
$$
第二项计不同位置，用真重数为正整数。于是 $\mu$ 总质量不超过 $2U$，而 $|y+\xi|>1$ 的部分不超过 $2U\,16^{-k}$。这是因为 $(1+x^2)h(x)\le2$，且 $|x|>1$ 时至多 $2\cdot16^{-k}$。给区间内每个位置 $y$ 放一个根 $e^{iay}$，其余放 0。所得首一 $N$ 次多项式在单位圆上的模不超过 $2^N$。用它估计最小值即得
$$
               \int |q|^2d\mu\le 4^N\cdot2U\,16^{-k}.               \tag{3114}
$$
重要的是这对于比较表也成立。其总质量 $m_0$ 和左边的二次式都由已知矩决定，无须其谱只在这批根上取值。证明对真谱只用 (3113) 两项，若由其他方法分别给出，也允许真谱是正实权点列。

### 2.3 预测值与放大常数

在复数多项式环除出
$$
             z^M=q(z)B(z)+R(z),\qquad \deg R<N .
$$
记 $\|\,\cdot\,\|_1$ 为系数绝对和。若 $q$ 的根为 $b_1,\ldots,b_N$，则 $B$ 的降幂系数取自 $\prod_{i=1}^N(1-b_i u)^{-1}$ 的前 $M-N+1$ 项，因为将它乘 $z^{M-N}$ 再取 $u=1/z$ 的非负 $z$ 次幂即可。按等比级数相乘，$|b_i|\le1$ 给
$$
      \|B\|_1\le\sum_{r=0}^{M-N}\binom{N+r-1}{r}
         =\binom MN\le (eM/N)^N\le(3e\lambda/L)^N.                   \tag{3115}
$$
倒数第二步比较 $(1+N/M)^M$ 中第 $N$ 项，末步用 $M\le3N\lambda/L$。预测值取为
$$
     \mathcal P(\lambda,\xi)=\mathcal A(g_{\lambda,\xi})
                                -\sum_{j<N}R_j m_j .                \tag{3116}
$$
由 (3112)、(3114)–(3115) 及 Cauchy，误差至多
$$
       \sqrt{2U}\,\|B\|_1 \left(\int|q|^2d\mu\right)^{1/2}
          \le 2U (6e\lambda/L)^N\,4^{-k}\le8U e^{-L/32} .
$$
确实 $N\ln(6e\lambda/L)\le L(\ln(6e)/128+1/64)$，而 $\ln4/18-\ln(6e)/128-1/64>1/32$。同一证明适用于比较表。可以用模 $q$ 逐次平方取余来得到 $R$，不必分配长度 $M$ 的向量。

本引理不使用矩还原或外推的外部定理。查过 [TOEPLITZ](TOEPLITZ.md)、[MAJORITY](MAJORITY.md)、[WITNESS](WITNESS.md) 的移位行和仓库中正矩阵、离散谱所列材料。这里用到的全部最小化和除法估计见本节。

## 3. 更早放开比较表的改动，扩大可辨模数

### 3.1 同时配到一个方向

在本节只用 [ORBITMATCH](ORBITMATCH.md) 的 GRH，即两族 $m\ge3,\ m\mid n,\ u=v\mid m$。$n\ge3$ 为奇数。$E_e$、真谱、检验 I 与 II 的 $D_*$ 和 (3097) 均照该文。将 (3098) 与允许改动的起点换成下列一组取值，
$$
 \begin{gathered}
  T=e^s,\quad s\ge128,\quad 4\ln\lambda\le s,\quad X=e^\lambda,\qquad
  U=D_*\big(12+\ln(30n^2)+\ln(3+T)\big),\\
  256U\le L\le\lambda\le L\exp(L/(128U)),\quad
           \rho=8\lceil\lambda\rceil/T,\quad k,S\ \text{如 (3110)} .
 \end{gathered}                                                     \tag{3117}
$$
要求比较表在 $p<e^L$ 整行不变，此后可任意改动。所有域、所有 $p$ 的幂次同用一对新局部底数。具体在未分歧处以 Frobenius 的幂读 (3096) 的完全分裂系数，即 $p^j$ 的系数为 $d_e\ln p$ 乘 Frobenius 的 $j$ 次幂为恒等的指标。坏位不改。对各域的非负谱要求只到 $[-\lambda-S,\lambda+S]$，其余要求分别取 I 或 II。

**结论。** 仍对 $X\le p\le e^{3/2}X$ 的惰性素数任取 $\mathcal P$，要求每颗的 (3099) 改变。可以去掉至多 $4\rho|\mathcal P|+\sqrt X T^{-3}$ 颗，将其余各配到一个互异惰性素数 $p'$，满足
$$
       \boxed{\quad e^{-2\rho}X\le p'\le e^2X,\qquad
             |\ln(p'/p)|\le2\rho,\qquad
                     z(p')=\tilde z(p)\ne\tilde z(p').\quad}        \tag{3118}
$$
若 $L=\lambda$ 则自动 $p'\ge X$。

**不同的两种取法。** 下列各用检验 II，均取 $\lambda\ge e^{32}$。
1. 若 $n\le\lambda/(4096\ln\lambda)$，可取 $L=\lambda,\ s=\lambda/(1024n)$。因 $s\ge4\ln\lambda$，$U\le4ns$，故 (3117) 成立。对固定 $n$ 的匹配距离至多 $32\lambda X^{-1/(1024n)}$（按对数计）。
2. 若 $n\le\lambda/(8192(\ln\lambda)^2)$，取 $s=4\ln\lambda,\ L=128U\ln\lambda$。则 $U\le16n\ln\lambda$ 且 $L\le\lambda/4$。即使从 $\exp(2048n(\ln\lambda)^2)$ 起允许任意改动，(3118) 仍有效。所需检验只到对数 $\lambda+S\le\lambda+4L/9$，尤其对固定 $n$，之前可改的范围覆盖到远小于 $\sqrt X$ 的位置。

### 3.2 配对证明中必须剔除的素数幂

按 ORBITMATCH §2 对两种检验分别有 (3113)，真谱按 (3101) 取。比较表的差在检验 II 中按 (3097) 非负，在检验 I 中直接用整域的归一化谱。把 (3102) 的中心改为对称权 $f$，不乘 $e^{-x}$。用 (3111) 两次得到每个组合的误差至多
$$
                  16Ue^{-L/32}\le16U T^{-48} ,                     \tag{3119}
$$
因为 $U\ge6s$。从这里到 (3105) 所用的都是 $e=0$ 的一次项减 $e=1$ 的对应项的一半，或对应的归一化差。因此在还原一次项前，**所有偶次幂精确消失**。这对任意允许的改表成立，因为添 $i$ 的 Frobenius 在附加因子上阶至多 2。这里已用到同一位置的整行必须相容，不能任意独立指定高次幂。

对奇次 $j\ge3$，写 $H=\lambda-S\ge5\lambda/9$。除去 $\ln p$ 和 $f$ 后，(3104) 的每个系数在任一张表上绝对值至多 $n$，因为 (3103) 的系数绝对和至多 $t$；即使只把每一项换成 0 或 1 也有此界。又 $0\le f\le1/8$。只有 $j\le3\lambda$ 能出现，且 $\ln p\le2\lambda$。用
$$
   \sum_{a\ge e^{H/j}} a^{-j/2}
      \le e^{-H/2}+\frac{e^{-H(1/2-1/j)}}{j/2-1}
      \le 3 e^{-H/6}
$$
（和只取整数），得改动的所有高次项合计至多
$$
                5n\lambda^2 e^{-5\lambda/54}<T^{-8}.                \tag{3120}
$$
最后用 $n\le\lambda,\ \lambda\ge1536s,\ s\ge4\ln\lambda$。故按 (3103) 至 (3107) 的同样相减及反演，(3105) 的 $192UnT^{-6}$ 及 (3107) 的 $192UT^{-5}$ 都仍成立。此时 (3089) 用的是 $-S\le x\le S$ 的一次素数，权改成
$$
                w(x)=X^{-1/2}(\lambda+x)e^{-x/2} f(x).              \tag{3121}
$$

### 3.3 两侧都可改动时的质量

把 [NEARSPLIT §3](NEARSPLIT.md) 中的正负质量按相同密度 $K$ 配到 $I=[-\rho,3/2+\rho]$。总变差现在至多 $2\lambda e^{(\lambda+S)/2}$，因为 $\sum_{j\le Z}j^{-1/2}\le2\sqrt Z$ 且每颗至多进两个轨道，$f\le1/8$。乘 $2e^{-2\lambda}$ 后小于 $T^{-4}$。故 (3092) 的 $600UT^{-4}$ 不变。只需在 $[-2\rho,3/2+2\rho]\subset[-2,2]$ 使用 (3093)。

这里 $f$ 的 $\tau=4$，需重验导数估计。取 $k\ge256$（(3117) 已保证）。用 $|4y|\le1/\sqrt k$ 的积分下界及 $|y|\le1/2$ 时 $\cos(xy)\ge1/2$，跟 (3081) 同样得到 $f(x)\ge1/(64\sqrt k)$。具体地 $|y|>1/2$ 的总损失至多 $2^{-2k}/(2k-1)$。令 $A_0=\int_{|y|\le1/2}h(y)dy$，$A_0\ge1/(3\sqrt k)$，则
$$
 2\pi f(x)\ge A_0/2-2^{-2k}/(2k-1),\qquad
 2\pi |f'(x)|\le A_0/2+2^{-2k}/(4k-4).
$$
第二式用绝对一次矩，故 $|f'|/f<1.1$。于是 $|(\ln w)'|\le1.1+1/2+1/(\lambda-2)<2$，并且在 $0\le x\le3/2$ 有 $w(x)\ge\lambda/(160\sqrt X\,\sqrt k)$，因 $e^{3/4}<5/2$。每笔除以左端的 $w(x)$ 再乘 $e^{-4\rho}$，同样有行列和上界 1；从损失项扣掉的颗数至多 $96000U\sqrt k\,\sqrt X/(\lambda T^4)<\sqrt X/T^3$，用 $U,\sqrt k<\lambda,\ 96000\lambda<T$。整化一步同 (3092) 之后。这证明 (3118)。

## 4. 精确复核

    python3 -I -B -S code/pastmoment.py | cmp - code/receipts/pastmoment.txt

线性代数测试使用有理矩，并非实际 zeta 的近似零点。135 组圆周模型有 27 组奇异。用首个零主元找到消去多项式，逐个验证正交关系，再独立按长除法和模多项式重复平方计算余式。另在 $d=2,T=1$ 对应的 $N=67$ 取 $L=9000,\ k=500$ 的尺寸，比较 $M=134,335,670$ 的 10 个例子。真模型为单位点或 67 次单位根均匀分布，另混合质量 0 或 $2^{-2048}$ 的圆周均匀分布。替代表将后者换成 $M$ 次单位根的均匀分布，因 $M>67$ 不改变所读的矩。每组核 (3114) 的右端按 $2U\ge66$ 取较小整数 66、误差和两张表的共同预测。特别在单点加质量 $1/D$ 的例子，$m_0=1,\ m_j=1-1/D$（$1\le j\le67$）。$q$ 的 67 个低项系数全为 $-c$，其中 $c=(D-1)/(1+67(D-1))$。直接验正交性。$M=134$ 时商的系数从前到后是 1 和 $c(1+c)^{j-1}$，$1\le j\le67$，代入 $z=1,0$ 求余式在这两处的值，以公共分母核 Cauchy 项。这个特例避免重复约分。

还核了 19836 个一次和高次幂读数，及 $\tau=4$、$k$ 至 500 时的 16 个截幂式核值。**数值界限。** 这没有枚举 $j<e^{9000}$，该区间即使只用逐整数一位也超过本机内存限额。不能把合成矩的测试当作真分裂位验证。
