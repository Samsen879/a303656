# 交比方程的正维解与高重数判别式

## 1. 两类解（P-NTAIL-465 · PROVED）

设 $j\ge2$，$n=2j-1,\ J=j^2$，采用 [STAR_JETS §2](STAR_JETS.md) 的 $g_e=1+u_i v_l,\ D=\prod g_e$，$L=2J$。在素数 $p=mH+1$ 的有限域上，$A=\mu_H$。取任意有限的非负整数指标集 $\Gamma$，$|\gamma|=\sum_e\gamma_e\le C m$，$C\ge1$。写
$$
 F_\gamma=g^{H\gamma},\quad
 h\ge16\text{ 为整数},\quad
 s=nh,\quad t=(n+1)h,\quad R=(n+10)h<p,\quad I=2^{18}n L R.
$$
假设 $I+Ls\le Cp$，而且
$$
 \big([y^\alpha] F_\gamma(x)/F_\gamma(x+y)\big)_
                    {|\alpha|<R,\ \gamma\in\Gamma}
          \quad\text{在 }\mathbb F_p(x)\text{ 上满行秩}.            \tag{M1}
$$
例如可用 [STAR_JETS (J8)](STAR_JETS.md)，$C=J$。只计 $g_e(x)\in A$（所有 $e$）的点 $x\in\mathbb F_p^n$。这些点可分为两类，满足

* 第一类总数至多 $(3Cp/h)^n$。
* 第二类全部使同一个非零多项式 $\Delta(x)$ 消失到至少 $h_*$ 阶，其中
$$
  A_*=(R-s)\binom{s+n-2}{n-1},\quad
  h_*=\lceil A_*/2\rceil,\qquad
       2n\deg\Delta\le 2^{40}n^2 J R\, h_* .                     \tag{M2}
$$

系数允许在代数闭包 $k$ 中。这里的 $h$ 是重数参数。

### 1.1 低阶消失与反代

用 $c=(c_\gamma)$ 表每项次数至多 $i$ 的多项式向量，写
$$
 \begin{split}
   P_c(x)&=\sum_\gamma c_\gamma(x) F_\gamma(x),\\
   B_c(x,X)&=\sum_\gamma c_\gamma(X) F_\gamma(X)/F_\gamma(x),\\
   Q_\alpha(c)(x)&=D(x)^{|\alpha|}[y^\alpha]B_c(x,x+y).
 \end{split}
$$
$Q_\alpha(c)$ 是次数至多 $i+L|\alpha|$ 的多项式。展开 $F_\gamma(x+y)/F_\gamma(x)$ 中每个因子，只需 $g_e(x)$ 的分母幂次至多 $|\alpha|$。每个增量分子的 $x$ 次数至多 2，补足分母后即得。令 $K_{d,i}$ 为 $Q_\alpha(c)$ 对 $|\alpha|<d$ 全部**恒零**的向量空间。若 $a$ 是所计解，则
$$
        Q_\alpha(c)(a)=D(a)^{|\alpha|}
                                   [y^\alpha]P_c(a+y).
$$
故 $c\in K_{d,i}$ 在这些点给至少 $d$ 重消失。

记 $N_v=\binom{v+n}{n},\ D_v=N_{v-1}$。在 $i=I$ 的全向量空间上，线性输出 $(Q_\alpha(c))_{|\alpha|<R}$ 的 $k$ 维数至少 $D_R N_I$。只保留 (M1) 里 $D_R$ 个独立列。若输出全零，在 $k(x)[[y]]$ 中有 $B_c(x,x+y)=0\bmod(y)^R$。换 $x=X-y$，由于非零分母在 $y=0$ 仍为非零有理函数，可得
$$
              \sum_\gamma c_\gamma(X)
                     F_\gamma(X)/F_\gamma(X-y)=0\bmod(y)^R .
$$
由 (M1)，全部 $c_\gamma$ 为零。因而限制到 $K_{t,I}$ 后，输出维数仍至少为 $D_R N_I-D_t N_{I+Lt}$。

### 1.2 一个大的非零子式

在 $K_{t,I}$ 上取 $k$ 基作为列，输出为 $D_R$ 行。若在 $k(x)$ 上秩为 $B$，选取 $B$ 个坐标（行）即可区别所有输出，故上述维数至多 $B N_{I+LR}$。因此
$$
       D_R-B\le n L R D_R/I+D_t <A_*/2.                           \tag{M3}
$$
第一项用 $N_I/N_{I+LR}=\prod_{i=1}^n(1-LR/(I+LR+i))\ge1-n LR/I$。核对第二步：
$$
 \begin{split}
 \frac{A_*}{D_R}
 &=\frac{10nh}{R}\prod_{i=0}^{n-2}\frac{s+i}{R+1+i}
       \ge10\left(\frac{n}{n+10}\right)^n
                  \left(1+\frac1R\right)^{1-n}
       \ge10 e^{-11}>1/8192,\\
 \frac{D_t}{A_*}
 &=\frac{n+1}{10n}\prod_{i=1}^{n-1}\frac{t+i}{s+i-1}
       \le\frac{n+1}{10n}e^{1+1/h}<2/5 .
 \end{split}
