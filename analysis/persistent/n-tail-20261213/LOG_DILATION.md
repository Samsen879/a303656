# 对数坐标中的齐次理想和共同切向精度

本篇用同一曲线在不同伸缩下的交数，给出低次整数见证。要控制的是整个理想的基点，不能只找一个低次元素后假设它在 $(9^L,25^L)$ 非零。

## 1. 对任意齐次形状的有限商（P-NTAIL-437 · PROVED）

设 $R=\mathbb Q[X,Y]$，$\mathfrak m=(X-1,Y-1)$，$\mathcal I$ 为含 $\mathfrak m^s$ 的真理想，$s\ge1$。识别
$$
        R/\mathfrak m^s\simeq\mathbb Q[U,V]/(U,V)^s,\qquad
                 X=e^U,\quad Y=e^V.
$$
代换由次数一的可逆性逐阶可逆。假设代换后 $\mathcal I/\mathfrak m^s$ 齐次，即属于它的元素的各齐次部也属于它。令 $n=\dim R/\mathcal I$，$N=\lceil4\sqrt n\rceil$。若 $A=(a,b)$ 是一对正整数，$a,b>1$ 且乘法独立，则
$$
    \boxed{\quad \exists F\in\mathcal I\cap\mathbb Z[X,Y],\
                    \deg F\le 2N,\quad F(A)\ne0.\quad}             \tag{D1}
$$
不论 $s$ 多大都用实际商维数 $n$。尤其本结论无需假定 $n$ 接近 $s^2$。

### 1.1 用许多对数伸缩逼出局部长度上界

取任一有理不可约式 $C$，次数 $u\ge1,\ C(A)=0$。记
$\lambda=\dim R/(\mathcal I,C)$。我们先证
$$
                     \lambda\le2u\sqrt n .                        \tag{D2}
$$
在 $R/\mathcal I$ 中记 $B_t$ 为 $C_t=C(e^{tU},e^{tV})$ 生成的主理想，$t$ 为非零有理数。它的余维恒为 $\lambda$，因为齐次性使这个伸缩给出自同构。$B_1+B_2$ 余维至多 $2u^2$。事实上 $C(X,Y)$ 和 $C(X^2,Y^2)$ 互素，否则有理不可约性给前者整除后者，故 $C(a^{2^j},b^{2^j})=0$ 对所有 $j$ 成立。正整数乘法独立使这些求值中出现的各底数 $a^i b^l$ 互异，最大项终将严格占优，矛盾。

这里用的全局维数界是两个互素二元式次数为 $u,v$ 时仿射商维数 $\le uv$。简证如下。按实际次数齐次化，三元式没有共同因子，因两式都不被新增变量整除。在次数 $m\ge u+v$ 的齐次部中，两个倍式空间的交恰为乘积的倍式空间。因此余维为
$$
 \binom{m+2}2-\binom{m-u+2}2-\binom{m-v+2}2+\binom{m-u-v+2}2=uv.
$$
去齐次满射到仿射商的次数 $\le m$ 的像，对所有 $m$ 成立即足够。由此再取商给出对 $B_1+B_2$ 的上界。

对于任给 $k\ge1$ 可以同时选 $t_1,\ldots,t_k$ 使每对 $B_{t_i}+B_{t_j}$ 余维均至多 $2u^2$。乘法矩阵的元素是参数的多项式，取在 $(1,2)$ 非零的达标子式（若要求秩为零则用 1），每对参数代入后子式的乘积仍非零。再避开坐标零点即可。记 $\operatorname{col}$ 为在 $R/\mathcal I$ 中的余维。对下一步
$$
 \operatorname{col}\left(\left(\bigcap_{i<j}B_{t_i}\right)+B_{t_j}\right)
   \le \dim R/(\mathcal I,C_{t_j},\ \prod_{i<j}C_{t_i})
   \le 2(j-1)u^2 .
$$
第一式中先取交再加，因交中含乘积。第二式在模 $C_{t_j}$ 的有限维商里用两乘法映射复合的核维数至多是各自核维数之和，核维数等于余核维数。用线性空间交与和的维数公式归纳，
$$
        n\ge\operatorname{col}\bigcap_{i=1}^k B_{t_i}
                \ge k\lambda-k(k-1)u^2 .
