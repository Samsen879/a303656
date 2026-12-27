# 多幂映射的全部碰撞和短轴导数

这里把 [MANY_SHIFTS](MANY_SHIFTS.md) 的普通点 jet 用在任意高次。每组碰撞都会占用一部分余维，这些费用能同时相加。也检查一条选短整数系数的证法为什么会被同一现象阻断。思路包括两位只读研究者给出的高次空间和短轴低秩测试。

## 1. 任意高次和所有碰撞（P-NTAIL-506 · PROVED）

在域 $k$ 上取 $s\ge3$ 个两两不同的非零元 $c_i,\ 0\le i<s$。写 $A_i=1-c_iT$，$H$ 为正整数，$V_n$ 为下列多项式的 $k$ 线性空间，
$$
             \prod A_i^{H e_i},\quad e_i\ge0,\quad\sum e_i=n.
$$
假设前 $s-1$ 个因子张成的同类 $V_d$ 在 $t=1/c_{s-1}$ 处的前 $H$ 项 Taylor 系数满秩，$d\ge1$。一组显式的充分条件是令 $r=s-2\ge2$，取整数 $B\ge2$，
$$
  10r^2 B^{r-1}\le H\le 1+(r+1)\lfloor9B^r/10\rfloor,\qquad
  d=8(r+1)r(B-1).
$$
此时还要特征为零或大于 $Hr(B-1)$。由 [MANY_SHIFTS (MS2)](MANY_SHIFTS.md)，将每个 $A_i$ 换成非零常数乘 $T-1/c_i$ 即可。以下其余断言只需满秩假设。

置 $W=H(d-1)+1$。对每个 $n\ge d$，
$$
                \operatorname{codim}_{k[T]_{\le nH}} V_n\le W .    \tag{FG1}
$$
在任意扩域中取任意有限个互异的普通点 $t$（即所有 $A_i(t)\ne0$），用
$$
        \lambda(t)=[A_0(t)^H:\ldots:A_{s-1}(t)^H]
$$
分组，大小记 $N_\lambda$。则有
$$
 \boxed{\displaystyle
   \frac{\sum_\lambda(N_\lambda-1)^2}{2(s-1)}
    \le\sum_\lambda\sum_{j\ge0}(N_\lambda-1-(s-1)j)_+
    \le W .}                                                       \tag{FG2}
$$

**证明。** 在上述 $t=1/c_{s-1}$ 处，前 $s-1$ 因子给出初阶 $0,\ldots,H-1$。乘 $A_{s-1}^{Hj} A_0^{H(n-d-j)}$，其中 $0\le j\le n-d$，遂有 $(n-d+1)H$ 个连续初阶，得 (FG1)。这也证明了换到扩域后所需的下界。

对一列 $P=\prod A_i^{H e_i}$ 置 $\Omega=\prod A_i$。由逐项展开，
$$
    \Omega(T)^j [z^j]\frac{P(T+z)}{P(T)}
$$
是次数至多 $(s-1)j$ 的多项式。固定一组 $\lambda$，$P(t)$ 为 $A_0(t)^{nH}$ 乘只依赖于列与组的常数。按各点乘非零数 $\Omega(t)^j/A_0(t)^{nH}$ 后，第 $j$ 项 Taylor 系数在该组的秩至多 $1+(s-1)j$。所有有正亏损的阶一起索取，取 $n$ 足够大使 $nH+1$ 不小于所取各点的项数之和。整个 $k[T]_{\le nH}$ 在扩域上能独立给出所有指定值，因不同点的 $(T-t)^{m_t}$ 两两互素，其乘积的余式可由逐个 Bézout 恒等式作出。限制到 $V_n$ 后总秩至多各块秩之和，故 (FG1) 可一次支付全部亏损。左边用递减折线从 0 到无穷的积分。没有把一个共轭根计成多颗素数。

### 1.1 复数域的几何差别

若 $k=\mathbb C,\ |c_i|=1$，每组至多两个普通点。确实，同组 $t,u$ 必有某个 $b>0$ 使 $|t-\bar c_i|=b|u-\bar c_i|$。展开平方得到单位圆上的一次实仿射条件，一条直线至多截两个点，故必须 $t=b^2u,\ 1+|t|^2=b^2(1+|u|^2)$。若 $t\ne u$ 则 $t=1/\bar u$。因而含 0 的组仅有 0。这个结论不会随系数直接约化到模 $p$。

