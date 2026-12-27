# 整数平移之后的全部普通幂系数与隔开的一层

接 [TIME_FOLD](TIME_FOLD.md) §1。只读研究从平移消元转向普通幂级数，提出读一个与邻层隔开的系数。本篇保留每个块的真实高次碰撞、阶乘和可变间隔。估计不含平移算子系数的多项式次数。

## 1. 以原始取样长度为准（P-NTAIL-702 · PROVED）

沿用 (TF0)，只用奇素数，允许多列数据 $P_{ia}(T)$，共同 $M>L\ge0$。取有限组任意 $c_{ja}(T)\in\mathbb Z[T]$，$0\le j\le r$。定义
$$
         Q_i(T)=L!\sum_{j,a} c_{ja}(T) z_i^j P_{ia}(T+j)
                           \in\mathbb Z[T] .
$$
给 $p^e\Vert G$ 及相应块 $C$，取 $z_*$ 为此块中任一频率。设
$$
 G_p(b)=\min_{b\le k\le 2b} \{ek-v_p(k!)\},\qquad
 \gamma_p=G_p(M)-eL+v_p(L!) .
$$
$b$ 为非负整数。下标 $p$ 隐含 $e$。上式最小值等于所有 $k\ge b$ 的最小值，因为 $v_p(k!)\le k/(p-1)$，$k>2b$ 时 $ek-v_p(k!)>eb$。特别地 $G_p(b)\ge eb-\lfloor b/(p-1)\rfloor$。令 $u_i=z_i/z_*-1$，则
$$
  \boxed{\quad
      \sum_{i\in C} (1+u_i)^T Q_i(T)
                \ \in\ p^{\gamma_p}\mathbb Z_p\langle T\rangle .
                 \quad}                                          \tag{FG1}
$$
右侧是普通幂系数赋值至少 $\gamma_p$，随次数趋于无穷的级数。平移、乘以普通整数多项式均不减少下界。同一 $p$ 的不同块可各取自己的 $z_*$。

**证明。** 对一列，先对 $F(T)=\sum_{i\in C}(1+u_i)^T P_{ia}(T)$ 作 Newton 展开，系数 $A_k$ 是 $k$ 阶前差分在 0 的值，$k<M$ 时由 (TF0) 等于 0。由 [P690 (TF2)](TIME_FOLD.md) 中的泛函作用到 $(X/z_*-1)^k$ 上得
$$
          A_k=\sum_{i\in C}\sum_{l\le L}
               b_{ial} \binom kl (z_i/z_*)^l u_i^{k-l}
                                      \qquad(k\ge M).
$$
故 $v_p(A_k)\ge e(k-L)$。$\binom Tk$ 的普通幂系数赋值至少 $-v_p(k!)$，逐项在普通幂系数范数收敛且每个系数的赋值至少 $G_p(M)-eL$。这就是 $F$，因为在非负整数上相等，且 $\sum_{j\ge0}\binom Tj u_i^j$ 也收敛到同一类级数。在这一类中非负整数上相等已足够，若差有首个非零项，则在足够大的 $p^a$ 上该项严格支配其余项。代入 $T+j$ 时二项系数为整数。在每列每个平移上乘 $L!z_*^j c_{ja}(T)$ 相加得 (FG1)。无需对 $Q_i$ 的次数再清一次阶乘。

若 $b_{ial}$ 绝对值至多 $B$，$c_{ja}$ 的各普通系数至多 $C_0$（绝对值），列数为 $a_0$，则
$$
     \|Q_i\|_\infty
         \le L!\,a_0(r+1) C_0 B (L+1)(1+r+L)^L z_i^r .            \tag{FG2}
$$
左侧仅取最大系数。对每个 $P_{ia}(T+j)$ 用一范数，直接展开 $\binom{T+j}l$ 即可。特别地，若只剩 $z_i=1$ 非零，其所有普通系数均被 $\prod_{p\mid G}p^{\max(0,\gamma_p)}$ 整除，右侧也无 $r\ln z_{\max}$ 的对数费用。要求是其它 $Q$ 真为零，或至少每个 $p$ 中与该 $i$ 同块者全零。

## 2. 一层上下的成本不对称（P-NTAIL-703 · PROVED）

继续固定 $p,C$，写 $s=|C|$。给 $K\ge0,\ b\ge1$，假设对所有 $i\in C$，
$$
     [T^v]Q_i=0
      \quad(K-b<v<K\ \text{或}\ K<v<K+s).
