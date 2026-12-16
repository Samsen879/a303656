# 奇阶扭点上高重整数关系的精确代价

给定一组方向，可以用同一条在 $(9,25)$ 高重消失的短关系检验它们的最大单轨道费用。下文先写算术指数，再证明系数代价的一致反向，最后说明在 T 中的剩余差距。均用自然对数。

## 1. 精确的算术量（P-NTAIL-594 · PROVED）

$A=(9,25)$，$I=(X-9,Y-25)\subset\mathbb Z[X,Y]$。取任意奇数 $d\ge1$，$0\le a,b<d,\ (a,b,d)=1$，$\zeta$ 为本原 $d$ 次根。写
$$
 \theta=(\zeta^a,\zeta^b),\quad O=\{\theta^i:(i,d)=1\},\quad
 D=\varphi(d),\quad R=\mathbb Z[\zeta],\quad
 \mathfrak a=(\zeta^a-9,\zeta^b-25)\subset R .
$$
取 $0\le u,v<d,\ au+bv\equiv1\bmod d$，令 $c_0=9^u25^v$。定义
$$
 q_O=\gcd\big(\Phi_d(c_0),c_0^a-9,c_0^b-25\big),\qquad
                   g_O=\frac{\ln q_O}{D} .                      \tag{HL1}
$$
包括 $d=1$ 的 $\Phi_1(1)=0,\ q_O=8$。则 $q_O$ 与代表及 $u,v$ 的选择无关，且对每个正整数 $s$ 有
$$
 R/\mathfrak a=\mathbb Z/q_O,\qquad [R:\mathfrak a^s]=q_O^s,\qquad
 0\le g_O\le\ln10,\qquad
  F\in I^s,\ F(\theta)\ne0\ \Longrightarrow\
                  \ln\|F\|_1\ge s g_O .                           \tag{HL2}
$$

**真实素数。** 写 $M_d=\gcd(9^d-1,25^d-1)$。$q_O\mid M_d$。若 $p\nmid d$，则 $p^e\Vert M_d$ 在 $q_O$ 中全取或不取，取的条件为 $(9,25)\bmod p$ 在 $O$ 的模 $p$ 像中。即 $D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]=d$ 且方向匹配。$p=2$ 的情形只在 $d=1$ 取。若 $p\mid d$，写 $d=p^j f,\ p\nmid f$，则 $v_p(q_O)$ 恰为 1 或 0，取 1 的条件是对准确阶 $f$ 和 $a,b$ 模 $f$ 的轨道匹配。特别地 $d=3^\alpha5^\gamma$ 时没有这一额外贡献。一般奇阶用于 T 时必须去掉它，还要按惰性、素数大小及不同素数而非重数筛选。

### 1.1 求商和重数

按 [SHIFT_SPACE §2.1](SHIFT_SPACE.md)，$R=\mathbb Z[Z]/(\Phi_d)$ 有通常的 $D$ 元幂基。映射 $X,Y\mapsto\theta_1,\theta_2$ 是满射，因为 $X^uY^v$ 给 $\zeta$。在 $R/\mathfrak a$ 中 $\zeta=c_0$，代回三条关系即得 (HL1) 的整数商，反向直接令 $\zeta\mapsto c_0\bmod q_O$。特别地 $\mathfrak a=(q_O,\zeta-c_0)$，且两坐标的 $d$ 次幂为 1，给出整除。取共轭只改变环的同构。

$p\nmid d$ 时，模 $p$ 的 $d$ 次根无重数，$\Phi_d$ 的根恰是本原根。三条关系等价于匹配，因匹配时本原根已被 Bézout 单项式确定。若 $p^e\Vert M_d$，模 $p^e$ 两坐标仍为 $d$ 次根，故 $c_0$ 也是。所有真约数对应的圆分式模 $p$ 不为零，故 $\Phi_d(c_0)=0\bmod p^e$。另两条关系由简单根的唯一提升成立，因同余两数的 $d$ 次幂差除以两数差后为单位。这只在所选 $p$ 要求 $p\nmid d$，无需 $(d,M_d)=1$。

