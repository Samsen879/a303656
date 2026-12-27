# 一处高精度即可认证大秩

[LOCAL_GRAPH](LOCAL_GRAPH.md) 的逐层下界看似需要同时保持每一颗素数处的全部 Vandermonde 格。这里放宽到允许各处有不同的低秩错误，且只在一个指定素数上验证大秩。其它素数可以只用普通函数值。下一节的 $N$ 是压缩后的阶上界，和 (N) 不同。

## 1. 极小的单轴选择（P-NTAIL-719 · PROVED）

令 $\mathcal P$ 是有限非空惰性素数集，$p>5$，
$$
 d_p=[\operatorname{ord}_p 9,\operatorname{ord}_p25]=3^{a_p}5^{b_p},
 \qquad D/2<d_p\le D,
 \qquad e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1),
 \qquad W=\sum_{p\in\mathcal P} e_p\ln p.
$$
$D\ge2$ 为整数。取正整数 $q$ 整除全部 $d_p$，令 $a=9^q,\ b=25^q,\ f_p=d_p/q,\ N=\lceil D/q\rceil$。有 $N/2\le f_p\le N$。给定整数 $L\ge4$，取一个 $p_0\in\mathcal P$ 满足 $p_0>2L$，置 $k=LN$。则有 $\lambda\in\{0,1,2,3,4\}$ 使
$$
 z=a b^\lambda,\quad
     \operatorname{ord}_{p_0}z=f_{p_0},\qquad
        v_{p_0}(z^{f_{p_0}}-1)=e_{p_0}.                          \tag{AS1}
$$
事实上 $a,b$ 在模 $p_0$ 生成的群阶为 $f=f_{p_0}$。写成对一个生成元的指数 $\alpha,\beta$，对每个 $\ell\mid f$，$\alpha+\lambda\beta\equiv0\bmod\ell$ 至多排除一个同余类，因为 $\gcd(\alpha,\beta,f)=1$。3 最多删两个选项，5 最多删一个。另有
$$
   \frac{z^f-1}{p_0^{e_{p_0}}}\equiv
   \frac{a^f-1}{p_0^{e_{p_0}}}+\lambda\frac{b^f-1}{p_0^{e_{p_0}}}\pmod{p_0},
$$
右侧系数并非全零，故至多再删一个选项。特别是即使 $f=1$ 也可取到。

令 $V=(z^{ij})_{0\le i,j<k}$。其 $p_0$ 进 Smith 赋值依次恰为
$$
        s_j=\lfloor j/f\rfloor e_{p_0}
                           +v_{p_0}(\lfloor j/f\rfloor !)
                 \le(2L-1)e_{p_0}.                              \tag{AS2}
$$
将列多项式中的 $T^j$ 换成 $\prod_{u<j}(T-z^u)$，为整幺三角变换。对 $i\ge j$，第 $i,j$ 项的赋值为 $i-j+1,\ldots,i$ 中每个 $f$ 的倍数 $vf$ 贡献 $e_{p_0}+v_{p_0}(v)$ 之和。这个赋值公式由 $p_0$ 为奇数、二项展开分别对素于 $p_0$ 的幂和 $p_0$ 次幂立即得到。各 $fp_0^a$ 的倍数个数都在 $i=j$ 同时最小，所以每列均可提出相应的对角元，所余下三角阵整且对角全为 1。$s_j$ 非降，且 $j/f<2L<p_0$，得上式。原始 $p$ 较小的补充试验也保留了阶乘项。

## 2. 只读到指定精度的秩（P-NTAIL-720 · PROVED）

对整 $p$ 进矩阵 $B$，记 $\rho_{p,u}(B)$ 是赋值严格小于 $u$ 的 Smith 因子数（零项赋值算无穷），$u$ 为正整数。它是所有在模 $p^u$ 等于 $B$ 的整 $p$ 进矩阵的最小有理 $p$ 进秩。上界按 Smith 形截断，下界由 [P708](DISPLACEMENT.md) §1 的主元论证。特别地它次可加，在左右乘整矩阵后不增。若相差一个模 $p^u$ 秩至多 $b'$ 的误差，两个读数各自至多相差 $b'$。

给一个 $k$ 阶整矩阵 $Q$，$\exp h=\max|Q_{ij}|$。取非负整数 $b_*\le k/8$。假设

* 在 $p_0$ 有 $\rho_{p_0,2Le_{p_0}}(Q-cV)\le b_*$，$v_{p_0}(c)=0$，其中 $\lambda$ 满足 (AS1)。
* 对每颗 $p\in\mathcal P$ 有正整数 $M_p$ 使
$$
                   \rho_{p,t e_p}(Q)\le b_*+t f_p
                              \quad(1\le t\le M_p).              \tag{AS3}
$$

