# 在一组圆分碰撞上同时转移

只读研究建议把所有短关系一起送往特征零。下文改用同一个非零子式，按所有圆分共轭的几何平均给每一行估价。对平方自由的乘积，行数乘以行高的主项由 $k^2$ 降至 $k^{3/2}\ln q$（$q$ 只含因子 3 和 5，$k\le q$）。这使 [ARCH_PACK](ARCH_PACK.md) 的秩界可直接用于大特征下的非零目标交点。

## 1. 碰撞差式的共轭行高（P-NTAIL-518 · PROVED）

设整数 $q\ge3$，$\zeta=\exp(2\pi\mathrm i/q)$，$A=q/\varphi(q)$，
$$
             C_q=\sqrt A\sum_{d\mid q}d^{-1/2}.
$$
若 $q$ 只含因子 3 和 5，则
$C_q\le\sqrt{15/8}/((1-1/\sqrt3)(1-1/\sqrt5))<7$
（用 $\sqrt{15/8}<1.37,\ 1/\sqrt3<.58,\ 1/\sqrt5<.45$）。
以下对所有 $l\in(\mathbb Z/q)^\times$ 平均。对非负整数向量 $u=(u_i)_{i\bmod q}$，$k_0=\sum u_i,\ U^2=\sum u_i^2$，令
$$
           B_l(T)=\prod_i(T-\zeta^{li})^{u_i}.
$$
则
$$
 \mathbb E_l\ln\max(1,\sup_{|T|=1}|B_l(T)|)
                \le k_0/q+C_q U\ln q .                            \tag{PT1}
$$

**证明。** 写 $r=1-1/q$。对 $|w|=1$，
$|1-w|\le 2|1-rw|/(1+r)$，平方后右边减左边的分子为 $(1-r)^2|1+w|^2$。且 $\ln(2/(1+r))\le1/(2q-1)\le1/q$。在 $w=\zeta^{li}/T$ 处用绝对收敛的对数级数（对几何级数逐项积分）得
$$
 \ln\max(1,\sup|B_l|)\le k_0/q+
     \sum_{\nu\ge1}\frac{r^\nu}{\nu}\left|\sum_i u_i\zeta^{li\nu}\right|.
$$
对所有 $l\bmod q$ 的平方和是 $q\sum_{q\mid(i-j)\nu}u_i u_j$。把 $i$ 按模 $q/(\nu,q)$ 分组，每组至多 $(\nu,q)$ 个，用 Cauchy 得该和至多 $q(\nu,q)U^2$。故仅取单位的绝对值平均至多 $\sqrt{A(\nu,q)}U$。又
$$
 \sum_{\nu\ge1}\frac{r^\nu}{\nu}\sqrt{(\nu,q)}
 \le\sum_{d\mid q}\sqrt d\sum_{d\mid\nu}\frac{r^\nu}{\nu}
 =\sum_{d\mid q}\frac{-\ln(1-r^d)}{\sqrt d}
 \le\ln q\sum_{d\mid q}d^{-1/2}.
$$
即得 (PT1)。

现在取 $u\in\mathbb Z^q\setminus\{0\}$，正负部 $u^\pm$ 各满足 $\|u^\pm\|_1\le k,\ \|u^\pm\|_2\le Z$，$k\ge1$ 为整数。取任意 $c\bmod q$，置
$$
 P_{u,c}=\prod_i(T-\zeta^i)^{u_i^+}-\zeta^c\prod_i(T-\zeta^i)^{u_i^-},
 \qquad R_{u,c}=T^{-v_T(P_{u,c})}P_{u,c}.
$$
因正负部支撑不交，$P$ 在特征零以及本原的降模下都非零。$R$ 的常数项在特征零非零。取各 $l$ 下的系数二范数，乘除 $T$ 的幂不改变此范数。展开单位圆上模方的积分平均即得系数二范数的平方。由三角不等式与 $a+b\le2\max(1,a)\max(1,b)$ 对 $a,b\ge0$ 成立，
$$
      \mathbb E_l\ln\|R_{u,c}^{(l)}\|_2
           \le B:=\ln 2+2k/q+2C_q Z\ln q.                        \tag{PT2}
