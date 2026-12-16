# 有效的分段对数插值，兼容开根和降周期

本篇承接 [FREE_VALUES](FREE_VALUES.md) §1。取 $L=\lceil D/K\rceil,t=D/K,\ R=2^{198}K^{126}$。仍要求关系格最短无穷范数 $\ge D^{.32}$。对完整循环群及其小例外表 $\mathcal V$，可以让一件短多项式在每处给出一段很长的连续整数，在小分母分数标号上也有指定值。只读研究提出用短乘法关系、相位移位、降低周期，并保留错误重合的局部精度。以下同时处理各个分母。

## 1. 结论（P-NTAIL-783 · PROVED）

任给正整数 $Q,H,U$，满足
$$
                 Q H^2 U^6\le D/R^{16}.                           \tag{LG1}
$$
在每个 $p$ 选 $q_p\mid d_p,\ q_p\le Q$，记 $m_p=d_p/q_p$。这些商均大于 $4H$。存在同一个正整数 $C$ 和整多项式 $P(X,Y)$，使
$$
         \ln C\le D/R,\qquad \deg P\le3D/K,\qquad
                         \ln\|P\|_1\le2D/K.                       \tag{LG2}
$$
每个 $p$ 有一个 $f_p:\mathbb Z/m_p\to\mathbb Q$ 满足
$$
 \begin{split}
       C f_p(n)&\in\mathbb Z,\qquad
        P(9^n,25^n)\equiv C f_p(n\bmod m_p)\pmod {p^{e_p}}
                                         &&(n\in\mathbb Z),\\
       f_p(k+a/b)&=k+a/b
        &&(|k|\le H,\quad 0\le a<b\le U,\quad (b,m_p)=1),\\
       \#\{n\bmod m_p:f_p(n)-f_p(n-1)\ne1\}&\le (R+1) U^2 .
 \end{split}                                                       \tag{LG3}
$$
第二行左边按模 $m_p$ 解释分数，右边是通常有理数。第一行的负幂以当地单位计算。并且 $P(1,1)=0$。对 $Q=U=1$ 可取 $H=\lfloor\sqrt D/R^8\rfloor$。也可把 $Q$ 取到 $\lfloor D/R^{20}\rfloor$，留下 $H=\lfloor R^2\rfloor,\ U=1$。$R<D^{.000025}$ 由起点处的对数和导数可查。

不能忽略 $C$。它允许精度损失，$\sum_p\min(v_p C,e_p)\ln p\le D/R$。当 $W$ 小于这笔费用时，(LG3) 对实际的模读数可能是空的。若 $W\ge D/K^{1/20}$，则 $P(A)=C$，因为 $P(A)-C$ 的绝对值小于 $e^W$，并且被全部 $p^{e_p}$ 整除；同理可读一小段真整数。本文不把长达 $H$ 的模关系当作同长度的真等式。

## 2. 给例外表指定真值（P-NTAIL-781 · PROVED）

取 P780 的 $I,\mathcal V$，$r=\sum\ell_Z\le R$。用其环面支撑连同 $\mathbf1=(1,1)$ 的并集 $\mathcal S$。每点度数至多 $R$，高度至多 $R$。定义
$$
      \phi(Z)=\frac{1}{2[F:\mathbb Q]}
               \sum_{\sigma:F\hookrightarrow\overline{\mathbb Q}_3}
                                  v_3(\sigma Z_1)
$$
其中 $F$ 是任何包含 $Z_1$ 的数域，$v_3(3)=1$。用共同扩域或取范数均可知无关选择。它对同乘相加，对有理共轭不变，$\phi(A)=1$，在扭点为零。用 $F=\mathbb Q(Z_1)$ 见分母不超过 $2R$，且 $|\phi(Z)|\le h(Z)/(2\ln3)$，因为正负赋值各自的平均绝对贡献都至多 $h(Z)/\ln3$，见 [ADELIC_PROFILE](ADELIC_PROFILE.md) §1.1 的积公式。

存在正整数 $C_0$ 被 $1,\ldots,U$ 和所有 $\phi$ 的分母整除，以及一件整式 $J_0$，满足
$$
 \begin{gathered}
  \deg J_0\le 4R^2,\qquad
  \ln(C_0+\|J_0\|_1)\le R^8+2U^2,\\
  J_0-C_0\phi(Z)\in (X-Z_1,Y-Z_2)^{\,r+1}
                                \qquad(Z\in\mathcal S).            \tag{LG4}
 \end{gathered}
