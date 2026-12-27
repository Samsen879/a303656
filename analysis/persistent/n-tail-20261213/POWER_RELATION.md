# 真幂点上的小关系和短截断

这里限定在 $A=(a,b)=(9^L,25^L)$。给出一个无须在预定区间找到对数比新纪录分母的排除法。只读算术协作者提出在最高权的同一直线上再用一次插值行列式，并对有理弧截断比较各处的高度。下列证明不引用外部的线性对数下界。

## 1. 总次数、系数高度与 L 的联合上限（P-NTAIL-392 · PROVED）

设 $L,d$ 为正整数，$F\in\mathbb Z[X,Y]\setminus\{0\}$ 总次数至多 $d$，系数绝对值和为 $e^h$。则
$$
    F(9^L,25^L)=0
     \quad\Longrightarrow\quad
      L\le10^{30}d^3(h+d)\ln^2(2L).                               \tag{F21}
$$

### 1.1 最高权的一元式

设 $B=\ln(2L)$，反设 $L>10^{30}d^3(h+d)B^2$，故 $B>60$。把 $0,\dots,4d$ 乘 $\ln9/\ln25$ 的小数部分放入 $4d$ 个等长区间，取同格差并约分，得
$$
 1\le u\le k\le4d,\quad (u,k)=1,\quad
       |k\ln9/\ln25-u|\le1/(4d).
$$
正性和上界用 $0.68<\ln9/\ln25<0.69$。取 $F$ 非零系数中权 $ui+kj$ 最高者，以同权中 $i$ 最小者的单项式在 $A$ 的值作分母。其余同权项的比为 $x^m$，其中
$$
                 c=9^k/25^u,\quad x=c^L,\quad m\ge0 .
$$
权至少低 1 的项的比至多 $\exp(-(1-1/4)L\ln25/k)<e^{-2L/k}$。因此有一元整式 $R$，
$$
 R(0)\ne0,\quad r=\deg R\le d/k,\quad
    \ln\|R\|_1\le h,\qquad |R(x)|\le e^{h-2L/k}.                   \tag{F22}
$$
$r=0$ 已不可能。

### 1.2 逼近一颗根的代价

取 $R$ 的任一本原不可约因子 $P$，次数 $e\ge1$，根为 $\beta_1,\ldots,\beta_e$，首项 $l$。置
$$
    h'=\ln|l|+\sum_j\ln^+|\beta_j|,\qquad H=h'+1 .
$$
这是 Mahler 量的对数加 1 前后的记号。各根满足 $e^{-h'}\le|\beta_j|\le e^{h'}$（指数的底均为自然常数），下界来自非零整数常数项。所有因子的 $h'$ 计重之和不超过 $h$，由 [HANKEL §1.1](HANKEL.md) 证明的一元 Mahler 乘法及上界。置
$$
 \begin{aligned}
   U&=\lceil10^4 e B\rceil,\qquad
   J=10^4 e k U,\qquad I=\lceil10^4 H\rceil U,\\
   N&=I J,\qquad T=N/U .
 \end{aligned}
$$
有 $10^{16}<N\le2\cdot10^{16} e^3 k H B^2 < L/10^{12}$，因为 $e\le d/k,\ H\le h+1$。以下证明每个根 $\beta$ 满足
$$
                         |x-\beta|>e^{-N}.                        \tag{F23}
$$
若否，因 $x>0$，有 $|\ln|\beta|-\ln x|\le2\exp(H-N)$，故 $L|\ln c|\le2H$。另由 $9^k,25^u$ 为不同正整数及 $\ln25<4$，有 $|\ln c|\ge e^{-4k}$（积分 $1/t$）。

取矩形 $0\le i<4I,0\le j<4J$ 内的整点，记
$$
                X_{ij}=i+Lj,\qquad Y_{ij}=c^i\beta^j .
$$
横坐标互异，因 $4I<L$。纵坐标绝对值的对数与 $X_{ij}\ln c$ 之差至多 $8J\exp(H-N)$。两个这样的误差之和小于 $e^{-4k}$，由 $k,H\le N/10^{12}$ 和 $J\le N$，故纵坐标也互异。

以这些点为列，以 $X^t Y^v$（$0\le t<T,\ 0\le v<U$）为行，秩为 $N$。用 [TANGENT_FORM §1.1](TANGENT_FORM.md) 的半格 argument，此处核对矩形。若行相关，取消失的非零式，除尽 $Y$ 因子。在 $2I\times 2J$ 半格的每点作横平移和纵乘法，所得式都在半格消失。若有公共不可约因子，则其 $4N$ 个逆变换都是原式的互异因子。因为相伴时，逐 $Y$ 系数看 $X$ 的首项，可知每个系数多项式在非零横平移下不变，必为常数。所余不可约一元式只有 $Y$ 能在非恒等的乘法下相伴，已排除。与总次数 $<T+U$ 矛盾。故可取诸式的一个线性组合与原式互素（每个因子排除一个真线性子空间，有限个非零线性式的乘积不恒零）。只含横坐标的原式已被根数排除，其余情形两式消去 $Y$ 的非零 resultant 度 $<2TU$ 却有 $4N$ 个不同横坐标根，矛盾。

