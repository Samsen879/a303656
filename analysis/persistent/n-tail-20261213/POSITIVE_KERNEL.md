# 真实幂点的正系数分离

## 1. 为什么只在原点附近计数还不够

给有限个互异素数 $p>5$，令 $d=D_p=[h_p,g_p]$。选 $\langle9,25\rangle$ 的生成元 $z\bmod p$，写 $9=z^a,25=z^b$。生成元存在，例如有限域有限乘法子群可把各素数幂部分的最长阶元素投到该部分后相乘，所得阶是群指数，根数界给出它等于群阶。把每颗的全部
$$
         \theta=(ta/d,tb/d)\pmod 1,\qquad (t,d)=1
$$
放进 $\Theta\subset\mathbb T^2$，相同点只放一次。也允许更大的共轭稳定点集。若非零整数多项式 $F$ 在全部 $(e(\theta_1),e(\theta_2))$ 消失，其中 $e(x)=\exp(2\pi i x)$，且**系数非负**，两轴宽度至多 $W$，则
$$
                     \sum_p\ln p\le W\ln225+\ln\|F\|_1 .          \tag{PK1}
$$
确实平移到 $[0,W]^2$ 后仍在各点消失。代入 $(X^a,X^b)$ 得到能被首一整式 $\Phi_d$ 整除的整式，因为全部本原根都为零点。模 $p$ 的 $z$ 也是 $\Phi_d$ 的根，由 $X^d-1$ 的分解及准确阶知之。故平移后的正整数读数为各 $p$ 倍数。这里完全没有用 $z_p$，包括零目标与任何固定的旧目标。为使 (PK1) 有用，宽度和对数范数两项都要小。

## 2. 实系数所需的宽度（P-NTAIL-581 · PROVED）

设非空有限 $\Theta\subset\mathbb T^2$ 关于取负对称，距离用每轴到最近整数距离的最大值。整数 $B\ge2,M\ge1$ 满足
$$
        \|\theta\|_\infty\ge1/B,\qquad
        \#(\Theta\cap R)\le M
$$
对所有 $\theta\in\Theta$ 和环上任意闭的轴平行边长 $1/B$ 方格 $R$ 成立。设
$$
          n=16B,\quad L=200MB,\quad
          \mu=4^{-3M}(2n^4)^{-5M}.
$$
则在 $[0,2L]^2$ 的整点上有正实数 $w_j$，满足
$$
 \sum_j w_j=1,\quad \sum_j w_j e(j\cdot\theta)=0\quad(\theta\in\Theta),
 \qquad \frac{\mu}{(2L+1)^2}\le w_j\le\frac1{(L+1)^2}.           \tag{PK2}
$$
这里及 §3 的构造受只读研究给出的 Fejér 插值和一条仿射线启发。以下给出具体常数。

**近二阶点。** 把 $\|2\theta\|_\infty<1/B$ 的点先取出，它们在三个非零半格点为中心的方格里，共至多 $3M$ 个，因为零中心被第一条排除。每对 $\pm\theta$（允许相等）选一轴 $i$，使 $\theta_i$ 到 $1/2$ 的距离 $<1/(2B)$，用 Laurent 多项式
$$
  (X_i^{-1}-2\cos(2\pi\theta_i)+X_i)/(2-2\cos(2\pi\theta_i)).
$$
系数非负，总和 1，两端各至少 $1/4$，在这对点消失。

**分组。** 余下各对取为一个顶点。两对中有点距 $<1/B$ 时连边。固定一个代表元，所有邻居各有代表元在它周围边长 $2/B$ 的方格中，至多 $4M$ 个。顺序着色用至多 $4M+1\le5M$ 色。同色所有点连同零点两两距至少 $1/B$。

**同色插值。** 对一种颜色的所有点 $C$，置
$$
 K(x)=\prod_{i=1}^2\left|n^{-1}\sum_{0\le j<n}e(jx_i)\right|^2.
$$
$K(0)=1$。在 $C\cup\{0\}$ 的阵 $K(x-y)$ 中，每列对角外和至多
$$
       4\left[(1+2/256)^2-1\right]<1/10.
$$
确实对各轴的圆距离 $u_i$ 记 $m_i=\lfloor 2B u_i\rfloor$。给定两个 $m_i$ 及符号至多一个点，因为同箱各轴差至多 $1/(2B)$。$(0,0)$ 不能计入，符号至多四种。$m_i>0$ 时该因子由几何和及 $\sin(\pi u_i)\ge2u_i$ 至多 $(256m_i^2)^{-1}$，又 $\sum_{m\ge1}1/m^2\le2$。