则
$$
   \boxed{\quad \operatorname{rank}Q\ge k-b_*,
     \qquad
     \sum_p e_p\ln p\sum_{t=1}^{M_p}(k-2b_*-t f_p)_+
                      \le k(h+\tfrac12\ln k).\quad}               \tag{AS4}
$$
第一条假设已排除 $Q=0$。由 (AS2) 模所列精度秩为 $k$，先扣掉误差即给有理秩下界。任取一个非零的 $k-b_*$ 阶子式。其在 $p$ 处至少有 $(k-2b_*-t f_p)_+$ 个 Smith 因子的赋值不小于 $t e_p$，跨 $t$ 累加不重算，再用 Hadamard。第一条假设仅用于选出**同一个**非零子式。$p_0$ 处的 (AS3) 对 $M_{p_0}\le2L$ 由 (AS2) 自动满足。其余各处的 (AS3) 可以用完全不同的矩阵分解验证。

两个直接版本为
$$
 \begin{array}{ll}
   L=4,\ M_p=1:& W\le2(h+\tfrac12\ln k),\\[2mm]
   M_p=L:& W\le \dfrac{16}{3L}(h+\tfrac12\ln k).
 \end{array}                                                     \tag{AS5}
$$
第一行用 $k-2b_*-f_p\ge k/2$。第二行以 $3k/4$ 和 $N$ 代入，按梯形上和有
$\sum_{t=1}^L(3k/4-tN)_+\ge9kL/32-3k/8\ge3kL/16$。

## 3. 只要求一轨的八阶 Taylor 数据（P-NTAIL-721 · PROVED）

按第一版本，$k=4N$，$p_0>8$。设 $\theta_p$ 为模 $p$ 的 $(a,b)$ 到 $f_p$ 次单位根的提升，取成任意复共轭代表，在对应局部嵌入下 $\theta_p\equiv(a,b)\bmod p^{e_p}$。这可由两项的 $f_p$ 次幂均等于 1 模 $p^{e_p}$ 和导数为单位逐位提升得到。设 $F(X,Y)$ 为 $k$ 阶矩阵，元素为总次数 $\le T$、一范数 $\le\exp H$ 的整多项式。充分条件是

1. 在每个 $\theta_p$ 处，$F(\theta_p)$ 的特征零秩至多 $b_*+f_p$。
2. 只在 $\theta_{p_0}$ 处，
$$
   F(X,Y)-c\big((XY^\lambda)^{ij}\big)_{0\le i,j<k}-B(X,Y)C(X,Y)
                   \quad\text{各项重数}\ \ge 8,                   \tag{AS6}
$$
   其中 $B,C$ 是整数多项式矩阵，内维 $\le b_*$，$c$ 为不被 $p_0$ 整除的整数。重数指所有总次 $<8$ 的 Hasse 系数为零，不要求第八层非零。

则
$$
                   W\le 2(H+qT\ln25+\tfrac12\ln k).               \tag{AS7}
$$
确实 $Q=F(a,b)$。在每个 $p$ 处，$\theta_p$ 处的整局部矩阵已给模 $p^{e_p}$ 的一个秩上界，因为特征零秩的上界随嵌入保持。仅从子式模合数为零推秩可能出错，此处直接用整矩阵的提升。另在 $p_0$ 处 Taylor 余项在 $p_0^{8 e_{p_0}}$ 内，$B(a,b)C(a,b)$ 给出允许误差，故 (AS5) 可用。在第一条里 $p_0$ 处其实已由第二条保证。

若第二版本用 $M_p=L$，可在各 $\theta_p$ 要求 (AS6) 的 $L$ 重版本，在 $p_0$ 提至 $2L$ 重。其它各处 $\lambda$ 可另选，无须使单底数阶恰为 $f_p$。事实上在模 $p^{e_p}$ 每个底数幂的序列至多有 $f_p$ 个不同值，用每个中心的 $t$ 项二项展开即给 $t f_p$，按 (AS3) 计。两种版本均未解决小 $T,H$ 的同时实现。尤其把一个高次式在复数域逐项插值，不会自动产生整矩阵 $F$。

## 4. 核查

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/anchor_smith.py`。扫描 $11\le p<20000$、$p\equiv3\bmod4$、准确阶仅含 3、5 且 $d_p<1600$ 的每个 $q\mid d_p$，以 fibrekit 核两轴阶。共 87 个 $(p,q)$，其中 19 个取首个可用 $\lambda$ 为 1，其余为 0。1044 次 Teichmüller 提升处的 Taylor 检验。47 张几何幂表（含 16 张合成的高重数表）按模数逐次取最浅主元，94 次加入两种秩预算的误差，47 次删尾列令秩损恰取满，5 张表最深非零 Smith 层恰到 $(2L-1)e$。6200 组参数核第二个常数。

这些是准确阶乘积的充分条件，非 T 的充分条件。未改任何目标值、历史或纤维定义，P-z0、P-proj 保持。