$$

## 2. 共同根和整批关系（P-NTAIL-519 · PROVED）

取任意有限组上述 $(u,c)$，同一 $q,k,Z$。若全部 $R$ 在 $\mathbb C$ 上没有公共根，则
$$
 \sum_{p:\ q\mid p-1}\frac{\ln p}{\varphi(q)}
      \sum_{z:\ \operatorname{ord}_p z=q}
      |\{t\in\mathbb F_p^\times:\ \forall (u,c),\ R_{u,c}^{(z)}(t)=0\}|
                      \le 2k B.                                   \tag{PT3}
$$
$p$ 取素数，此处上标 $z$ 表示 $\zeta\mapsto z$。每个 $p$ 的每个 $z$ 可计多个不同 $t$。整组关系须预先固定。

**证明。** 若 $D=\max\deg R=0$，降模不会将 $P$ 变成零多项式，故无公共根贡献。若 $D\ge1$，取组内一个次数为 $D$ 的 $R_0$。所有 $T^j R$，$0\le j<D$，张成次数小于 $2D$ 的空间。事实上，在模 $R_0$ 下由 Euclidean 算法有全部 $R$ 的多项式线性组合为 1。乘以所需余式再约掉系数中的 $R_0$，可用次数小于 $D$ 的乘子实现任一余式。而 $R_0$ 的倍数已齐全。于是可选 $2D$ 行组成非奇异方阵。选择一次，在各共轭中使用相同行。按 [ARCH_PACK §2](ARCH_PACK.md) 和 [SHIFT_SPACE §2.1](SHIFT_SPACE.md) 的幂基整数展开与 Vandermonde 换基，整行列式的绝对值就是各复嵌入行列式绝对值之积，非零。逐一正交化行向量不增加长度，故由 (PT2)，其对数至多 $2D\varphi(q) B$。

在特征 $p$ 按各 $z$ 分块，块内每个公共根贡献独立亏秩，因为根数至多 $D$ 且不同根的求值列有非零 Vandermonde 子式。公共根是指所有降模式的公共根，所选几行可以有更多根。即使部分行降次，原列数不动。由整行初等变换，每亏一秩多出一个 $p$ 因子。对任意有限组 $p$ 相乘得 (PT3)，故亦可取上确界。

特别地，给定 $p,z,\ t\ne0$，$J\subseteq\mathbb Z/q$ 满足 $t\ne z^i$ 对每个 $i\in J$。若
$$
                     \ln p> 2k\varphi(q)B,                       \tag{PT4}
$$
则存在**同一个** $\alpha\in\mathbb C^\times$，使支撑在 $J$ 的全部上述向量与标号满足
$$
 \prod_i (t-z^i)^{u_i}=z^c
     \quad\Longrightarrow\quad
 \prod_{i\in J}\gamma_i(\alpha)^{u_i}=(\zeta^c,0),
\quad
 \gamma_i(\alpha)=
 \begin{cases}(\alpha-\zeta^i,0)&\alpha\ne\zeta^i,\\
               (1,1)&\alpha=\zeta^i
 \end{cases}
$$
（左积只用 $J$，右积在 $\mathbb C^\times\times\mathbb Z$）。取所有前件成立的关系，若空集任取非零 $\alpha$，否则 (PT3) 迫使有复公共根。去掉 $T$ 的全幂保证根非零。若等于某个 $\zeta^i$，则相应的 $u_i$ 必为零，否则两项恰一项消失。转移结论随即成立。

## 3. 取真实短群的一段（P-NTAIL-520 · PROVED）

设 $p$ 为素数，$H,f\mid p-1$，$f$ 的素因子皆在 $\{3,5\}$ 内。给定任意 $a,b,t\in\mathbb F_p^\times$，
$$
 S\subseteq\{y\in\mu_f:\ t-a y\in b\mu_H\},\quad \rho=|S|/f,\qquad
 K=\lceil\ln(2H)\rceil\ge8,\qquad N=10^6 K.
