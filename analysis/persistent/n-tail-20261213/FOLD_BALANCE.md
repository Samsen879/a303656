# 多列折叠的共同读数上限

在 [LOG_OPERATOR](LOG_OPERATOR.md) 中，多组折叠若所用的每一端点行均在同一空间 $U$，则可以用同一套消对数关系，多次收取整除。需要先知道此类独立读数能有多少。只读复核提出以向量多项式的 jets 定出密度，再用碰撞矩阵控制投影。本篇保留两个投影的对角扣除，并允许对每个指标独立线性组合折叠行。

## 1. 线性形式的界（P-NTAIL-700 · PROVED）

$U$ 为 $s>0$ 维复向量空间。给子空间 $E_i\le U$（$1\le i\le n$），置 $D=\sum_i\dim E_i>0$。设 $\kappa\ge1$ 且
$$
                 \sum_i\dim(E_i\cap V)\le\kappa\dim V
                         \qquad(V\le U).                          \tag{FB0}
$$
$B$ 为任意列数为 $n$ 的复矩阵。设存在 $C=LB$ 使 $C_{ii}=1,\ |C_{ij}|\le\rho$ 对全部 $i\ne j$ 成立。定义
$$
            \mathcal T=\left\{(u_i)_i\in\bigoplus E_i:
                         \sum_i B_{ji}u_i=0\quad(\forall j)\right\},
                     \qquad t=\dim\mathcal T .
$$
则
$$
        \boxed{\quad t\le (D-t)(\kappa-1)\rho^2,\qquad
                    t/s\le\frac{\kappa(\kappa-1)\rho^2}{1+(\kappa-1)\rho^2}.
                        \quad}                                    \tag{FB1}
$$
在 $n\ge2$、单一全 1 行、全部 $E_i=U$ 时，$t=(n-1)s,\ D=ns,\ \kappa=n,\rho=1$ 取等。

### 1.1 同时改变内积

选定坐标等距识别 $U=\mathbb C^s$。任意 $\epsilon>0$ 可取一个 $g\in\mathrm{GL}(U)$ 使各 $gE_i$ 的正交投影 $A_i$ 满足
$$
                       \sum A_i\preceq(\kappa+\epsilon)I .         \tag{FB2}
$$
以下自足证明。令 $R_i$ 是 $E_i$ 的列正交基，在可逆收缩 $g$ 上取
$$
    F(g)=\frac12\sum_i\ln\det(R_i^*g^*gR_i)-\kappa\ln|\det g|.
$$
其下确界有限。否则取 $F(g)$ 趋负无穷的序列，写 $g=W\operatorname{diag}(e^{-a_j})Q$，$W,Q$ 酉，$0\le a_1\le\cdots\le a_s$，取子列使 $Q$ 趋于 $Q_0$。对每个 $i$ 在 $Q_0 R_i$ 上按行号从小到大贪心取行基 $J_i$。这些子式沿子列一律远离零。对尾部 $j,\ldots,s$，$J_i$ 在其中的个数是 $Q_0 E_i$ 与该坐标子空间交的维数，因前段诸行的秩等于所选前段行数。由 (FB0) 数目和至多 $\kappa(s-j+1)$，以 $a_j-a_{j-1}$ 加权（$a_0=0$）得 $\sum_i\sum_{j\in J_i}a_j\le\kappa\sum_j a_j$。各列体积采用相应子式下估，得到 $F(g)$ 一致下界，矛盾。

置 $H=(\sum A_i-\kappa I)_+$，即保留正本征值的半正定部分。沿 $g(u)=\exp(-uH)g,\ u\ge0$ 仍为可逆收缩。和 [P546 §2](FRAME_ENERGY.md) 同样对 Gram 行列式求导，得
$$
   F'(0)=-\|H\|_F^2,\qquad
   F''(u)=2\sum_i\|(I-A_i(u))HA_i(u)\|_F^2\le 2n\|H\|_F^2 .
$$
这里 $A_i(u)$ 投到 $g(u)E_i$，$F$ 沿此路径求导。取 $u=1/(2n)$ 至少下降 $\|H\|_F^2/(4n)$。足够接近下确界即给 (FB2)。不要求下确界达到。

### 1.2 同时扣除两个对角

对每个 $E_i$ 和 $\mathcal T$ 同施上述 $g$，折叠线性方程不变。在 $U^n$ 上令 $P$ 为新 $\mathcal T$ 的正交投影，$P_{ij}=A_iP_{ij}A_j$。由 $(C\otimes I)P=0$，
$$
        t=-\sum_{i\ne j}C_{ij}\operatorname{tr}(P_{ji}),\qquad
              |\operatorname{tr}(P_{ji})|
                     \le\|P_{ji}\|_F\|A_j A_i\|_F .