$$
选整数 $0\le s\le(|\mathcal S|)^2$ 使 $x_Z=Z_1+sZ_2$ 互异，每对至多排除一个。对 $T=X+sY$ 作一元 Hermite 插值，次数小于 $N=(r+1)|\mathcal S|\le4R^2$，在每个 $x_Z$ 指定常数 $\phi(Z)$ 及随后 $r$ 个零 Taylor 系数。核元素被 $\prod_Z(T-x_Z)^{r+1}$ 整除，故有唯一解。因数据共轭不变，解的系数有理。

为显式控制共同分母，将系数及 1 看作同一射影点。各坐标是增广阵的最大子式共同比例，行由 $\binom ja x_Z^{j-a}$ 及右端组成。按每行最大模、在复处另付 $N!$，所得射影高度至多
$$
   \ln(N!)+N\big(N\ln2+N\max_Z h(x_Z)+\max_Z h(\phi(Z))\big)< R^7 .
$$
这里 $h(x_Z)\le R+\ln(1+s)$ 且 $h(\phi(Z))\le\ln(4R^2)$。清成互素整数向量，含 1 的坐标给正共同分母，展开 $T=X+sY$ 再乘 $(\lceil2R\rceil)!\, U!$ 补足分母即得 (LG4)。

对于 $\eta=\theta_p^n$ 若 $\lambda_{p,n}(Z)>0$，则
$$
      v_p(J_0(\eta)-C_0\phi(Z))
                          \ \ge\ (r+1)\lambda_{p,n}(Z).            \tag{LG5}
$$
这是整多项式在当地整点的展开。由于常数项真相等，不会出现先在一个分母不整的基上求系数再误当作整系数的问题。

## 3. 同一个误差账单覆盖所有位置（P-NTAIL-782 · PROVED）

在每处用 $\lambda_{p,n}$ 如 (FV2)，$\mathbf1$ 也参与，$\lambda_{p,0}(\mathbf1)=e_p$。对 $Z,Z'\in\mathcal S$，$0\le a<b\le U,\ 0\le a'<c\le U$ 且 $(bc,m_p)=1$，考虑两个标号 $n,n'$ 和整数 $|k|\le 2H$，满足
$$
             n+a/b-(n'+a'/c)\equiv k\bmod m_p.