$p\mid d$ 时 $\Phi_d(Z)=\Phi_f(Z^{p^j})/\Phi_f(Z^{p^{j-1}})$，由根集分解即得。故模 $p$ 的条件换成 $f$ 的本原根。匹配时 $p\nmid c_0$ 且 $c_0$ 的阶模 $p$ 为 $f$，每个 $\Phi_f(c_0^{p^i})$ 与 $c_0^{fp^i}-1$ 的 $p$ 赋值相同。$c_0>1$（$d>1$），$p$ 奇，由二项式每提升一步恰多一位，得 $v_p(\Phi_d(c_0))=1$。

对每个 $p\mid q_O$ 在极大理想 $(p,\zeta-c_0)$ 局部化。若 $p\nmid d$，展开 $\Phi_d(\zeta)-\Phi_d(c_0)$，$\zeta-c_0$ 的乘子是单位，故 $\mathfrak a$ 在此由 $q_O$ 生成。若 $p\mid d$，$\Phi_d(c_0)$ 恰含一次 $p$，且属于 $(\zeta-c_0)$，故由 $\zeta-c_0$ 生成。两种生成元都非零，整环内消去其 $i$ 次幂可知各个 $\mathfrak a^i/\mathfrak a^{i+1}$ 在此同构于局部的 $R/\mathfrak a$。这足以逐项计大小。具体地各层被 $\mathfrak a$ 杀掉，有限生成，按 $\mathbb Z/q_O$ 的 CRT 分解，在上述局部化下仅留 $p$ 部，因为极大理想外的元在该部为单位且别的部均被可逆的整数杀掉。因此每层大小都是 $q_O$。$q_O=1$ 时结论直接成立。

最后非零 $F(\theta)$ 生成的主理想含在 $\mathfrak a^s$ 中，其指数是乘法矩阵行列式绝对值，即全部共轭值绝对值的乘积（幂基的 Vandermonde 对角化）。故 $q_O^s\le\|F\|_1^D$。用 $X-9$ 得 $g_O\le\ln10$。

## 2. 同时分离的陈述

取整数 $H\ge10^6$，设
$$
 m=H^{500},\quad B=H^{3010},\quad T=H\cdot(2B^2)!,\qquad
 \ln T\le H^{6100}.
$$
此处 $T$ 只作辅助周期。以下取整数
$$
       k\ge H^{40000},\qquad n\ge k^4,\qquad
         10^5 H\ln T\le\ln n\le k/(1000H).                       \tag{HL3}
$$
可取 $n=2^{\lceil\sqrt k\rceil}$，或当 $\ln k\ge H^{6200}$ 时取 $n=k^4$。阶乘的对数用 $\ln H+2B^2\ln(2B^2)$，其余由 $\ln k\le\sqrt{k}$ 即验。参数很大，起点只为明确有效性。

**P-NTAIL-597 · PROVED，证明在 §§3–5。** 对每个实数 $\beta\ge0$ 有一个非零整式 $F\in I^k$，两轴次数均 $<n$，满足
$$
  \ln\|F\|_1\le k(\beta+5/H),\qquad
  \begin{cases}
    F(\theta)\ne0 & (g_O\le\beta),\\
    F(\theta)=0   & (g_O>\beta+5/H).
  \end{cases}                                                     \tag{HL4}
$$
两个断言同时对**全部奇阶**成立。对任意非空轨道族 $\mathcal S$，可无限，记 $e_{k,n}(\mathcal S)$ 为 $I^k$ 内、分轴次数 $<n$、在 $\mathcal S$ 中每个点非零的整式的最小对数一范数。有
$$
 \sup_{O\in\mathcal S}g_O\le\frac{e_{k,n}(\mathcal S)}k
                        \le\sup_{O\in\mathcal S}g_O+\frac5H .      \tag{HL5}
$$
因此用 $n=k^4$ 时，左边就是 $k\to\infty$ 的极限，且收敛对轨道族一致。没有假设各 $d$ 的上界。

## 3. 极小空间在内部只含低阶的周期项与真点项（P-NTAIL-595 · PROVED）