### 1.2 确实可造出等比数列

给定整数 $m\ge1,\ l=1+\lfloor\log_2m\rfloor$。令
$$
         n=2d+\lceil m/H\rceil,\qquad N=l\cdot n.
$$
存在非零 $G$ 使 $G,TG,\ldots,T^mG\in V_N$。对 $a=1,2,4,\ldots,2^{l-1}$，在次数 $\le nH-a$ 的空间上分别要求 $G_a,T^aG_a$ 属于 $V_n$，共至多 $2W$ 个条件，而 $nH-a+1>2W$。故可各取非零解，相乘即得，因 $V_iV_j\subset V_{i+j}$，用二进制展开选取各因子。若 0 所在的组有其它点，$G(0)$ 必为零，因为 $G,TG$ 的值除以 $A_0^{NH}$ 后在该组为常数。这最后一条很重要，维数保证的非零多项式不保证能在所需点求得非零。

## 2. 允许任意短轴函数（P-NTAIL-507 · PROVED）

现在 $s\ge2$，无 §1 的满秩假设。给定正整数 $f$，有限个非零普通点 $t\in\mathcal T$ 在同一 $\lambda$ 组且有同一 $t^f=\gamma$。考虑有限个有理函数的张成空间 $\mathcal V$，生成元为
$$
    v_e(T)R_b(T^f),\qquad v_e=\prod_{i=0}^{s-1} A_i^{H e_i},
          \qquad e_i\in\mathbb Z,\quad\sum e_i=0,                  \tag{FG3}
$$
其中 $R_b$ 在 $\gamma$ 正则。对任意非零 $G$ 若 $T^i G\in\mathcal V$ 对 $0\le i\le m$ 成立，则对任意 $J\ge0$，
$$
  \min\left(m+1,\ \sum_{t\in\mathcal T}(J+1-\operatorname{ord}_tG)_+\right)
                \le J+1+s\binom{J+1}2 .                          \tag{FG4}
$$
这里 $\operatorname{ord}_tG$ 指零的重数，非零值记 0。若 $m+1$ 大于右侧，则
$$
    \sum_t\operatorname{ord}_tG
          \ge (J+1)(|\mathcal T|-1)-sJ(J+1)/2 .
$$
例如 $J=\lfloor (|\mathcal T|-1)/s\rfloor$ 时下界至少 $(|\mathcal T|-1)^2/(2s)$。

**证明。** 对第 $j$ 项 Taylor 行乘以 $(t\Omega(t))^j$，在各列中展开
$$
    \Omega(t)^j v_e(t)
       [z^j] R_b\big(\gamma(1+z)^f\big)
            \prod_i(1-c_it z/A_i(t))^{H e_i}.                    \tag{FG5}
$$
$v_e(t)$ 只依赖于组和 $e$。每个 $z^a$ 项的分母在乘 $\Omega^j$ 后消去，所乘的 $t^a$ 使总次数至多 $sj$。故各阶秩相加至多 (FG4) 右侧。另一方面，$G$ 乘次数 $\le m$ 的全空间后，其 $0,\ldots,J$ 阶均为零的子空间恰由被 $\prod_t (T-t)^{(J+1-\operatorname{ord}_tG)_+}$ 整除的乘子给出。比较秩即得结论。

### 2.1 真实的参数

沿用 [ANCHOR_NORM §1](ANCHOR_NORM.md) 中 $t_p,a_p,b_p,\mu_f,S_p,u_p$ 的任意一次固定选择。用 $c_i=u_p^{j_i}$，对每个满足 $y c_i\in S_p$ 的 $y\in\mu_f$ 取 $t=a_py/t_p$。有 $t^f=(a_p/t_p)^f$，所有 $A_i(t)^H=(b_p/t_p)^H$。这些 $t$ 互异且非零，恰可用 $\lambda=[1:\ldots:1]$。这里用目标非零和固定的陪集，同一 $p$ 不准换目标。上述各项在缩小到实际的高位陪集后仍须用新的 $H,f$ 及实际点数。零目标保持整条线，不在这里付款。

## 3. 短轴增加再多列也有局部阻碍（P-NTAIL-508 · NEGATIVE STRUCTURAL）