$$
负指数系数按零。则对 $i\in C$ 有
$$
 \boxed{\quad
    v_p([T^K]Q_i)\ge
       \min\{\gamma_p,G_p(b+s-1)\}
                    -\sum_{\substack{j\in C\\j\ne i}} v_p(z_i-z_j) .
              \quad}                                               \tag{FG3}
$$
尤其在最高非零层，只需留出下间隔。若 $b>K$，下方没有非零项，可在最小值中只用 $\gamma_p$。各 $p$ 可采用不同的下间隔。

**证明。** 写 $\lambda_i=\log(1+u_i)$，用收敛的 $p$ 进对数。这里
$$
    (1+u_i)^T=\sum_{h\ge0}\lambda_i^h T^h/h!,\qquad
    v_p(\lambda_i-\lambda_j)=v_p(z_i-z_j).
$$
第一式可在 $\mathbb Q[T][[u]]$ 上对 $u$ 求导并比常数项，再以 $v_p(u_i)\ge e$ 代入。对数的加法同理用两变量求导。后式对 $\log(z_i/z_j)$ 用首项严格支配余项，因 $p$ 为奇数，$k-v_p(k)>1$ 对 $k\ge2$ 成立。

设 $q_i=[T^K]Q_i$，$0\le h<s$。在 (FG1) 取 $T^{K+h}$ 系数，乘 $h!$。低层贡献的每一项都有指数差 $k\ge b+h$，原 $Q_i$ 的系数为整数，故
$$
             v_p\left(\sum_{i\in C}q_i\lambda_i^h\right)
                       \ge\min\{\gamma_p,G_p(b+h)\}.
$$
以多项式 $\prod_{j\in C,\ j\ne i}(X-\lambda_j)$ 的各系数作线性组合，其 $X^h$ 系数赋值至少 $(s-1-h)e$。由定义 $G_p(b+h)+(s-1-h)e\ge G_p(b+s-1)$（将每个可取的 $k$ 增加 $s-1-h$）。组合只余 $q_i\prod_{j\ne i}(\lambda_i-\lambda_j)$，证毕。

### 2.1 同时取全部素数

对一个指定 $i$，若上述条件在所有相应块都成立，写 $s_p,b_p$ 为各自的 $s,b$。当 $q_i\ne0$ 时，
$$
 \sum_{p\mid G}\min\{\gamma_p,G_p(b_p+s_p-1)\}\ln p
                  \le \ln\|Q_i\|_\infty+\sum_{j\ne i}\ln|z_i-z_j|.
                                                                    \tag{FG4}
$$
最后的费用对每个非零整数差只付一次，因为不同素数幂互素。可逐处先将 (FG3) 与 0 取大来加强，不能假定不同下标的频率恰在模 $p^{e+1}$ 分开。

**缺口。** 取常系数平移式 $\prod_{j\ne i}(E-z_j)^{L+1}$，$E f(T)=f(T+1)$，当然能隔离非零的 $P_i$。每个被删频率用 $L+1$ 阶差分，保留频率的最高系数则乘 $\prod_{j\ne i}(z_i-z_j)^{L+1}$，已经付了全部这些高次差。改用 $c_j(T)$ 时，对 $n$ 个非零频率，$z_i^j P_i(T+j)$，$0\le j<n$，在 $\mathbb Q(T)$ 上行独立（行列式最高次项为各首项乘 Vandermonde）。故可代数隔离，但直接子式累加各行高度。若 $r\ge n$，对全部行同时为零的平移算子也存在。不能将消去 $n-1$ 行的非零小系数解直接当作保留一行的解。在 (FG3) 只要求一层时也要核对该层真正非零。

## 3. 核验

`OPENBLAS_NUM_THREADS=1 python3 -I -B code/fold_gap.py`。31 组非空有理核，含 9 的真实幂及在 7、11、101 上的普通单位。对 $j=0,2$ 平移直接用对数、指数的截断系数核 4002 项，对数取至 80 项，未取项赋值至少 40，所需精度至多 28。核验 215 个非零指定层，其中 49 个在内部，70 个要多扣高次碰撞，119 个下界为正，4 个在正下界取等。另用完整频率消去式及相距 $10^5$ 的系数作 215 次普通幂整除核验。数值只检验公式，不假定存在所需的短消元。结果不使用任何靶值、历史或投影折扣。