沿用 (HL3)，令
$$
 c=k(\beta+4/H),\qquad r=\left\lceil\frac{12k}{\ln n}\right\rceil,\qquad
 J=((X^T-1)^r,(Y^T-1)^r).
$$
在 $[0,n)^2$ 上取 $E$ 为在 $A$ 阶 $<k$ 的 Hasse 行空间，$V$ 是含 $E$ 的有理空间中极小化 $h(V)+c(\dim V-\dim E)$ 的任一个，记号按 [HIGH_JET_PAIR §3](HIGH_JET_PAIR.md)。则

1. 若 $y_\theta=(\theta_1^i\theta_2^j)_{i,j}\in V_{\mathbb C}$，每个扭点坐标的阶至多 $2B^2$。若两者均为扭点则 $d\mid T$。
2. 任取 $0\le u\le k$，记 $D_u=(X-9)^u(Y-25)^{k-u}$。所有
$$
       X^iY^jD_u (X^T-1)^r,\qquad X^iY^jD_u (Y^T-1)^r               \tag{HL6}
$$
在 $\lceil n/4\rceil\le i,j\le\lfloor 3n/4\rfloor$ 时均垂直于 $V$。允许在复数域延拓双线性配对。

### 3.1 极小性给出两种信息

由 [P527 (SS5)](SHORT_SEPARATOR.md) 的超平面比较，
$$
  \|\pi_V F\|_2\ge e^c\quad
      (F\in\mathbb Z^{n^2}\cap E^\perp,\ \pi_V F\ne0).             \tag{HL7}
$$
其中 $\pi$ 表 Euclidean 正交投影。取 (HJ3) 在固定 $m=H^{500}$ 给出的 $Q_1,Q_2$，令 $t=\lceil k/m\rceil$，则 $Q_i^t$ 及所有盒内单项式平移的对数一范数至多 $2k/H<c$，都被 $V$ 消灭。由互素性取非零 $U_X(X),U_Y(Y)\in(Q_1,Q_2)$，如 (HJ3) §3.1 用 Sylvester 阵，$Q_i$ 的分轴次数小于 $m^3=H^{1500}$，故 $U$、两乘子及其与 $Q_i$ 的乘积的分轴次数都至多 $4H^{3000}$。若 $y_\theta\in V_\mathbb C$，则 $Q_i(\theta)=0$，故两坐标分别满足 $U_X,U_Y$。任一扭坐标的阶 $e$ 因而满足 $\varphi(e)\le B$，由 $e\le2\varphi(e)^2$ 得第一条（逐素数幂相乘，只有 $2^1$ 的比值 $\varphi(e)^2/e<1$）。

这两条递推也可逐坐标用于 $v\in V$。$U_X^{2t-1}$ 的每个展开项含 $Q_1^t$ 或 $Q_2^t$，展开后各项次数不超过 $Bk$。在离上边界留出 $Bk$ 个坐标的起点可用，$Y$ 轴同理。记 $S$ 为向前移位。

另一方面
$$
               M=\pi_V(\mathbb Z^{n^2}\cap E^\perp)
$$
在 $V\cap E^\perp$ 中为满格，因有理投影分母有界且投影满。若这个空间非零，由 (HL7) 及 [P585 §3.2](ADELIC_PROFILE.md) 的转移，$M^*$ 有二范数至多 $16n^2 e^{-c}<1$ 的向量张满。具体地 [P367 (X12)](DUAL_SPECTRUM.md) 取门槛 $e^c/2$ 给对偶格覆盖半径至多 $8\dim(M)e^{-c}$，若短向量未张满，可在其正交补取长 $8n^2 e^{-c}$ 的点，用 $\dim M<n^2$ 即矛盾。$V=E$ 时 (HL6) 自动成立。

取上述任一短向量 $w$。则
$$
         z=D_u(S)w\quad\text{在 }[0,n-k)^2
             \text{ 取整数值，}\quad |z_{ij}|\le26^k.             \tag{HL8}