$$
取 $k=\lceil\sqrt n/u\rceil$，得 $\lambda\le n/k+(k-1)u^2\le2u\sqrt n$。

### 1.2 排除低次部分的公因子

记 $R_{\le j}$ 是总次 $\le j$ 的空间，$H(j)$ 为它在 $R/\mathcal I$ 中的像维数，$H(-1)=0$。有
$$
                    H(j)-H(j-1)\le2n/(j+2).                       \tag{D3}
$$
按总次再字典序贪心取线性无关的单项式，选出的集合对整除向下封闭，因为一个落在此前张成内的单项式的每个倍式也如此。若第 $j$ 层选 $r$ 个，前一层至少选 $\min(j,r)$ 个。把该层按 $X$ 次数看作 $0,\dots,j$ 的子集，除 $Y$ 或除 $X$ 给不越界的原指标及减一指标；若非满层，取一缺指标，较小指标保留，较大指标减一即得单射。反复有下层数目至少 $r(l+1)/(j+1)$（$0\le l\le j$），求和得 (D3)。

若 $\mathcal I\cap R_{\le N}$ 中每个元素都被 $C$ 整除，先比较维数得
$$
  u\le2n/(N+2)\le N/8.
$$
确实 $R_{\le N}$ 维数大于 $n$，故有非零元素，$u\le N$，而倍式余维 $u(2N+3-u)/2\le n$。记 $(\mathcal I:C)$ 相应像维数为 $H'(j)$。乘 $C$ 在全商中的核维数为 $\lambda$，故 $H'(j)\ge H(j)-\lambda$。所有低次式都被 $C$ 整除时，比较乘子空间的维数得
$$
 \begin{split}
  \frac{u(2N+3-u)}2
  &=H(N)-H'(N-u)\\
  &\le H(N)-H(N-u)+\lambda
     \le\frac{2nu}{N-u+3}+2u\sqrt n
     \le (1/7+1/2)Nu .
 \end{split}
$$
左边至少 $15Nu/16$，矛盾。

因此 $\mathcal I\cap R_{\le N}$ 的 gcd 在 $A$ 不为零。由 [JET_INDEX §2.1 (J6)](JET_INDEX.md) 的代表论证，$\mathcal I\cap R_{\le2N}$ 不能全在 $A$ 消失。该论证只用 $\mathfrak m^s\subset\mathcal I$ 及 $a\ne1$，不用单生成假设。最后清分母得 (D1)。

### 1.3 自检

`python3 -I -B -S code/log_dilation.py`。对 12 个齐次商、4 条小曲线（含奇点）及每条 6 个参数，检验 720 对的和余维、288 个交余维、64 个 Hilbert 增量。另验 $n=1,\dots,20000$ 的整数常数。该程序的理想含重直线、两个生成元和截断，未把所有有限维商当成直线互异的商。

## 2. 所有共同切向关系的显式上界（P-NTAIL-438 · PROVED）

取正整数 $L$，$A=(a,b)=(9^L,25^L)$，整数 $q>1$ 整除 $\gcd(a-1,b-1)$，$g=\ln q,\ \theta=g/L$。对 $p^e\Vert q$ 取非负整数 $\alpha_p,\beta_p$ 和 $c_p$，要求
$$
 c_p\equiv1\bmod p^e,\quad
       a\equiv c_p^{\alpha_p},\quad b\equiv c_p^{\beta_p}\pmod{p^{se}}.
$$
可用 [TANGENT_FORM §1](TANGENT_FORM.md) 的两种图，允许 $p=2$，允许 $p\mid L$。取非零齐次整式 $P(U,V)$，次数 $1\le d<s$，$H=\ln\|P\|_1$。令
$$
  G_s(P)=\sum_{p^e\Vert q}\min(se,v_p P(\alpha_p,\beta_p))\ln p,
$$
其中零的赋值为无穷。则
$$
 \boxed{\quad
    G_s(P)/s\le sH/2+2ds\ln(12s)+33L\sqrt{d/s}.\quad}              \tag{D4}
$$
特别地，若 $P$ 在各处满足 $P(\alpha_p,\beta_p)\equiv0\bmod p^{se}$，则有
$$
 g\ge 2s\big(H+4d\ln(12s)\big)
       \quad\Longrightarrow\quad s\le1936\,d/\theta^2.             \tag{D5}