### 1.3 同一个子式的两界

选满秩的 $N$ 列，横坐标改用 $z=X/(5LJ)\in[0,1]$。把 $\beta$ 换为不定元 $Z$ 得行列式 $\Delta(Z)$。它的次数至多 $4JNU$，乘 $(5LJ)^{NT}(25^u)^{4INU}$ 后为整数多项式。因 $\Delta(\beta)\ne0$，清分母后与 $P$ 的 resultant 是非零整数。对其它根逐行展开行列式，用 $\ln N\le B$，$\ln(5LJ)\le3B$，$\ln(25^u)+\ln^+c\le4k$，得
$$
 -\ln|\Delta(\beta)|
     \le4e NT B+16 NU I e k+4NUJ H<0.003 N^2.                     \tag{F24}
$$
具体说每颗其它根付 $\ln(N!)+4I NU\ln^+c+4JNU\ln^+|\beta_j|$，另付 $e$ 份清分母和 $4JNU\ln |l|$。三项除 $N^2$ 分别至多 $0.0004,0.0016,0.0004$。

另一方面，令
$$
       f_{t,v}(z)=z^t\exp(5LJ v z\ln c).
$$
每个所选列的元素和 $f_{t,v}(z)$ 值之差至多 $\exp(-0.99 N)$。因为换 $\beta^{jv}$ 为 $x^{jv}$ 的误差至多 $4JU\exp(4JU H-N)$，再乘不超过 $\exp(8IUH/L)$ 的因子，且 $8JU H+8IUH/L<0.002N$。各行 Taylor 系数绝对值乘 $2^{\text{次数}}$ 后的总和至多 $\exp(T+20JUH)\le\exp(0.0021N)$，直接展开指数级数。

逐列取函数值或误差。误差列至少 $N/4$ 的部分，总绝对值至多 $2^N N!\exp((0.0021-0.99/4)N^2)<\exp(-0.2N^2)$。其余项的 $n>3N/4$ 个函数列各展开为 Taylor 级数，次数重复的列成比例，行列式为零。不同次数的 $2^{-\sum j_i}$ 之和至多 $n! 2^n 2^{-n(n-1)/2}$，由增序时第 $i$ 项至少 $i-1$，再放开其余限制。因此这部分至多
$$
          2^{2N}(N!)^2 e^{0.0021N^2}\cdot
                      2^{-(3N/4)(3N/4-1)/2}<e^{-0.18N^2}.
$$
这里 $N>10^{16}$，两式用 $\ln(N!)\le N\ln N$ 和 $\ln2>0.69$ 即足。两部分之和与 (F24) 矛盾，得 (F23)。

### 1.4 从最近根到整个整数式