$$
因为相应系数列属于 $E^\perp\cap\mathbb Z^{n^2}$，与 $w$ 的配对可先作投影。整数性在此至关重要，原先的 $w$ 未必为整列。

### 3.2 有界整递推

在 $[\lceil n/8\rceil,\lfloor 7n/8\rfloor)^2$ 取 $z$ 的任一行或列。它在此整个区间满足 $U^{2t-1}$ **去掉零根后**的递推，$U$ 为相应轴的 $U_X$ 或 $U_Y$。先将 $D_u$ 与上节的递推交换，删去单项式因子只需把起点向前移至较小下标，任一侧预留量 $n/8-2$ 均大于 $2Bk+k$。若为常数递推或零串，结论直接成立。

其余情形在有理数上按首尾非零的递推向两边延拓，重编下标从 0 开始。记最小递推的本原特征多项式为 $P$，次数 $\ell\le Bk$。由一元除法 $P\mid U^{2t-1}$ 且常数项非零。对 $s=\lfloor n/8\rfloor$，令
$$
               H_j=(z_{i+l+j})_{0\le i,l<\ell},\quad j=0,s .
$$
$H_0$ 非奇异，否则某个小于 $\ell$ 次的列关系在初始 $\ell$ 项成立，按递推即对整串成立。$H_0^{-1}H_s$ 表示在移位张成的 $\ell$ 维空间上前移 $s$ 格，单步的特征式是 $P$ 的首一化，由前 $\ell$ 个移位为循环基。两阵都只用了给定区间的整数。由 [P513 (SM5)](SHIFT_MINIMUM.md) 的整 resultant 证明及行列式展开，
$$
 s\ln\mathfrak M(P)\le\ln\|\det(XH_0-H_s)\|_1
                      \le \ell(\ln(2\ell)+k\ln26).
$$
这里包含首项的贡献，不能只乘大于 1 的根模。

若有非扭根，其本原最小式 $C$ 次数至多 $B$，且 $C\nmid C(X^p)$ 对任何 $p\ge2$ 成立，否则迭代后非零根的幂列有限而成为单位根。故可用 (HJ1) 的同一证明（把 $C$ 当作仅含 $Y$ 的多项式，只在排除这个整除时用新论证），得 $\ln\mathfrak M(P)\ge\ln\mathfrak M(C)>B^{-6}$。但上式至多给 $45 B/k^2<B^{-6}$，由 $s\ge n/9,\ \ln(2Bk)\le k,\ n\ge k^4$。故每个根都是单位根，阶至多 $2B^2$，于是 $P\mid (X^T-1)^\ell$。

沿步长 $T$ 的每个同余类，序列是次数 $<\ell$ 的多项式，因第 $\ell$ 差分为零。若次数 $h>0$，其 $h$ 阶单位差分是非零整数，有至少 $h+1$ 个连续可用项。取新步长 $b=\lfloor n/(8T\ell)\rfloor$（在该同余类内计步），$h$ 阶差分变为原来的 $b^h$ 倍，所需宽度 $hbT+T$ 仍小于 $n/4$。由 $T\le n^{1/(10^5 H)}$ 及 $Bk\le k^{1.08}$ 有 $b\ge\sqrt n$。从 (HL8) 得
$$
            b^h\le 2^h26^k,\qquad
          h\le\frac{k\ln26}{(\ln n)/2-\ln2}<\frac{10k}{\ln n}.
$$
因此 $r$ 阶差分消去每一类，常数和零类也满足。$Tr+k<n/16$，所以在 (HL6) 全部起点都有所需项。对所有 $w$ 及原来的 $E$ 合起来证明 (HL6)。

## 4. 在整商环里给出代表（P-NTAIL-596 · PROVED）

取任意 $k,r\ge1$，$T\ge2$ 为 $d$ 的倍数，$J=((X^T-1)^r,(Y^T-1)^r)$。有整式 $F_0\in I^k$ 及整式 $L$，使
$$
 \begin{gathered}
   F_0\equiv L\bmod J,\qquad F_0(\theta)\ne0,\qquad
   \deg_i F_0<Tr+k,\quad \deg_i L<Tr,\\
                 \ln\|L\|_1\le (k+2r)g_O+20r\ln T.             \tag{HL9}
 \end{gathered}