$$
投影恒等式给
$$
 \sum_{i\ne j}\|P_{ji}\|_F^2=t-\sum_i\|P_{ii}\|_F^2
                               \le t-t^2/D.
$$
最后一步用 $P_{ii}$ 仅支撑在 $g E_i$，把所有块的本征值一起用 Cauchy。另一方面
$$
  \sum_{i\ne j}\|A_j A_i\|_F^2=\operatorname{tr}((\sum_i A_i)^2)-D
                                      \le(\kappa+\epsilon-1)D.
$$
代回得 $t^2\le\rho^2(t-t^2/D)(\kappa+\epsilon-1)D$。令 $\epsilon$ 趋零，并以 $D\le \kappa s$ 证明 (FB1)。仅改变内积用于极限，未将投影极限的核秩当作原核秩。

## 2. 带高重端点的折叠（P-NTAIL-701 · PROVED）

设 $U\subset\mathbb C[X]_{<M}^a$，$z_i$ 为互异正整数。对某个 $0\le r<d<M$，设映射
$$
      f\longmapsto (f,f^{[1]},\ldots,f^{[r]})
$$
在**一般点取值**后是单射，即取 $U$ 的常数基作列，所成矩阵在 $\mathbb C(X)$ 上秩为 $s$。这包含标量 $s\le r+1$ 的情形（取不同次数为基，用 P693 文末的 Wronskian 最高项）。置
$$
       E_i=\{f\in U:(1-z_i X)^d\mid f\},\qquad
       \kappa=(M-1)/(d-r).
$$
则 (FB0) 成立。对每个 $V\le U$ 取 $\dim V$ 阶的非零 jet 子式。其次数至多 $(M-1)\dim V$。在每个 $x_i=1/z_i$ 处可分别换基，使 $\dim(E_i\cap V)$ 列各有因子 $(1-z_i X)^{d-r}$，子式只改变非零常数。按不同根求和即得。若更细地扣去选中各行的导数阶数，可相应改小该子式的次数界。

对 [P690](TIME_FOLD.md) 的 $G>1$ 与所有分块，$B$ 取全体块指示行。用 $w_p=e_p\ln p,\ W=\ln G$，有
$$
   C_{ij}=\frac1W\sum_{p:\ i,j\ \text{同块}} w_p,\qquad
       0\le C_{ij}\le\frac{\ln|z_i-z_j|}{W}\quad(i\ne j) .         \tag{FB3}
$$
$C$ 的第 $i$ 行用各自含 $i$ 的块作加权平均，右界用所有同块模数的乘积整除非零差。若异指标最小、最大值为 $b_-,b_+$ 且 $b_-<1$，因 $\mathbf1$ 在行空间，减去常数 $(b_-+b_+)/2$ 后把对角正规到 1，(FB1) 可用
$$
                \rho=\frac{b_+-b_-}{2-b_+-b_-}.
$$
另可取到 $B$ 行空间的 Hermitian 正交投影（行取通常的右乘投影），逐行除以本行对角元，或任意其他满足 §1 的矩阵。纯实块时无共轭约定问题。

例如令 $H=\max_i\ln z_i$，用 $\rho=H/W$，$\beta=\kappa H/W$。即便 $D>0$，若 $0<\beta<1$，也有
$$
                        t/s\le\beta^2<\beta.                      \tag{FB4}
$$
因此若一种高度估计需要在同一个 $U$ 中具有 $t(d-r)W\ge s(M-1)H$ 才可闭合，用这里的**独立**折叠列数不可能满足。若用更小的实际高度、消元时扣除公因子、或 $U$ 不满足一般点 jet 单射，则不能从这里断言失败。特别地，任给一个多列算子并不自动给出此单射。该限制没有给真实 $W$ 上界，还需在所选 $U$ 下独立下估 $t$。

## 3. 计算

`OPENBLAS_NUM_THREADS=1 python3 -I -B code/fold_balance.py`。96 个标量和 60 个向量系统。标量系统由实际的 7、11 及 9、25 的幂给出分块，直接以有理 Hasse 矩阵算 $E_i$。向量例沿坐标乘该坐标所列全部端点因子的 $d$ 次幂，$r=0$ 可用，含二元立方体奇方向配对等一般分块。以平均矩阵和行投影各自中心化前后检查 592 次 (FB1)，其中 144 次 $t>0$，48 次 $t>0,\rho<1$，56 次正 $t$ 取等。这里只检验折叠代数，未用任何固定或历史 targets 信息，未删零线或放宽低位投影。