取 $\beta_1$ 为距 $x$ 最近的根，其余 $|x-\beta_j|\ge|\beta_1-\beta_j|/2$。判别式绝对值的平方根
$|l|^{e-1}\prod_{i<j}|\beta_i-\beta_j|\ge1$，因为不可约式在特征零无重根，判别式为整数（Sylvester 行列式 $\operatorname{Res}(P,P')$ 除去首项及符号，首列均含首项）。对 $i,j>1$ 用
$|\beta_i-\beta_j|\le 2\max(1,|\beta_i|)\max(1,|\beta_j|)$。于是
$$
        \ln |P(x)|\ge -N-e h'-e^2\ge-2N
$$
（一次式直接由 (F23)）。所有因子按重数合计，$\sum H\le h+r$，故 $\ln |R(x)|\ge-4\cdot10^{16} k r^3(h+r) B^2$。由 $k^2r^3\le d^3$ 及 §1.1 的反设，这与 (F22) 矛盾。至此 (F21) 已证。

### 1.5 反查

`python3 -I -B -S code/power_relation.py`。对 $d=1,\ldots,300$，用浮点数提名后以整数幂确认 300 个有理逼近，74 个允许最高权有多个单项式。对 90600 个有符号的 $i$ 差检查次高权差的上界，利用 $|i|\le d$ 在两端做整幂比较，$d\le16$ 另逐值做有理比较。取 36 个小子式作整数插值，还原清分母后的多项式。对三种二次式在共轭根计算范数，与整数 Sylvester 行列式比较，108 次全相等且非零。另对 144 个参数核对 (F24) 及 Taylor 常数。这里测试短矩形的代数计算，矛盾本身使用 §1.2 的大参数。

## 2. 有理弧的截断高度（P-NTAIL-393 · PROVED）

设 $s\ge2$，取 $\mathcal R=\mathbb Q[x]/(x^s)$，$S=1+x$，$T=1+f(x)$，其中 $f\in x\mathbb Q[x]$。也准交换 $S,T$。先按未交换的次序书写。对 $1\le t\le s$ 以 $E_t$ 记次数至多 $t$ 的全部单项式，$h_t$ 为下列 $t$ 行在 $E_t$ 上的饱和高度，亦即其有理行空间所有整点所成格的 Euclidean 体积对数。
$$
           \psi_j(F)=[x^j]F(S,T)\qquad(0\le j<t).
$$
有
$$
     h_l\le 12(l/s)^2 h_s+7l^2\qquad (1\le l\le s/2).             \tag{F25}
$$
重要的是可以让 $f$ 任意弯曲、任意有理分母。证明没有把截断后的整除指数当成原指数的投影。

### 2.1 逐处核对体积

在每个素数 $p$ 处用 $|z|_p=p^{-v_p(z)}$，向量取最大范数，在实处取一范数。置 $b_p(j,t)$ 为 $\ln\sup|\psi_j(F)|_p$，在有理系数、支撑 $E_t$、前 $j$ 行取值为零且系数向量该处范数至多 1 的条件下取上确界。实处 $b_\infty$ 定义相同但再加 $j\ln 2$。每个数非负，取 $(X-1)^j$（实处先除 $2^j$）即可。实处用有理数或实数取上确界相同，因核有有理基，先略缩小后逼近。

有
$$
 h_t-t\ln(t+2)\le \sum_{p\le\infty}\sum_{j<t} b_p(j,t)
                               \le h_t+\binom t2\ln2 .             \tag{F26}
$$
此处求和包括所有有限素数和实处。实处若换为二范数且不加 $j\ln 2$，各上确界之积是原始行体积，由正交化即得。实处换回一范数，每项对数损失不超过 $\frac12\ln|E_t|\le\ln(t+2)$。

有限处按行顺序消去以前的主元，取本行绝对值最大的元为新主元。每行除以所取主元后该行所有元素的该处绝对值至多 1。该主元绝对值正是所求上确界。上界由消元后同值，能取到则因可把当前主元坐标设为 1，其余新坐标填零，倒推解出此前主元坐标，仍都在单位球内。各主元绝对值的积等于所有满阶子式的最大该处绝对值，由主元子式及归一化后的元素上限即得。仅有限多处有非零对数。将最大子式同时清同一分母，再除去分子的 gcd，所得是饱和格的最大子式向量，至多差符号，见 [JET_INDEX §2](JET_INDEX.md) 的整消元。因 $\prod_p|m|_p=1/|m|$ 对非零整数成立，有限处的乘积恰好把原始实体积变成饱和体积。这给出 (F26)。

### 2.2 放大一个系数并平移多次

令 $r=\lfloor s/(2l)\rfloor\ge s/(4l)$。固定 $j<l,\ 0\le i<\lfloor s/2\rfloor$。用 $F^r(X-1)^i$，次数至多 $rl+i\le s$，沿弧在 $rj+i$ 之前为零，该项系数为 $\psi_j(F)^r$。有限处范数至多 1，实处除以 $2^i$ 即可。故
$$
                       b_p(rj+i,s)\ge r b_p(j,l).
$$
对每个 $j$，这些 $i$ 给出的下标互异且小于 $s$，共有至少 $s/3$ 个。先对 $i$ 求和，再对各个 $j$ 使用同一上界，并对所有处相加。由 (F26)，
$$
        h_l\le l\ln(l+2)+12(l/s)^2
                          \left(h_s+\binom s2\ln2\right).
$$
用 $\ln(l+2)\le 2l$ 即得 (F25)。

### 2.3 反查

`python3 -I -B -S code/arc_power.py`。取 5 个长度和 6 个有理 $f$，含零、线性、不同分母和所有次有系数的情形。用整数子式 gcd 和 Gram determinant 分开计算有限处与实处因子。186 个高度，78 个含非平凡的有限处因子，检查 156 对截断，各处合计及总高度均符合 (F25) 的上界。

## 3. 单一有理弧的指数（P-NTAIL-394 · PROVED）

仍取 §2 的有理弧和 $A=(9^L,25^L)$。令 $\mathcal J$ 为所有满足 $F(S,T)=0\bmod x^s$ 的整数式。设
$$
  D_1=\gcd_{F\in\mathcal J}|F(A)|,\qquad
  \lambda=L^{-1}\ln D_1,\qquad
     L\ge 10^{10},\quad \ln I\ge10^{23}\ln^2 L .
$$
给出一个带预算参数 $\mathcal H$ 的形式，以便将来分配给不同部分。
$$
 \boxed{\quad
  h_s\le\mathcal H,\quad\lambda L\le\mathcal H,\quad
  s^2\ln I\le12\mathcal H
  \quad\Longrightarrow\quad
     \lambda^2\le 10^6 \mathcal H/L^{2/5}.
        \quad}                                                     \tag{F26a}
$$
特别地，在 [TORSION_RANK §2](TORSION_RANK.md) 的 (X7) 设定中，若**整个**有理代数是本处的一条弧，可取 $\mathcal H=\lambda L$，于是
$$
                         \lambda\le10^6 L^{3/5}.                  \tag{F27}
$$

**证明。** $\lambda=0$ 显然。任一轴均有 $(X-1)^s$ 或 $(Y-1)^s$ 的关系，故 $\lambda\le4s$，这里同时覆盖两种参数方向。反设 (F26a) 失败，记
$$
    X_0=\mathcal H/\lambda^2<L^{2/5}/10^6,\qquad
    v=\max(1,s/\lambda).
$$
则 $\lambda\ge L/X_0>10^6 L^{3/5}$，$v\le4s/\lambda$，$v^2\le192X_0/\ln I\le X_0$。取
$$
              D=\lceil200v\rceil,\qquad l=\lceil20vD\rceil.
$$
有 $D\le201v,\ D<l\le21vD\le0.11D^2$，且 $l/s\le16884v/\lambda<1/4$。末式用 $v\le\sqrt{X_0}$ 及上述 $\lambda$ 的下界。

把 §2 的前 $l$ 行从 $E_l$ 限制到 $E_D$，投影后饱和高度不升，理由为 [JET_INDEX §2](JET_INDEX.md) 中补上互补外列的子式论证。零关系格秩至少 $(D+1)(D+2)/2-l\ge0.39D^2$。由同篇 §2.1 的正交补体积与方盒抽屉，存在非零整数式 $F$，$\deg F\le D$，使 $F(S,T)=0\bmod x^l$，且由 (F25)
$$
 \begin{aligned}
      h=\ln\|F\|_1
       &\le 3 h_l/D^2 + 2\ln(D+2)\\
       &\le 3\cdot21^2 v^2(12\mathcal H/s^2+7)+2\ln(D+2)
        \le10^6X_0 .
 \end{aligned}
$$
最后一步用 $v^2/s^2\le16/\lambda^2$ 和 $X_0\ge v^2\ge1$。

若 $F(A)\ne0$，因 $F^{\lceil s/l\rceil}\in\mathcal J$，必有
$$
  \ln|F(A)|\ge\lambda L l/(2s)\ge10DL.
$$
但 $\ln|F(A)|\le D L\ln25 +h<5DL$。因此 $F(A)=0$。由 (F21)，
$$
   L\le10^{30}D^3(h+D)\ln^2(2L)
       \le10^{47}X_0^{5/2}\ln^2(2L)/(\ln I)^{3/2}<L .
$$
中间用 $D\le201\sqrt{192X_0/\ln I}$ 和 $h+D\le2\cdot10^6X_0$。最后用 $X_0^{5/2}<L/10^{15}$，$\ln(2L)\le2\ln L$ 和 $\ln I\ge10^{23}\ln^2 L$。矛盾。

对 (F27)，整条弧有 $n=s$，$h_s\le\ln D_1$ 见 [DUAL_SPECTRUM §2.3](DUAL_SPECTRUM.md)。$U=S^{-1},\ V=S^{-2}T$ 在该弧上至少一个有非零一次项，否则 $S,T$ 都没有一次项。这个算子有单个长度为 $s$ 的 Jordan 块，因为其减去 1 后的 $0,\ldots,s-1$ 次幂独立。故 (Z3) 给 $s^2\ln I\le12\lambda L$（$s\ge2$）。$s=1$ 时直接 $\lambda<4$。由此得 (F27)。

**自检。** `code/arc_power.py` 的 `divisibility` 在 $L=1,\ldots,11$、$s=2,\ldots,13$ 和 10 条整斜率弧，直接用 $D_1=\gcd((a-1)^s,b-1-w(a-1))$ 核 29700 个取幂整除。此处 $w$ 为斜率，等式来自理想直接代入。`bounds` 另核 18 组取整和各项常数。不能直接把 (F27) 套到非单弧或将混合谱的 $D_1$ 当作各分量指数的乘积。