$$
则
$$
 \boxed{\quad \rho f<N\quad\text{或}\quad
           \rho\ln p\le 200 N^{5/2}\ln(5N/\rho).\quad}              \tag{PT5}
$$

**证明。** 若 $\rho f\ge N$，按任意次序累乘 $f$ 的素因子直至首次得到 $q\ge N/\rho$，有 $q<5N/\rho$。把 $\mu_f$ 分成 $\mu_q$ 陪集，至少一个 $y_0\mu_q$ 有不少于 $N$ 个命中。取其中 $N$ 个互异点 $y_0 z^i$，$z$ 本原，得集合 $J$。在 $t_0=t/(a y_0)\ne0$ 下所有 $t_0-z^i$ 落入同一非零的 $\mu_H$ 陪集。它们的平方自由子集乘积至多 $(N+1)H$ 种。

取 $k=N,\ Z=\sqrt N$。若 (PT4) 成立，每个子集乘积的碰撞都是 $c=0$ 的关系（同一个子集自行碰撞可略），故同时转移到 $\gamma_i(\alpha)$。移去可能等于 $\alpha$ 的一个短根，由 [ARCH_PACK §1](ARCH_PACK.md) 可选至少 $(N-1)/120000-1$ 个乘法独立的元，这里用整数关系空间在有理数上的秩，取标准基的像的一组基即可。由 $\ln2>.69$，
$$
 (N-1)/120000-1>1.45 K+21+\log_2K
                 >\log_2((N+1)H)
$$
（第一式用 $\log_2 K\le K,\ K\ge8$）。独立子族的全部平方自由乘积在有限域也两两不同，矛盾。故
$$
 \ln p\le2N\varphi(q)(\ln2+2N/q+14\sqrt N\ln q)
      \le40N^{3/2}q\ln q,
$$
代入 $q<5N/\rho$ 得 (PT5)。

例如 $K\ge2^{64}$ 时，$f\ge K^{12},\ \rho\ge K^{-8}$ 强迫
$\ln p\le10^{19}K^{21/2}\ln K$，而 $f\ge K^2,\ \rho\ge(\ln K)^{-4}$ 强迫
$\ln p\le10^{19}K^{5/2}\ln^5 K$。两处 $\rho f\ge N$，后者由 $K/(\ln K)^4$ 递增且起点已大于 $10^6$。两处 $\ln(5N/\rho)\le10\ln K$。

## 4. 自检与未解部分

在 [AFFINE_LISTS](AFFINE_LISTS.md) 的应用中，固定所有先前 targets、行与两轴的旧位后，须在实际剩下的两个乘法陪集取 $H,f$，逐一以 $a,b$ 吸收已固定的因子。结论对每次选择同时有效，但只计互异短根，不对任意相关的高位分布给概率。短轴重复次数、两轴独立性与共用避开者仍须分别证明。$t=0$ 时 $P$ 可以含 $T$ 因子，且交点可为整条线，禁止此用法。没有从小块向任意投影或提升截面推断。

重放 `python3 -I -B -S code/packet_transfer.py`。用 fibrekit 惰性素数、$q=3,5,7,9,15$、每个样本取至多 42 个子集得到 1829 个差，1494 个带非零标号，删去 85 个 $T$ 因子。在模 2521 选出满秩的 77 组做精确整数行列式，全部有预期素因子并满足粗一范数界。另 36 组模该素数未选出满秩子式，不断定其特征零秩。做 455 个 Fourier 平方和对照（含精确配对计数）、45 个浮点共轭均值诊断、216 个陪集与 61 个参数检查。换底与门槛的数值诊断不代替上面的不等式。

(PT5) 只从逐素数账上排除了极大特征。对于 $\ln p$ 与 $K$ 同阶的质数，仍需跨素数同时收款或更强交点界。即使每个表单独有一个小的秩证书，也不能给所有表只收一次 (PT3) 的右端。未得 T 或 (N)。