$$
这在所示高度范围内把 [TANGENT_FORM (H12)](TANGENT_FORM.md) 的次数依赖从二次降为一次。对于 $g$ 比高度成本小的情形 (H12) 仍有独立意义。

### 2.1 逐次截断与整除

取 §1 的理想 $\mathcal I$，在截断对数坐标中取 $(P)$。乘 $P$ 的非零像由总次 $<s-d$ 的单项式乘 $P$ 给出基，故
$$
    n=\binom{s+1}2-\binom{s-d+1}2=ds-d(d-1)/2,\qquad
    M=2\lceil4\sqrt n\rceil\le10\sqrt{ds}.
$$
记 $c$ 为 $P$ 的正内容。对任意整数 $F\in\mathcal I$，写 $F=\sum f_{ij} X^iY^j$。逐次比较可知，对每个 $0\le k<s$，
$$
          E_k(U,V)=\sum f_{ij}(iU+jV)^k
                  \quad\text{为 }P/c\text{ 的整数倍式}.
$$
因为它正是 $F(e^U,e^V)$ 的第 $k$ 次齐次部乘 $k!$，本原整因子在有理数上整除就可取整数商（逐素数模去分母验证）。记 $m_p=\min(se,v_p P(\alpha_p,\beta_p))$。则
$$
        D_*=\prod_{p^e\Vert q}p^{(m_p-v_p(c))_+}\ \mid F(A),
               \qquad \ln D_*\ge G_s(P)-\ln c .                   \tag{D6}
$$
事实上将 $x_{ij}=i\alpha_p+j\beta_p$ 代入，全部 $\sum f_{ij} x_{ij}^k$ 在 $p$ 处赋值至少 $(m_p-v_p(c))_+$。故 $\sum f_{ij}\binom{x_{ij}}k$ 至多损失 $v_p(k!)\le k$，在 $(c_p-1)^k$ 中全数补回。按 $c_p^{x_{ij}}$ 展开至第 $s-1$ 次，高次项已被 $p^{se}$ 整除。这一步没有将整数同余直接代入带分母的对数级数。

### 2.2 商映射的体积

各截断的 $k$ 次系数表使用 $E_k$，即不除 $k!$。这不改变关于 $(P)$ 的测试，因为每个次数分开。令 $B$ 为乘 $P$ 的上述单项式行矩阵，一行一范数 $e^H$。因此其有理行空间的正交补的饱和格体积对数至多 $\binom{s-d+1}2 H$，用互补整子式或 [JET_INDEX (J5)](JET_INDEX.md)。将补空间右乘从 $X^iY^j$ 到 $E_k$ 的整矩阵，$i+j\le M$。每列一范数至多 $\sum_{k<s} M^k\le(M+1)^s$，算子范数至多 $(M+2)(M+1)^s$。所得像空间等于 $\mathcal I\cap R_{\le M}$ 的正交补。其饱和格体积对数至多
$$
     \binom{s-d+1}2 H+n\big(s\ln(M+1)+\ln(M+2)\big).
$$
即使降秩也成立。可先取被杀掉的核格饱和基再扩充，核体积至少 1，余基投正交商后再施算子，最后饱和只减小体积。

把 $A$ 处的求值行添到这个正交补的饱和整基下，(D1) 保证升秩。每个新最大子式沿新行展开，余子式给出正交于原基的整数行，故由 (D6) 子式都被 $D_*$ 整除。用体积上界，
$$
 G_s(P)\le\ln c+\binom{s-d+1}2 H+n s\ln(M+1)
                 +(n+1)\ln(M+2)+ML\ln25 .
$$
因 $1+\binom{s-d+1}2\le s^2/2$，$n+1\le ns$，$M+2\le12s$，$\ln25<3.3$，除以 $s$ 得 (D4)。在 (D5) 下前两项至多 $g/4$，故 $3g/4\le33L\sqrt{d/s}$。

### 2.3 自检和未解决处

`python3 -I -B -S code/log_dilation.py` 的 `coeff` 用 $(L,p,e)=(1,2,3),(3,7,1),(9,19,1),(15,7,1),(21,7,2)$，$s=3,4,5$，一次、二次及非本原的齐次式。45 个式子、135 个窗口中有 35 次降秩，90 次添加求值行升秩，全部检验最大子式 gcd 的倍率，705 个整数核向量直接验 (D6)。另见 §1.3。这里没有 target 或 lift 方面的额外假设。