$$
记 $s=bc k-ac+a'b$。称下面的**真关系**不成立时为误合：
$$
            (Z/Z')^{q_pbc}=A^{q_p s}.                            \tag{LG6}
$$
除法和乘幂均逐轴。对全部误合，取 $\min(\lambda_{p,n}(Z),\lambda_{p,n'}(Z'))$ 的最大值 $\alpha_p$，空则为零。则
$$
 \sum_p\alpha_p\ln p \ \le\
             10^5 K^2 R^5 Q H^2 U^6 .                             \tag{LG7}
$$

事实上只在两处精度均正时有贡献。由 $bc(n-n')\equiv s\bmod m_p$，在这两精度的较小者上，(LG6) 模意义成立。固定 $Z,Z',q_p,b,c,a,a',k$，若 (LG6) 失败，选一个轴的左、右比减 1，是非零代数数，次数至多 $R^2$，高度至多
$$
    \ln 2+Q U^2(2R+4H\ln25) \le 32 Q U^2 R H .
$$
相应赋值可支付上述较小精度，不必乘 $n,n'$ 的选择数。由积公式，对所有素数每处取一个嵌入，正赋值乘 $\ln p$ 的和至多次数乘高度；即使每处用了不同的嵌入也成立。$Z,Z'$ 至多 $4R^2$ 对，$q_p$ 只含 3、5，至多 $4K^2$ 种，分数至多 $U^4$ 对，$k$ 至多 $5H$ 个。相乘即得 (LG7)，包括分数精度。

取
$$
           a_p=\min(e_p,\lfloor R\alpha_p\rfloor),\qquad
           C_1=\prod_p p^{a_p}.
$$
由 (LG1)、(LG7)，$\ln C_1\le10^5K^2 D/R^{10}$。只在 $a_p<e_p$ 时选出满足 $\lambda_{p,n}(Z)>\alpha_p$ 的全部 $(n,Z)$ 作为中心来源。这时 $\mathbf1$ 在 0 处一定入选。每个 $Z$ 至多给一个位置，因为 $\Gamma_p$ 模 $p$ 互异。在任何 $\beta_{p,\theta_p^n}>a_p$ 的位置，取到几何支撑上最大 $\lambda$ 的点必被选中，因 $\beta\le r\max\lambda$，且 $\beta$ 为整数。

## 4. 拼成周期函数，并使用 P780

先在 $a_p<e_p$ 时，对每个已选 $(n,Z)$ 和允许的 $a/b$，取中心 $w=n+a/b\bmod m_p$。欲在 $w+j$ 给值
$$
                   f_p(w+j)=\phi(Z)+a/b+j,\qquad |j|\le H.       \tag{LG8}
$$
若两段重合，两个中心的差等于某个 $|k|\le2H$ 的整数模 $m_p$。由两精度都严格大于 $\alpha_p$，(LG6) 必真。施加 $\phi$ 得
$\phi(Z)-\phi(Z')=s/(bc)=k-a/b+a'/c$，故两段完全相容。若 $a_p=e_p$，只用 $(0,\mathbf1)$ 的各个分数中心；它们也相容，因为非零的 $bc k-ac+a'b$ 绝对值至多 $4HU^2<m_p$。这里最后一个不等式由 (LG1) 及 $d_p>D/2$ 得到。

按模 $m_p$ 的正方向，从各段左端开始逐步加一，到下一左端换为指定值；若左端重合就只用一次。每个已指定位置之前最近的左端距它至多 $2H$，故不违背 (LG8)。可能的跳变只在各左端，数量符合 (LG3)。$C_0 f_p$ 处处为整数。

令 $C=C_0C_1,\ J=C_1 J_0$。每处都满足
$$
      C f_p(n)-J(\theta_p^n)\equiv0\pmod {p^{\beta_{p,\theta_p^n}}}.
$$
当 $\beta\le a_p$ 由 $C_1$ 即知，其余位置用达到最大 $\lambda$ 的已选点，(LG8) 取零分数和零移位，再用 (LG5) 及 $\beta\le r\max\lambda$。在 $n=0$ 位置，差本来就等于零。

为保 $P(1,1)=0$，把差在每处写成 $(\eta_1-1)g_{1,\eta}+(\eta_2-1)g_{2,\eta}$。$\eta\ne\mathbf1$ 时选其中一个单位作除数，另一个系数取零，恒等元则两者全零。各 $g$ 仍被该处 $p^\beta$ 整除。用 P780 两次，取去齐次短式 $G_1,G_2$，令
$$
                 P=J+(X-1)G_1+(Y-1)G_2 .
$$
由 $\theta_p\equiv A\bmod p^{e_p}$ 得 (LG3)。由 (LG1) 中 $U^6\le D/R^{16}$ 及 $R^{30}<D^{.001}$，
$\ln(C+\|J\|_1)\le R^8+2U^2+10^5K^2D/R^{10}<D/R$。两修正项的总一范数 $\le4\exp(t+20K)$，次数至多 $I+1$，给出 (LG2)。

## 5. 核查及未决处

`python3 -I -B -S code/log_segments.py`。24 组真周期和取幂所得的二阶测试，后者用 $A^p\bmod p^2$ 保持周期，在 $\phi$ 处同步乘 $p$。检验 464 个真关系、16486 个误合，3408 个误合达到第二位。80 个含小分母的循环拼接检验 45584 条段内指定值，合计 592 个跳变；另查 168 个 Hermite 精度。P780 的格提升见该文 §5。

这里只用惰性素数的真实幂，不由模标签抽取前序历史，不作 P-z0 或 P-proj 变更。已有 $C+P(Y)-P(AY)$ 在每个 $\Gamma_p$ 上仅于少数**模 $m_p$ 剩余类**可能非零，且常数项为 $C$。把所有标签加起来右边仍允许总和 $d_p C$，不能凭少数跳变就说 $p^{e_p}\mid C$。没有证明这些跳变与低次数同时不可能。