在 $C$ 上解 $\sum_{y\in C}K(x-y)c_y=-K(x)$。把矩阵写成单位阵加扰动，取逆的几何级数得唯一实解 $\sum|c_y|\le1/9$，由唯一性 $c_y=c_{-y}$。函数
$$
                 K(x)+\sum_{y\in C} c_y K(x-y)
$$
每个 Fourier 系数都在 $K$ 对应系数的 $8/9$ 至 $10/9$ 倍之间。归一到系数和 1 后得到一个在 $C$ 消失的正系数核，支撑为半宽 $n-1$ 的整数方盒，角点系数至少 $1/(2n^4)$。这里只断言系数的符号。

**补盒。** 把全部因子相乘，得两轴半宽 $r_i\le3M+5M(n-1)<L/2$ 的核，角点系数至少 $\mu$。再卷积两轴半宽 $L-r_i$ 的均匀整数盒。对 $[-L,L]^2$ 内任一点，可以逐轴选择前一盒同号角点使差在后一盒内，故新系数不低于 $\mu/(2L+1)^2$，也不超过均匀核最大值。平移即得 (PK2)。

## 3. 共轭闭合下的同阶下界（P-NTAIL-582 · NEGATIVE STRUCTURAL）

取 $m\ge1$ 整数，$r$ 为 3 的非负整次幂，$c$ 为不超过 $r$ 的最大 5 幂（含 1），$S\ge100m$ 为整数。另取
$$
  L_0=rS,\qquad d=3^\alpha5^\beta,\quad\alpha,\beta\ge1,\quad
    rm\mid d,\quad c\mid d,\quad d\ge10^4 m L_0^2,\quad B=d/(rm).
$$
对下列 $i$ 取全部本原共轭点
$$
 \begin{split}
 I&=\{S\le i\le2S:\ (i,c)=1,\ ((c+ri)(c+2ri),15)=1\},\\
 \Theta&=\{t(c+ri,c+2ri)/d\bmod1:\ i\in I,\ (t,d)=1\}.
 \end{split}
$$
两轴阶都恰为 $d$。此时
$$
 \|\theta\|_\infty\ge L_0/(3d),\qquad
 \max_R\#(\Theta\cap R)\le26m,\qquad
 W>\frac d{1000r}=\frac{mB}{1000}                               \tag{PK3}
$$
对任何非零、系数非负、在这些点消失的实 Laurent 多项式成立，$W$ 是两轴宽度的较大者，$R$ 同 §2。故 (PK2) 一般不能把 $M$ 换成 $o(M)$ 或把离原点的最短距离作为唯一尺度。即使取 $r=c=1$ 也成立。在该特例中可取 $S$ 直到 $\lfloor\sqrt{d/(10^4m)}\rfloor$，条件只需此值至少 $100m$。本构造只给形式标签，未声称存在相应素数。

### 3.1 反变换和局部个数

在整数提升上把 $(u,v)$ 变为 $(2u-v,v-u)=(cX,rY)$，矩阵行列式为 1。$X,Y$ 都是整数，且
$$
            (X,D')=1,\qquad Y\equiv iX\pmod {D'},\qquad D'=d/(cr).
$$
因为 $X\equiv t\bmod d/c,\ Y\equiv it\bmod d/r$。若 $|u|,|v|<L_0/3$，则 $|X|<L_0/c,\ |Y|<2S/3$。于是 $cr|Y-iX|<3L_0^2<d$，只可能 $Y=iX$，与 $X\ne0$ 矛盾。由此得距离下界。

在一个边长 $rm$ 的闭方格取提升，则 $X$ 范围宽至多 $3rm/c\le15m$，$Y$ 范围宽至多 $2m$。同一 $i$ 不能给两个点，因为
$$
     |\Delta Y-i\Delta X|\le2m+30mS<D'