若每个 $p$ 可分别取 $P_p$，(D5) 不适用于其总乘积，除非另行证明公共 $P$ 的次数和高度足够。仅由 CRT 与抽屉把各个射影点接成一个齐次式会有约 $s g/d$ 的对数高度成本，代入后不足。尚需低复杂度的共同切向数据。

## 3. 在多处同时伸缩（P-NTAIL-439 · PROVED）

这一步让各中心有自己的理想，连它们的切向系数也可不同。设 $\mathcal Z$ 是复环面内的非空有限集，每个 $P=(p_1,p_2)$ 处在
$(X,Y)=(p_1e^U,p_2e^V)$ 的对数坐标给齐次理想 $J_P$，包含 $(U,V)^{s_P}$，$s_P\ge1$。假设所有局部条件的公共核由有理理想 $\mathcal I$ 给出，即
$$
       \mathbb C[X,Y]/\mathcal I_{\mathbb C}
             \simeq\prod_{P\in\mathcal Z} \mathbb C[[U,V]]/J_P.    \tag{D7}
$$
右侧总维数为 $n\ge1$。对代数数中心按共轭给局部条件即可，下一节写出需要的有理矩阵。中国剩余定理给满射，因为不同中心的极大理想互素，幂也互素（二项式展开 1）。取 §1 的 $A$，$A\notin\mathcal Z$。

对每个通过 $A$ 的有理不可约式 $C$，次数 $u$，假设它在 $\mathcal Z$ 中有零点时支撑差秩为 2，且
$$
           \sum_{P\in\mathcal Z}\operatorname{ord}_P C\le J u^2,
                      \qquad J\ge1 .                              \tag{D8}
$$
只须对 $u\le\sqrt n$ 的式子检验这两项。则令
$$
     K=3+2J,\quad N=\lceil2\sqrt{K n}\rceil .
$$
有与 (D1) 相同的结论，$F\in\mathcal I$，$\deg F\le2N$，$F(A)\ne0$。三个可用例子如下，均令 $Q=(9,25),\ A=Q^L$，$L$ 为正整数。

* 任意奇阶扭点集合可用 $J=2$。
* 任意不同的纯实幂点 $Q^z$，$z$ 为实数且 $z\ne L$，若满足 (D7) 可用 $J=2$。
* 所有点形如 $(\xi9^z,\eta25^z)$，$\xi,\eta$ 为奇阶单位根，$z$ 为奇分母有理数且 $z\ne L$，可用 $J=60002(1+\ln(2n))$。

### 3.1 对数曲率

写 $D_1=X\partial_X,\ D_2=Y\partial_Y$，令 $C_i=D_i C,\ C_{ij}=D_iD_j C$。置
$$
                Z=C_{11}C_2^2-2C_{12}C_1 C_2+C_{22}C_1^2 .
$$
当 $C$ 支撑差秩 2 时，$C,Z$ 互素。给出证明，以防切线在个别点退化。$C$ 在代数闭包上无重因子，且各绝对分量的支撑差秩都是 2。确实首项归一的绝对因子在共轭下构成一个轨道，轨道积有理且整除 $C$，若有秩 1 分量，则共轭者同方向，$C$ 也只有该方向。绝对因子可在代数数上取，或直接用有理函数域的推导如下。

在曲线函数域 $\operatorname{Frac}(\mathbb Q[X,Y]/(C))$ 上，导子 $\delta=C_2 D_1-C_1 D_2$ 非零，因 $C_2$ 不可能是 $C$ 的常倍式。若 $C\mid Z$，则 $\delta(C_1/C_2)=Z/C_2^2=0$。这个函数只能是代数常数。否则函数域在它生成的有理函数域上代数（超越次数为 1），对最小多项式微分，特征零可分性会使导子处处为零。因此在一个绝对分量 $f$ 上 $C_1-\lambda C_2=0$，$\lambda$ 为代数数，可将该常数的整系数最小多项式分解后清分母得到。取 $C_2$ 不恒零的分量。由乘积求导及无重因子，$f\mid D_1 f-\lambda D_2 f$，故该式为常数乘 $f$，每个支撑 $(i,j)$ 的 $i-\lambda j$ 都相同，矛盾。于是 $C,Z$ 在有理数域上互素，亦在复数域上互素，例如齐次倍式空间的交维数扩域不变。$\deg Z\le3u$。