$$
没有给 $F_0$ 本身的高度界。

### 4.1 小的圆分整数及扭点坐标

在 $R$ 的幂基上对 $s=k+2r$，每个系数取从 0 到 $\lfloor\exp(s g_O)\rfloor$。选择数严格大于 $q_O^s$，由 (HL2) 取同类差，得非零
$$
          z=\sum_{l=0}^{D-1} z_l\zeta^l\in\mathfrak a^s,\qquad
                             |z_l|\le\exp(sg_O).
$$
在 $S=\mathbb Z[X,Y]/J$ 中按各自首一式约化，得次数各 $<Tr$ 的唯一代表元，故可嵌入 $S_{\mathbb Q}$。写 $W_1=X^T-1,\ W_2=Y^T-1$，令
$$
 U=X\sum_{h=0}^{r-1}\binom{-1/T}h W_1^h,\qquad
 V'=Y\sum_{h=0}^{r-1}\binom{-1/T}h W_2^h.
$$
则 $U^T=(V')^T=1$。在此商中一般的非负整数幂有
$$
                     U^i=X^i\sum_{h<r}\binom{-i/T}h W_1^h.        \tag{HL10}
$$
形式二项式乘法逐系数是指数变量的多项式恒等式，验证非负整数即够。用 $W_1^r=0$ 即证，另一轴一样。

$T^{2h}\binom{-i/T}h$ 是整数。对不整除 $T$ 的素数 $p$，将 $-i/T$ 用非负整数模 $p^{v_p(h!)+1}$ 代替，下降乘积模此幂相等，故 $p$ 分母可消去。对 $p\mid T$ 分母指数至多 $hv_p(T)+v_p(h!)\le2hv_p(T)$。因此来自幂展开的所有分母都可以按 **$W_1,W_2$ 的总阶** 预算。

在 $U,V'$ 中取
$$
        e_O=\frac1{T^2}
         \sum_{i,j=0}^{T-1}\left(\sum_{\eta\in O}
              \eta_1^{-i}\eta_2^{-j}\right)U^i(V')^j.
$$
圆括号为整数，由共轭稳定及代数整数性。两轴几何和表明这在 $\mu_T^2$ 为 $O$ 的示性函数。在 $U,V'$ 中仅依赖这些取值，因可按 $U^T=(V')^T=1$ 先降幂，两个次数 $<T$ 的多项式在全网格值相等则恒等。取整数 $\sigma=T^{4r+2}$。

### 4.2 同一个类的两种计算

由 $z\in\mathfrak a^s$ 和满射，取 $P\in I^s$ 有 $P(\theta)=z$。考虑
$$
                       \sigma e_O P(U,V')\in S_{\mathbb Q}.       \tag{HL11}
$$
先按 $P$ 的 $I^s$ 表示式展开。每项有 $s$ 个标出的 $U-9$ 或 $V'-25$ 因子，把它们分别写作 $(X-9)+(U-X)$ 或 $(Y-25)+(V'-Y)$。后一个括号至少带一个相应 $W_i$。余下乘子和 $e_O$ 中的 $U,V'$ 幂也按 (HL10) 展开。所有未消失项的 $W_1,W_2$ 总阶至多 $2r-2$，故至少有 $s-2r+2\ge k$ 个标出的真点因子。分母整除 $T^{2+2(2r-2)}$，其中 $T^2$ 来自 $e_O$。所以 (HL11) 在 $S$ 的 $I^k$ 像内。每项保留 $k$ 个真点因子，将其余整乘子按 $J$ 约化到分轴次数 $<Tr$，得到 (HL9) 的 $F_0$。

另一方面，可将 $P(U,V')$ 换成 $\sum_l z_l U^{ul}(V')^{vl}$，因在 $O$ 上有相同的值，乘 $e_O$ 后在所有网格点相同。在 (HL11) 各项把两个幂次都先降到 $<T$，再按 (HL10) 展开，分轴次数已 $<Tr$。这给整式 $L$，在 $\theta$ 的值为 $\sigma z\ne0$。当 $0\le i<T$，$\left|\binom{-i/T}h\right|\le1$，故每个轴一范数至多 $\sum_{h<r}2^h<2^r$。于是
$$
       \|L\|_1\le T^{4r+2} D^2 4^r\exp(sg_O)
                    \le T^{20r}\exp(sg_O),
$$
由 $D\le T,\ T\ge2$。这就得到 (HL9)。

## 5. 回到短整式（P-NTAIL-597 续）

### 5.1 消除所有低代价的扭点

回到 (HL3) 的 $V$。反设 $g_O\le\beta$ 且 $y_\theta\in V_{\mathbb C}$，则 $d\mid T$。按 (HL9) 取 $F_0,L$。为使 $L$ 在真点的配对也消失，引入有理式
$$
 Z=\frac{X^T-1}{9^T-1},\qquad
 \Pi=(1-Z)^k\sum_{i<r}\binom{k+i-1}i Z^i .
$$
有 $(X-9)^k\mid\Pi$，$(X^T-1)^r\mid1-\Pi$，后者由 $(1-Z)^{-k}$ 的截断展开。$\deg_X\Pi<(k+r)T$，利用 $a_*=\|Z\|_1=2/(9^T-1)$ 和正项的全级数，
$$
             \ln\|\Pi\|_1\le k\ln\frac{1+a_*}{1-a_*}\le k/H ,
$$
因 $\ln((1+x)/(1-x))\le4x$ 对 $0\le x\le1/2$ 成立且 $T\ge H$。

把下式两端整体乘 $M_0=X^{\lfloor n/3\rfloor}Y^{\lfloor n/3\rfloor}$ 移入内窗，
$$
                  F_0-\Pi L=(1-\Pi)F_0+\Pi(F_0-L).                \tag{HL12}
$$
右端移位后垂直于 $V$。第一项按 §4.2 保留的 $k$ 个真点因子写成 (HL6) 的组合。第二项 $F_0-L\in J$，依次对 $X,Y$ 的首一式作除法，余数为零，两个乘子分轴次数均不超过 $Tr+k$。再提取 $\Pi$ 的 $(X-9)^k$。两项所需的额外非负平移均至多 $(k+2r)T+k<n/8$，因 $r\le13k/\ln n$ 和 (HL3)。故全部起点在 (HL6) 中，并未在盒外使用任何递推。

由 (HL12)、(HL9)、$g_O\le\ln10$，
$$
  \ln\|\pi_V(M_0 F_0)\|_2
       \le \ln\|\Pi L\|_1
       \le \beta k+k/H+2r\ln10+20r\ln T
       \le \beta k+2k/H<c .
$$
此处投影非零，因为 $M_0F_0$ 与 $y_\theta$ 的配对非零。最后一步用 $r\le13k/\ln n$ 和 $\ln n\ge10^5H\ln T$。但 $M_0 F_0\in I^k$ 是整数列，违反 (HL7)。这表明**所有 $g_O\le\beta$ 的扭点幂行同时不在 $V_\mathbb C$**。

### 5.2 一条短关系同时分开无限族

$V^\perp$ 非零，因 $Q_1^t$ 在内。由 (SS6) 取一范数 $\le16n^3e^c$ 的非零整式列张成 $V^\perp$，取至多 $n^2$ 个独立者。它们的公共扭点正是幂行在 $V_{\mathbb C}$ 中的那些点。令 $L_*=n^{12}$，先对所有奇数阶 $\le L_*$ 的非公共扭点同时避零。点数至多 $\sum_{i=1}^{L_*}i^2\le L_*^3$，用各系数为 $0,\ldots,n^{40}$ 的网格作线性组合。每个点至少有一个列取值非零，固定其余系数后至多禁掉一个该坐标值。故可选一式 $F$。有非公共扭点，因为每个扭坐标的公共阶上界为 $2B^2$，可取稍大的奇数阶。$F\in I^k$，且
$$
               \ln\|F\|_1\le c+\ln(16n^{45})
                           \le k(\beta+5/H).
$$

若有奇数阶 $d>L_*$ 的扭点使 $F$ 消失，取在该点消失的有理不可约因子 $C$，总次小于 $2n$。若 $C\nmid C(X^2,Y^2)$，因扭点与其逐坐标平方共轭，全部 $\varphi(d)$ 个点都是两个互素式的公共点，由 [P383 §1.1](TORSION_RANK.md) 的平面相交计数，$\varphi(d)\le8n^2$，故 $d\le128n^4<L_*$，矛盾。

余下情形 $C\mid C(X^2,Y^2)$。必要时交换坐标使 $\deg_Y C>0$，$C$ 不含坐标因子。按 (HJ1) 的二项式论证取 $n^2<p\le n^4$ 素数，$\xi$ 是本原 $p$ 次根，则 $C(\xi,Y)$ 首项与常数项都非零，因为它们在 $X$ 上的次数 $<p-1$。取任一根 $\eta$。不断同时平方，第一坐标始终为本原 $p$ 次根，第二坐标只能取有限多个非零值，故 $\eta$ 为扭点。多作若干次平方即可得奇阶点，第一坐标仍有阶 $p$。该点两坐标生成的域包含它们共同阶 $d'$ 的本原根（再用 Bézout），度至多 $[\mathbb Q(\xi,\eta):\mathbb Q]\le2np$。因此
$$
                  p\le d'\le8n^2p^2\le8n^{10}< L_* .
$$
其第一轴阶超过 $2B^2$，故已由网格同时避开，矛盾。这证明 $F$ 在所有奇阶非公共扭点都不为零。再由 §5.1 和 (HL2) 得 (HL4)，取 $\beta=\sup_{\mathcal S}g_O$ 及 (HL2) 得 (HL5)。

## 6. 数值与反查

本目录重放均用 SymPy 1.14.0，前者经 `code/energy.py` 调用 fibrekit。

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/high_jet_ideal.py
OPENBLAS_NUM_THREADS=1 python3 -I -B code/high_jet_crt.py
```

- 第一项用 $d=1,3,5,7,9,11,13,15,21$，在 $0\le a,b<d$ 本原对中取 $a=1$、$b=1$ 或 $a,b\le5$，311 组（共轭可能重复）。用幂基乘法矩阵的 Hermite normal form 逐步生成 $\mathfrak a^s$，比对 1244 个指数。另从 $M_d$ 分解及阶直接核对普通 23 次与 $p\mid d$ 的 18 次匹配。如 $d=21$ 的 $(1,2)$ 得 $q=7$，$D_7=3$。不能把这个 7 分给准确阶 21。另验 24 个 Hankel 矩阵对、88 个差分倍率、624 次平方及 9 组参数的整数大小条件。
- 第二项在 $T=1,2,3,5,6$、相应 $r\le4,3,3,1,1$、$k=1,2,3$ 上试 $(d,a,b,q)=(1,0,0,8),(3,1,2,7),(3,2,0,1),(5,1,4,1)$ 中 $d\mid T$ 者。$T=1$ 仅补测商环恒等式。核对 1062 条根上导数条件、765 个 Fourier 值和 63 个 $\Pi$。最直接的检验是将 $S$ 中 $D_u$ 的全乘法阵拼起来，在整数上判定 (HL11) 属于列格，63 次全部通过。Hermite normal form 用最后方块行列式绝对值作已知指数的倍数。没有把模有理系数的成员检验用在整数像上。

(HL5) 对任何单轨道是双向的，也能对无限族同时实现上确界。它刻画一个方向内所有真实命中素数幂的乘积。**没有**用这些检查推定 $\sum_O g_O$、$\sum_O\varphi(d)g_O^2$ 的界，也没有把最大值当成总费用。单次实现的起点过大，不能用来略去 $10^7$ 以上的有限窗口。此处涉及的消失阶来自真点与准确阶扭点的同余，与四类 parity、固定 targets 和任意全部先前 targets 均无关。P-z0 整线保留，不使用 P-proj 所禁的投影或任意 lift 推断。