$$
且 $i>2m$。反之一个点不能有两个 $i$，因 $(X,D')=1$ 且 $D'>S$。设至少命中两个标签，各写成
$$
                       Y_i=i X_i+n_iD'.
$$
所有这些直线共交于某点 $(U,V)$。确实，任取三个标签 $i,j,k$，把直线方程均在 $(X_k,Y_k)$ 代入，每个残差至多 $2m+30mS$。把三式分别乘 $j-k,k-i,i-j$ 后相加，变量项全消，残差和是 $D'$ 的倍数且绝对值至多 $3S(2m+30mS)<D'$，故为零。于是 $n_i$ 关于 $i$ 仿射，得到共交。两个标签时直接取交点。

写 $Z_i=X_i-U$，则 $Y_i-V=i Z_i$。各 $Z_i\ne0$，否则交点就是命中点，在另一标签的直线上，已排除。$Z_i$ 之间的差都是整数，$iZ_i$ 之间也一样。若 $\min|iZ_i|\le4m$，全部 $|Z_i|\le6m/S$，故 $Z_i$ 相同，命中至多 $2m+1$ 个。否则设 $T=\min|i Z_i|/S$，各 $Z_i$ 同号，$T/2\le|Z_i|\le1.5T$。不同的 $Z_i$ 至多 $1+\min(15m,1.5T)$ 个，每个固定值的命中数至多 $1+\min(2m,4m/T)$，由 $iZ_i$ 间距至少 1 且至少 $|Z_i|$。$T<1$ 时乘积不超过 $3(1+2m)$，$T\ge1$ 时不超过 $1+15m+4m+6m\le26m$。

### 3.2 一条积聚的仿射线

有 $|I|\ge S/6$。当 $r=1$ 时每 15 个连续整数有 3 个合格，$3\lfloor(S+1)/15\rfloor\ge S/6$ 由 $S\ge100$。当 $r>1$ 时模 3 自动合格，模 5 至少两类合格。反设 $W\le d/(1000r)$，平移到普通多项式 $F$ 并使系数和为 1。置
$$
        \zeta=e(1/d),\quad P(z)=F(\zeta^c z,\zeta^c z^2),\quad
        R_0=8\pi rS/d .
$$
旋转 $P(1)$ 的各项使相角以零为中心得 $|P(1)|\ge\cos(2\pi cW/d)>.99$。在圆 $|z-1|=R_0$ 上有 $|P(z)|\le(1+R_0)^{3W}\le\exp(24\pi S/1000)$。而 $\zeta^{ri},i\in I$ 是 $|z-1|\le R_0/2$ 内的互异零点。每个这样的零点把中心上界乘至多 $1/2$。具体地，把 $P(1+R_0 z)$ 中的这些线性因子 $z-\lambda$ 分别换成 $1-\bar\lambda z$，单位圆模不变，新中心值由圆周平均控制。故
$$
                    |P(1)|\le\exp(24\pi S/1000)\,2^{-S/6}<.99,
$$
矛盾。

### 3.3 和真幂点的距离

对于 $r>1$ 的构造，即使全部标签都来自真实素数，按 $25/9=z^{ri}$（可重选生成元）这些素数的积整除 $25^{d/r}-9^{d/r}$，按 $81/25=z^c$ 又整除 $81^{d/c}-25^{d/c}$。因此真实算术已有与 (PK3) 宽度同量级的上界。$r=c=1$ 时 $81/25$ 有全阶，$25/9$ 至少统一降了一个 3 因子（$3\mid i$）。仍只有 $O(S)$ 条方向。此例检验实插值的障碍，不能据此对 T 的余集下结论。

## 4. 对指定正权的整数化检验（P-NTAIL-583 · PROVED）

取 (PK2) 的任一解，或任意有限支撑盒中全正、和为 1 的实消失权 $w$。以下要求 $\Theta$ 是共轭稳定的扭点集。令 $V$ 是消失权的实线性空间，$l=\dim V\ge1$，
$$
 \Lambda=V\cap\mathbb Z^N,\qquad D_w=\operatorname{diag}(w),\qquad
 V'=D_w^{-1}V,\quad\Lambda'=D_w^{-1}\Lambda ,
$$
其中 $N$ 是系数个数。$V$ 为有理空间，因为把每个共轭轨道的消失写成模 $\Phi_d$ 余数为零就是有理线性方程。故两个格在各自空间中满秩。对实数 $H>0$ 置
$$
\begin{split}
 \beta_w(z)&=\inf_{u\in V^\perp}\|D_w(z+u)\|_2
                   =\|\operatorname{proj}_{V'}D_w z\|_2,\\
 s_w(H)&=\sup_{0\ne z\in\Lambda^*}
          \frac{\operatorname{dist}(H\langle w,z\rangle,\mathbb Z)}{\beta_w(z)},
 &\rho_w(H)&=\operatorname{dist}(H\mathbf1,\Lambda').
\end{split}
$$
对偶格只在自身的实张成中取。分母等式因 $D_wV^\perp=(V')^\perp$。$z\mapsto\operatorname{proj}_{V'}D_w z$ 把 $\Lambda^*$ 同构到 $(\Lambda')^*$，逐项配对及维数即得。因此分母非零且下确界为正。则
$$
       s_w(H)\le\rho_w(H)\le 3l\,s_w(H).                         \tag{PK4}
$$
特别地，当 $6l\,s_w(H)<H$ 时，有全正整数消失权 $f$ 满足
$$
             H w_j/2<f_j<3H w_j/2,\qquad
             \sum_p\ln p\le W\ln225+\ln(3H/2)                    \tag{PK5}
$$
第二式要求 §1 的命中假设、支撑盒从零起两轴至多 $W$。允许 $w,H$ 依赖整个素数面板。

**证明。** 给一般 $l$ 维满格 $M$ 和向量 $x$，以 $s$ 表示 $\operatorname{dist}(\langle x,y\rangle,\mathbb Z)/\|y\|$ 在非零 $y\in M^*$ 上的上确界，$\rho$ 为 $x$ 到 $M$ 的距离。配最近点得 $s\le\rho$，$s=0$ 时在对偶基上读出 $x\in M$。设 $s>0$。由 [KUMMER (Z9)](KUMMER.md) 的格 Gaussian 展开（一般实满格按 [DUAL_SPECTRUM §1.1](DUAL_SPECTRUM.md) 换基）有
$$
 \Theta_t(x)=\sum_{v\in M} e^{-\pi\|x-v\|^2/t^2}
  =\frac{t^l}{\operatorname{covol} M}
         \sum_{y\in M^*} e^{-\pi t^2\|y\|^2}\cos(2\pi\langle x,y\rangle).
$$
按右端 $x=0$ 的 Gaussian 权作概率。$\Theta_t(0)$ 随 $t$ 增，由右端求导得 $\mathbb E\|y\|^2\le l/(2\pi t^2)$。在任意紧正参数区间可逐项求导，因每个格球计数为至多多项式增长（用基坐标界）。以 $\cos u\ge1-u^2/2$ 作用在最近整数的偏移上，得
$$
 1-\pi l s^2/t^2\le\frac{\Theta_t(x)}{\Theta_t(0)}
        \le 2^{l/2}\exp(-\pi\rho^2/(2t^2)).
$$
上界拆去一半指数，余和至多 $\Theta_{\sqrt2 t}(0)\le2^{l/2}\Theta_t(0)$。令 $t^2=2\pi l s^2$ 得 $\rho^2\le4l s^2(1+l/2)\ln2\le9l^2s^2$。用 $x=H\mathbf1,M=\Lambda'$ 得 (PK4)，最近点乘回 $D_w$ 后由 (PK1) 得 (PK5)。

**原算术的必要限制。** 设 $G$ 为 §1 的命中素数之积，$y_j=9^{j_1}25^{j_2}$。即使没有任何正性，整数消失式的读数也为 $G$ 倍数。则
$$
             H\langle w,y\rangle<G/2\quad\Longrightarrow\quad
                              s_w(H)\ge H.                         \tag{PK6}
$$
因为 $z=\operatorname{proj}_{V}(y/G)$ 在对偶格且与 $w$ 有正内积，$\beta_w(z)\le\|D_w y\|_2/G\le\langle w,y\rangle/G$。此处取最近整数恰为 0。故不能假定在 (PK2) 选出平滑实权后任意多项式倍数的取整损失都会小。这里只归约了指定权的逼近，(PK6) 没有证明实际存在很大的 $G$。

## 5. 数值和反查

运行 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/positive_kernel.py`（NumPy）。33 个非空频率表，322 个着色组、271 个半格对，浮点最大非对角列和 $0.000957$ 以下。精确整数检查 42 组 $m,r$，其中 $m\le25$ 时逐点检查选中局部框内的整数同余候选及共交。这里不穷举所有 $d$ 次根。另在 $p=7$、阶 3、$2\times2$ 系数盒上，对 90 个权和倍数诊断 (PK4) 及 (PK6)，最近点和对偶方向只用有限截断。浮点不作为证明。脚本已排除奇数网格在 $B=2$ 时的空样本。

反查了 (PK3) 中 $r=1$ 时 $i$ 为 3 的倍数，不能要求两个商都保持全阶。闭盒接缝按提升计，不同点具有不同的 $i$ 的断言仅用于同一小方格。上述引理没有使用任何目标分布、局部块投影或替代历史测度，尚无 (PK5) 所需的完整整数化界。