这里的曲率思路来自同时处理幂点的只读研究。下面给出局部伸缩所需的长度形式，避免假设各点光滑。在 $P$ 处令
$$
             G(U,V)=C(p_1 e^U,p_2 e^V)=\sum_{r\ge e} G_r,\quad
             e=\operatorname{ord}_P C\ge1,
$$
$G_r$ 为第 $r$ 次齐次部，$Z$ 在同一坐标中的式子记为 $Z_P$。令 $E=U\partial_U+V\partial_V$。对任意一次齐次式 $x=aU+bV$，
$$
 x\,(G_V,-G_U)=(aG_V-bG_U)(U,V)+(b,-a)EG .
$$
用 $G$ 的 Hessian 对左右同作二次型，径向二次项是 $E^2G-EG$。所以
$$
                  x^2 Z_P\in(EG,E^2G)\subset (G_r:r\ge e),        \tag{D9}
$$
最后包含关系可逐个截断理解。

### 3.2 一个局部范数事实

以下在 $\mathcal O=\mathbb C[[x,y]]$ 取长度为复向量空间维数，选 $x$ 使得 $G(0,y)$ 正好 $e$ 阶，$y$ 为补坐标。$\mathcal O/(G)$ 是 $\mathbb C[[x]]$ 上秩 $e$ 的自由代数，基为 $1,\ldots,y^{e-1}$。事实上模 $x$ 先除以 $G(0,y)$，余式次数 $<e$；减去后除 $x$ 再做，逐次构造唯一余式。$y^e$ 的余式各系数被 $x$ 整除，于是也可写成 $\mathbb C[[x]][y]/(W)$，$W$ 首一且模 $x$ 为 $y^e$。对其中元素 $H$ 写 $\mathcal N(H)$ 为乘法行列式，则
$$
             \dim\mathcal O/(G,H)=\operatorname{ord}_x\mathcal N(H)
$$
含无穷情形。因为在 $\mathbb C[[x]]$ 上每次取赋值最低的非零矩阵元作主元即可消去整行整列，化成对角。

设 $H=\sum_{i=0}^k b_i f_i$，$b_i,f_i$ 任意取在该自由代数中。令 $T$ 为参数。我们有
$$
     \min_j\operatorname{ord}_x [T^j]\mathcal N\left(\sum_i T^i f_i\right)
                        \le\operatorname{ord}_x\mathcal N(H).    \tag{D10}
$$
若右侧有限，模 $x^m$ 截断 $W,b_i,f_i$ 的系数，其中 $m$ 大于右侧。这不改变右端及判断所需的左端精度。现可令复数 $x\to0$。$W$ 的 $e$ 个复根 $\gamma$ 有界，$b_i(x,\gamma)$ 也有界。行列式等于各根值的乘积，重根计重（乘 $y$ 的伴随矩阵三角化）。有
$$
  |\mathcal N(H)|\le c\prod_\gamma\max_i|f_i(x,\gamma)|
      \le c'\max_j\left|[T^j]\prod_\gamma\sum_i T^i f_i(x,\gamma)\right|.
$$
第二步可直接取 $c'/c=2^{ke}(ke+1)$，因为每个多项式的一范数至多为 Mahler 量乘 $2^k$，Mahler 量相乘且不超过乘积式的一范数。第一步仅用在零点附近有界的有限多项式，其常数不进入赋值，亦可在 $|x|\le1$ 用 $|\gamma|\le1+\sum_{i<e}\|[y^i]W\|_1$ 逐项估。若 (D10) 失败，右侧最大值是 $O(|x|^m)$（可取 $m=1+\operatorname{ord}_x\mathcal N(H)$），左侧不可能。证毕。

### 3.3 同一个曲率多项式支付所有中心

在 $C$ 上的每个所取点，置 $l_P=\dim\mathcal O/(G,Z_P)$。由 §1.1 的仿射商界，
$\sum_P l_P\le3u^2$。具体地先将每个局部商截到极大理想的任意有限次幂，仿射商由 CRT 满射到直积。故总长度不超过全局界，截断长度稳定，整个形式商也具有这个上界。最后一步可由连续两阶相等推出，高阶单项式模理想全可写为更高阶，反复作下去所得系数在形式环中收敛。

