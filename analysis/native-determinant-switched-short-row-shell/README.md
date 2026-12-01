# The determinant-24 switched short-row shell count

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `node replay.cjs` for the root's exact independent integer enumeration from opposite row directions. The proof separately certifies a smooth band's turning region, not its whole bulk or the entire Boolean theorem.

**短底行壳计数和临界区的平滑频带界均通过复验。** 在原 $X/32<q\le X/16$ 内，取临界区 $0<Z+H-M(g,q)\le X^{37/50}$，其中 $M(g,q)$ 是该原行的转折高度。对固定的光滑偶乘子 $\chi(\xi/K)$，其中 $\chi$ 紧支撑于远离零的频带，$K=X^{7/50}$、$v=X^{1/2000}$，两原相位各自的临界区贡献逐起点为
$
O_\epsilon(X^{33/50+\epsilon})=O(HX^{-1/200})
\qquad(0<\epsilon<1/600).
$
短底行计数本身成立，但把这笔支付推广到整个 $q$ 带的同一平滑乘子还缺少远离转折点的抵消估计。复验全程只读。 [#2409 原余项](https://github.com/Samsen879/a303656/pull/2409) · [#2415 原完成公式](https://github.com/Samsen879/a303656/pull/2415)

### 换行后的壳计数

把原两行 $(T,V)$ 换成 $(V,-T)$，行列式仍为 $24$，原高度仍由 $\|T\|^2+\|V\|^2=4m+48$ 给出。固定短行 $V$ 后，宽 $W$ 的**总平方范数壳**在长行上平移 $-\|V\|^2$，宽度仍是 $W$。原相位和原 $q$ 都可从逆换行后的矩阵读取。只在为正计数取上界时才放宽这些门槛，并保留长行长度 $\asymp\sqrt X$。

写短行 $V=r(a,b)$，旋转到 $a>0,\ |b|<a$，令 $n=24/r$。换行后的长行首坐标满足 $c\equiv-n\bar b\bmod a$。在短行长度 $\asymp B$ 的壳上，两个长行端点的归一化位置及其对 $b/a$ 的导数均为 $O(\sqrt X/a)$。Vaaler 截断到 $J$ 后，第 $h$ 个端点权的 Fourier $\ell^1$ 代价为 $O((1+h\sqrt X/a)^{1/2})$。用原逆元参数 $hn$ 完成，并保留正的 Vaaler 误差项来覆盖端点等号，得到
$
N_\nu(B,W)\ll_\epsilon X^\epsilon
\left(\frac{WB}{\sqrt X}+\frac{B^2}{J}+B^{3/2}+BX^{1/4}\sqrt J\right).
$
当 $B\ge X^{1/4}$，取 $J\asymp(B/X^{1/4})^{2/3}$。更短时，逐短行数长行等差级数，误差 $O(B^2)$ 已足够。对短行壳求和即得候选的
$
N_\nu(B,W)\ll_\epsilon X^\epsilon
\left(\frac{WB}{\sqrt X}+X^{1/6}B^{4/3}\right).
$
[Vaaler](https://doi.org/10.1090/S0273-0979-1985-15349-2) · [Estermann](https://www.cambridge.org/core/journals/mathematika/article/abs/on-kloostermans-sum/DED1120FD0994F590EA6E980D07D0F43)

### 原 Brun 重合成与两个端点

在**原上行**参数中，取 $x=(ac+be)/(2q)$、$n_0=24/g$。则
$
m=M+qx^2,\qquad \|V\|^2=4qx^2+n_0^2/q,\qquad
F_Y=\sqrt{(Y-M)_+/q}.
$
原谐波的频率是 $\xi=h/(108d)$。对每个 $d$ 使用同一个物理乘子 $\chi(h/(108dK))$ 后，Poisson 重合成的核不依赖 $d$。令 $P(t)=\int_{-\infty}^t\check\chi(s)\,ds$。由于 $\chi(0)=0$，$P$ 是 Schwartz 函数。高度 $Y$ 的精确核为
$
P(K(x+F_Y))-P(K(x-F_Y)).
$
在 $Y\le M$ 时这项恒为零。原窗口取上、下高度核之差。紧支撑在频率侧，物理侧保留带符号的衰减尾部。先逐点合并全部原 $d$，权恰是原来的 $\sum_{d\mid m(m+24)}\rho(d)y_0(d)$，再取绝对值可用 $O_\epsilon(X^\epsilon)$ 的除数界。这个顺序没有 $D=v^{29}$ 的计数损失。且支撑内 $c_\tau(h)\gg X/(DK)\gg H$，所以重合成覆盖的确是原双高频率。原半开计数的端点原子仍单列。 [原频率、导子和端点](https://github.com/Samsen879/a303656/pull/2409) · [原 Brun 权](https://github.com/Samsen879/a303656/pull/2276)

两个有效端点各自都满足同一个衰减估计。令 $\delta=||x|-F_Y|$，则
$
|m-Y|=q\delta(|x|+F_Y)\le q\delta(2F_Y+\delta).
$
因此在 $K\delta\le U$ 上，平方范数壳宽可取 $W_U\ll X(F_YU/K+U^2/K^2)$，短底行上界可取 $B_U\ll\sqrt X(F_Y+U/K)+X^{-1/2}$。二次项在 $F_Y=0$ 附近不可省。临界区的两个有效半径均为 $O(X^{-13/100})$，于是 $W_1\ll X^{73/100}$、$B_1\ll X^{37/100}$。计数的两项分别为 $X^{3/5}$ 和 $X^{33/50}$。按 $U$ 二进分层，Schwartz 衰减吸收壳计数的多项式增长；远尾可直接按原行等差级数计数。这留下 $1/600$ 的指数余量。远离转折点时，即使用双端点之差的振幅 $O(HK/X)$，在 $F_Y\asymp1$ 的壳上，计数主项乘该振幅仍是 $O(H)$。

### 有限对照

取 $X=46656,\ H=1296,\ \|V\|\le54$。我从原上行和换行后的短行分别用整数算术枚举，逐矩阵得到同一集合。

| 原窗口 | 相位 73 | 相位 181 |
|---|---:|---:|
| $(21025,22321]$ | 16 | 8 |
| $(22190,23486]$ | 16 | 8 |
| $(22321,23617]$ | 0 | 0 |

中间窗口若误用原长行的单行壳，两相位都变成零。可直接复算的两例是 $(T;V)=(294,-48;-24,4)$ 和 $(282,-96;12,-4)$。它们都有 $q=2465$、$\|T\|^2=88740$，加上短行的平方范数 $592$ 和 $160$ 后，分别得到 $m=22321,22213$。这也检验了 $22321$ 在上端计入、移到下端时排除。

另用支撑在 $1<|\xi|/K<2$ 的光滑偶乘子，对这两行分别比较了原谐波和物理核求和。四个 $d=1,5$ 对照的差均小于 $8\times10^{-15}$。在这个小 $X$ 上，真实 Brun 截止只有 $d=1$，$d=5$ 是单独的余类与重合成检查。结论覆盖指定平滑频带的临界区，整带的远转折部分及完整 Boolean 下界仍未解决。