仍取 (FG3)，$\lambda=[1:\ldots:1]$。$R_b$ 在 0 也正则，令
$$
       F(X,T)=\sum_{e,b} a_{e,b}(X)v_e(T) R_b(T^f),\qquad
            a_{e,b}\in k[X],\quad \deg a_{e,b}\le L .
$$
系数域特征为 0 或大于 $L$，不要求大于 $H$ 或 $\deg R_b$。设通分后的分子被 $(T-X)^m$ 整除，分母只依赖 $T$ 且在各 $t\in\mathcal T$ 为单位。写 $N=|\mathcal T|$。若
$$
 N>sJ,\qquad m>(s+1)J,\qquad
        (N-sJ)(m-(s+1)J)>(sJ+1)L,                                \tag{FG6}
$$
则对 $0\le j\le J$，
$$
   \sum_{e,b} a_{e,b}(X)
           [z^j]R_b(\gamma(1+z)^f)=0 \quad\text{于 } k[X].        \tag{FG7}
$$
若向量 $(R_b(0))_b$ 是这些 jet 行的线性组合，必 $F(X,0)=0$。在 $L=m$ 时以 $F=(T-X)^mG(T)$ 得到即使 $G,TG,\ldots,T^mG$ 已全部构造出也只能有 $G(0)=0$。这否定的是**要求原点单位的这类延拓**。

**证明。** 在 (FG5) 把 $v_e(t)$ 换成 1、$t$ 换成不定元 $T$，乘 $a_{e,b}(X)$ 后相加得 $B_j(X,T)$，次数分别至多 $L,sj$。对每个真实的 $t$，$B_j(X,t)$ 在 $X=t$ 的阶至少 $m-j$，由对角消失式在 $T=t$ 展开可知。若 $B_j\ne0$，至多 $sj$ 个 $t$ 使 $B_j(X,t)$ 恒为零，取一个非零的 $X$ 系数即可。取 $B_j$ 所有 $T$ 系数张成的 $X$ 多项式空间的基，维数 $h\le sj+1$。它们的 Wronskian 非零且次数至多 $hL$，因可先改基使次数不同，首项行列式为非零的次数差之积，特征范围允许。对每个余下点，另一组基可以 $B_j(X,t)$ 为第一列，因而原 Wronskian 在该点的阶至少 $m-j-h+1$，常数换基不影响阶。与 (FG6) 矛盾。故各 $B_j$ 恒零，在 $T=0$ 取值得 (FG7)。

例如 $R_b(U)=U^b$，指标可任意稀疏，只要共有至多 $J+1$ 个且 $fb$ 在域中两两不同即可。此时取前若干行，$\binom{fb}j\gamma^b$ 的行列式为 Vandermonde 乘列常数及非零的行常数，因为指标数不超过正特征。又如任意多个 $R_b$ 满足 $R_b'(\gamma)=R_b(0)$，$f\gamma\ne0$，则 $J\ge1$ 时用第一阶即可。反之，添加任意独立短轴列时，(FG7) 不自动推出在原点为零，不能越过行空间条件。

## 4. 重放与用途的界限

本目录 `python3 -I -B -S code/fibre_genus.py`。用 fibrekit 给出的惰性素数及真实阶。$5<p\le90,\ 3\le H\le22$，两套线性因子，先直接找 $1\le d\le5$ 满足满秩假设的算例。16 组，397 个 $\lambda$ 组，其中 59 个非单点，(FG2) 中间量总计 88。48 次同时检验 (FG1) 与插值下界，45 次实际求交，146 个 $G_1$ 强制根。另取 $5<p\le331$ 的两种轴次序，$c_i$ 取短群内最小的三个正代表元。219 次 (FG5) 行秩检验，33 组满足 (FG6) 时对 0、1 阶各自的 $B_j$ 全系数空间直接列线性约束，66 次满秩，并验稀疏的 $0,p+2$ 两指标。重放中不把小例观察的满秩外推。

(FG2) 每颗单用仍允许约 $\sqrt{H d}$ 大的组。若 $f$ 只是 $\ln H$ 的较大幂，则这个上界远大于所需。复域的二点上限与模素数组的差异只给出待利用的秩差，暂未把它变成算术上可和的总量。