因 $\operatorname{ord}_x\mathcal N(x)=e$，(D9)–(D10) 给出对除有限多 $t$ 外的全部参数
$$
           \dim\mathcal O/(G,G(tU,tV))\le l_P+2e .                 \tag{D11}
$$
详细地取 $m=l_P+2e+1$，在模 $G$ 后 $(x,y)^{em}\subset(x^m)$。用 (D9) 截到总次 $<em$，令 $f_i=G_i$，可得 $\sum b_i f_i\equiv x^2 Z_P\bmod x^m$。因此 (D10) 给伸缩多项式的乘法行列式至少有一个次数 $<m$ 的 $x$ 系数作为 $t$ 多项式非零。避开它的有限个根即可。这里必须用泛参数，不能事先指定任意比值。

在 (D7) 右侧逐分量取 $B_t$。每个非零 $t$ 的余维仍等于 $\lambda=\dim R/(\mathcal I,C)$。任取有限个参数，同时避开所有成对比值的例外集，对每对先共同逆伸缩再用 (D11) 得
$$
     \operatorname{col}(B_t+B_{t'})\le\sum_{P:C(P)=0}(l_P+2e)
                                              \le K u^2.
$$
如果 $C$ 不过任何中心，余维为零。由 §1.1 的交余维论证，取 $k=\lceil\sqrt{2n/K}/u\rceil$，得到
$$
        \lambda\le n/k+(k-1)K u^2/2\le u\sqrt{2Kn}.                \tag{D12}
$$
若次数 $\le N$ 的理想元素全被 $C$ 整除，则 $u\le2n/(N+2)\le N/(2K)$ 且 $u\le\sqrt n$。§1.2 左端至少 $0.95 Nu$，右端至多 $Nu(1/9+1/\sqrt2)<0.83 Nu$，矛盾。使用 (J6) 时，以任一在 $A$ 非零的理想元素替代 $(X-1)^s$。存在性由 (D7) 和 $A\notin\mathcal Z$ 可知，取过各中心而避开 $A$ 的直线适次幂的乘积，再用理想按有理数定义，取一组有理基中的非零求值者即可。

### 3.4 三种中心的常数

以下每种情形中，秩 1 的有理不可约式过 $A$ 时在 Laurent 环内必为某本原方向 $X^iY^j$ 减 $9^{Li}25^{Lj}$ 的常数倍和单项式因子。因为该方向的一元式有此有理根。各允许中心在该方向的绝对值为 $(9^i25^j)^z$，与真值不同，故不相遇。

对奇阶扭点，$C(P)=0$ 强迫 $C(P^2)=0$，同时平方给圆分域的自同构。$C$ 与其平方拉回互素，§1.1 给交数 $\le2u^2$。逐点的交长度至少为 $e$，因为两式都在极大理想 $e$ 次幂中，商至少有 $e(e+1)/2$ 维。对纯实幂，$C(Q^z)$ 是至多 $\binom{u+2}2$ 项的实指数和。除以第一项的指数再求导，用 Rolle 定理按项数归纳，计重零点数至多 $\binom{u+2}2-1\le2u^2$，每个局部初阶都贡献至少同样的重数。

对第三种按 [ODD_CONTACT (O9)](ODD_CONTACT.md) 有至多 $60000u^2(1+\ln u)$ 个零中心。选一个与 $C$ 互素的偏导，局部两式都在极大理想 $e-1$ 次幂中，故 $\sum(e-1)\le u(u-1)$（只在零点求和）。结合 $u\le\sqrt n$ 即得所列常数。

### 3.5 自检

`python3 -I -B -S code/dilation_centres.py`。对 $(X-1)^i+(Y-1)^j$，$1\le i\le3,\ 1\le j\le4$，在 $(1,1)$ 取 9 阶截断，12 组中 6 组为奇点，检验 (D9) 和 60 组伸缩。在 $(i,j)=(1,3),(3,1)$ 且比值 $-1$ 时，长度为 4 而 $l_P+2e=3$，所以 (D11) 的例外确实必要。这两例 $l_P=1$，由截断后只余常数立即看出，原长度亦为 1。另对 72 个二次首一代数核对 (D10)。这些测试不代替泛参数存在性论证。

## 4. 实际原生轨道上的总精度（P-NTAIL-440 · PROVED）

用 [ORBIT_POOL §1](ORBIT_POOL.md) 的有限组互不相交轨道
$$
       \Omega:\ X^b=9^a Z^c,\quad Y^b=25^a Z^d,\quad
       Z\text{ 的阶为 }j,\qquad e_\Omega=b^2\varphi(j),
$$
$a$ 整数，$b,j$ 正奇数，$(a,b)=(c,d,j)=1$。下文同一行的 $a,b,c,d,j$ 都是当前轨道的参数，$z_\Omega=a/b\ne L$。$L$ 正整数，$A=Q^L$。给各轨道任意正整数 $q_\Omega$，要求两两互素且各自与 $30bj$ 互素。对每个 $p^v\Vert q_\Omega$，$A$ 模 $p^v$ 满足该轨道前两式，某个 $Z\bmod p^v$ 满足 $Z^j=1$ 且模 $p$ 阶为 $j$。例如取 $M_p=rL-t$ 的原生分组时，$r=bj,\ t=aj$，$A^b=Q^a Q^{M_p/j}$，而 $Q^{M_p/j}$ 的联合阶恰是 $j$；这时只要 $r\le M_p$ 就有 $p>r$。若某个其它分组有 $p\mid b$，本节不对该项使用以下提升。

给每个轨道正整数截断 $s=s_\Omega$。可选一非零本原齐次整式 $P_\Omega(U,V)$，次数 $1\le D_\Omega<s$，$H_\Omega=\ln\|P_\Omega\|_1$；也可不选，约定 $D_\Omega=s,\ H_\Omega=0$。对 $p^v\Vert q_\Omega$，逐位提升 $Z$ 到模 $p^{vs}$ 的 $j$ 次根，再将两轴提升到该模数的解 $\tilde X,\tilde Y$，保持原值模 $p^v$。每一步一阶导数是单位。令 $\alpha_p,\beta_p$ 为非负整数，满足
$$
 A_1/\tilde X=(1+p^v)^{\alpha_p},\qquad
 A_2/\tilde Y=(1+p^v)^{\beta_p}\pmod{p^{vs}} .
$$
可取到因为 $(1+p^v)^{p^i}-1$ 的赋值恰为 $v+i$，用奇素数二项式归纳。设
$$
 \begin{aligned}
  g_\Omega&=\sum_{p^v\Vert q_\Omega}
       \min(vs,v_p P_\Omega(\alpha_p,\beta_p))\ln p,
       & n_\Omega&=sD_\Omega-D_\Omega(D_\Omega-1)/2,\\
  n&=\sum_\Omega e_\Omega n_\Omega,
       & M&=2\lceil2\sqrt{(3+2J)n}\rceil ,
 \end{aligned}
$$
未选式子的整项 $g_\Omega$ 取 $s\ln q_\Omega$。轨道非空，$J$ 取 §3 的适用值，允许不同轨道的选取方式不同。则
$$
 \boxed{\begin{aligned}
 \sum_\Omega g_\Omega
   &\le ML\ln25+\ln(M+2)\\
   &\quad+\sum_\Omega e_\Omega
      \left\{\binom{s-D_\Omega+1}{2}H_\Omega
                         +n_\Omega\, T_\Omega\right\},\\
 T_\Omega&=M|z_\Omega|\ln225+s\ln(M+1)+2\ln j+\ln(M+2).
 \end{aligned}}                                                   \tag{D13}
$$
若 $P_\Omega(\alpha_p,\beta_p)$ 在模 $p^{vs}$ 都为零，则 $g_\Omega=s\ln q_\Omega$，而 $n_\Omega$ 由通常的 $s(s+1)/2$ 降至至多 $sD_\Omega$。取 $P_\Omega$ 时，$g_\Omega$ 的定义依赖所取指数代表，(D13) 对每种选法都成立。

### 4.1 一个有理矩阵同时控制所有射影方向

在每个中心的对数坐标使用 §2 的 $(P_\Omega,(U,V)^s)$，未选式子时只用 $(U,V)^s$。在一个轨道上令 $0\le c,d<j$。对任意原始单项式 $X^iY^l$ 展开局部第 $k<s$ 次矩，列为
$$
       X^iY^l (iU+lV)^k .
$$
按 $i,l$ 模 $b$ 的余数分成 $b^2$ 块，在块内去掉共同非零单项式，余下 $X^iY^l$ 因子替换为
$$
        (9^a Z^c)^{\lfloor i/b\rfloor}
                (25^a Z^d)^{\lfloor l/b\rfloor}.
$$
同一 $Z$ 上的两坐标可独立乘 $b$ 次根，故每一块都必须分别满足条件，反之亦然。这里用的是对所有 $b^2$ 个根作可逆的离散傅里叶变换，矩条件均为同一线性子空间。

在 $\mathbb Q[Z]/(Z^j-1)$ 中乘
$$
        \Pi=\sum_{u\mid j}\mu(u)(j/u)
                    \sum_{l=0}^{u-1} Z^{lj/u}.
$$
它在 $j$ 次根上的值是恰为 $j$ 阶的指示函数乘 $j$，由等比和与 Möbius 反演。其一范数至多 $j^2$，像维数 $\varphi(j)$。固定 $\varphi(j)$ 个系数坐标使在像上单射。对每个余数块的每个保留坐标，所得矩表必须逐次属于 $P_\Omega$ 的倍式空间（未选时为零），反之亦然。矩的有理性及 (D7) 随之成立。仅在计算高度时，取到这里的矩阵，对全轨道的列统一乘
$225^{\max(-a,0)\lfloor M/b\rfloor}$ 清分母。每列一范数至多
$$
              225^{M|z_\Omega|}j^2 (M+1)^s ,
$$
负幂时清分母后只用整数的余幂，正幂时用 $i+l\le M$。列数平方根至多 $M+2$，故算子范数对数至多 $T_\Omega$。

取每个坐标处的局部正交补饱和基，用 §2.2 的体积计算，单轨道给出的条件行空间的饱和体积对数至多
$$
      e_\Omega\left(\binom{s-D_\Omega+1}2 H_\Omega+
                                  n_\Omega T_\Omega\right).
$$
合并轨道时直接相加即可。逐组正交投到此前各组张成的正交补，投影核有饱和格基，体积至少 1，新行商体积只减小，最后再饱和。由 §3 可在次数 $\le M$ 的条件行基下添上 $A$ 求值行升秩。

### 4.2 整数矩返回素数幂

必须在模 $p^{vs}$ 验未投影的关系，不能假设所选 $\varphi(j)$ 坐标仍然模 $p$ 单射。对合格整式，回到乘 $\Pi$ 后的全部 $j$ 坐标。每一个齐次矩在有理数上都是 $P_\Omega$ 的倍式，清分母后由本原性是整数倍式。未选式子时全为零。代入所提升的 $Z$，$\Pi(Z)=j\bmod p^{vs}$，因为非平凡几何和的公比减一模 $p$ 非零。清分母因子及 $j$ 都是单位。乘回各块共同的单项式，再将 $(U,V)=(\alpha_p,\beta_p)$ 代入，所以
$$
     \sum f_{il}\tilde X^i\tilde Y^l (i\alpha_p+l\beta_p)^k
$$
在每个 $k<s$ 具有所需的截断赋值。§2.1 的二项式求值同样适用，得各合格整数行在 $A$ 上的值都被整数 $\exp(\sum g_\Omega)$ 整除。最大子式论证遂给 (D13)。

### 4.3 反查与局限

`python3 -I -B -S code/dilation_centres.py` 的 `angular` 取 $(L,p,j)=(1,7,3),(3,19,3),(1,19,9),(1,163,81)$ 和 $s=2,3,4$。实际提升到模 $p^s$，用 $1+p$ 取指数，逐方向测试一次切向式（方向同消失）。12 个矩阵、25 个整数核向量通过。另 [ORBIT_POOL §1.3](ORBIT_POOL.md) 核了含负幂的有理轨道。此处所有结论在 targets 和先前历史选择之前给出，并不以信号方向替代零目标整线。

(D13) 对同一 $\Omega$ 仍需**一条**公共低次、低高度关系，若只给每个素数一条不同的切向，不能把全部素数按最低成本算一次。没有切向式时可退回普通阶数，对大规模中心这仍会受总高度项限制。