$$
用 $n\ge3,\ h\ge16$，$e^{17/16}<3$，且 $nLR/I=2^{-18}$。指数的有理比较可用 $e<11/4$（从 $1/4!$ 项起用比值 $1/5$）和 $e^{1/16}\le16/15$。

取任一非零 $B$ 阶子式为 $\Delta$，次数至多 $D_R(I+LR)$。故 $2n\deg\Delta/h_*< 2^{15} n(I+LR)\le2^{40}n^2 J R$。

### 1.3 分量上的导数

看 $K_{h,I+Ls}$ 的全部 $P_c$ 的公共零点。总次数至多 $I+Ls+2CmH\le3Cp$。孤立的合格点作为第一类。每个点至少 $h$ 重，按 [STAR_JETS §1.2 (J1)](STAR_JETS.md)（取 $c=n$ 的情形，含超额方程）得第一项。

余下的合格点 $a$ 位于某个正维不可约分量 $W$。对 $c\in K_{t,I},\ |\beta|<s$，有
$$
            D^s\partial^{[\beta]}P_c=P_{c'},\qquad
                            c'\in K_{h,I+Ls}.                    \tag{M4}
$$
这里 $\partial^{[\beta]}$ 是 Hasse 导数。令 $c'_\gamma(X)=D(X)^s\partial^{[\beta]}(c_\gamma F_\gamma)(X)/F_\gamma(X)$，同 §1.1 得次数界。$B_{c'}(x,X)=D(X)^s\partial_X^{[\beta]}B_c(x,X)$。将 $x$ 固定，后者对 $X-x$ 消失至少 $t-|\beta|\ge h$ 阶，证完。因 $D(a)\ne0$，$P_c$ 所有 $<s$ 阶导数在 $W$ 上为零（在 $W$ 的非空开集消失，或直接在整环中约去 $D^s$）。

### 1.4 在奇点也有横向损失

在 $W$ 的坐标环局部化于 $a$，记极大理想为 $\mathfrak m$。有 $\mathfrak m^R\ne\mathfrak m^{R+1}$。否则有限个生成元的列 $v$ 满足 $v=C_0 v$ 且 $C_0$ 各元在 $\mathfrak m$，$\det(1-C_0)$ 为单位，故 $v=0$。这是正维整环在闭点的局部化，有非零的坐标差，矛盾。由 $R<p$，存在以 $a$ 为零的线性式 $\ell_1$，其 $R$ 次幂不在 $\mathfrak m^{R+1}$。否则以所有坐标差作带任意系数的线性组合，取 $R$ 次幂后系数比较（无限域，所有多项式系数中的多项式组合数可逆），便有上述理想相等。于是 $\ell_1^v\notin\mathfrak m^{v+1}$ 对 $0\le v\le R$ 都成立。

将 $\ell_1$ 补成线性坐标 $(\ell_1,\ell_\perp)$。在 $a$ 的总阶 $<R$ 的 Taylor 空间里，考虑
$$
       \ell_1^{d-|\eta|}\ell_\perp^\eta,\quad
                        s\le d<R,\quad|\eta|<s .
$$
这些单项式的张成空间与 $K_{t,I}$ 的 $P_c$ 的 Taylor 像只有零交。若有非零交，取最低非零层 $d$，在该层取 $|\eta|$ 最大的非零系数，作用相应横向 Hasse 导数。坐标变换后该阶导数是原坐标同阶 Hasse 导数的线性组合，故仍在 $W$ 上消失。然而在 $\mathfrak m^{d-|\eta|+1}$ 模下只剩 $\ell_1^{d-|\eta|}$ 的一个非零倍数，矛盾。这个空间维数是 $A_*$，无需假设 $W$ 光滑，也没有把横向方向预先固定给所有点。

在合格点 $a$ 处，输出矩阵只是 Taylor 矩阵逐行乘以非零量，故秩至多 $D_R-A_*$。由 (M3) 其 $B$ 阶子式在该点至少 $h_*$ 重消失，因常数列消元后至少 $h_*$ 列在该点全零。此即第二类。

## 2. 数值反查与适用范围

在本目录执行 `python3 -I -B -S code/grid_minor.py`。574 组参数逐项核对 (M2)、(M3)，另有 105 组直接以完整二项式比值核对维数。对 780 个横向单项式检查导数消去，对 256 列有理级数作逆向平移检查，含 4 张全部 $g_e\in\mu_H$ 的点表。数值只检验分步恒等式。此处没有对小 $p$ 强行应用 $R<p$ 的整套参数。

全篇处理交比在子群的条件，尚未从真实目标推到这样的点。没有对目标作随机性假设，未控制零目标，也没有把总点数作为已给定低位时的条件比例。
