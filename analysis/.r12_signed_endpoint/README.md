# Exact fixed-window signed endpoint remainder

在 $X=2^{22}=4\,194\,304$ 的真实整数窗口中，3/5 标签的**归一化有符号端点总余项** $\mathcal R_X$ 满足
$
\boxed{\frac{501068643094}{10^{15}}\le \mathcal R_X\le
\frac{501068643095}{10^{15}}.}
$
计算保留了全部 150 个指数标签、149 个不同移位值，以及高斯表示的符号和次序重数。除数和与平方坐标枚举对全部 $0\le m\le 2X$ 逐项一致。把每对移位的实际长度误换成 $X$，会使这个窗口的总余项从正变负。

### 精确恒等式

设 $\lambda_s=\#\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d=s\}$，只取 $s\le2X$。令 $r(m)$ 为有符号、有序的两平方表示数，$r(0)=1$，负数处为零。写
$
G_X(n)=\sum_s\lambda_s r(n-s),\qquad
M=\frac{(\log X)^2}{\log3\log5},\qquad V_X=G_X/M .
$
对 $s<t$，记 $h=t-s,\ Y_1=\max(X-t,0),\ Y_2=2X-t$。令 $S_+(Y,h)=\sum_{j=1}^Y r(j)r(j+h)$。换元 $j=n-t$ 给出
$
\sum_{X<n\le2X}r(n-s)r(n-t)
=S_+(Y_2,h)-S_+(Y_1,h)+\mathbf1_{X<t}r(h).
$
因此 $t=2X$ 时保留零点项，$t=X$ 时排除它。

所有 $h$ 都是正偶数。Chamizo 的主项系数在这里为
$
c(h)=4\sum_{\substack{d\mid h\\d\text{ 奇}}}\frac1d+
24\sum_{\substack{d\mid h\\4\mid d}}\frac1d.
$
复验同时用其等价式 $8(2^{a+1}-3)\sigma(u)/h$，其中 $h=2^au$、$u$ 为奇数。有限证书只用到系数，无须调用移位相关误差估计。[Chamizo，式 (1.2)](https://link.springer.com/article/10.1007/s00009-021-01959-3) · [#197 固定版本](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md)

令 $D=\sum_s\lambda_s^2\sum_{X<n\le2X}r(n-s)^2$，令 $O$ 和 $B$ 分别为零点项与 $c(h)(Y_2-Y_1)$ 在 $s<t$ 上按 $2\lambda_s\lambda_t$ 加权的总和。展开平方即得
$
XM^2\mathcal R_X=\sum_{X<n\le2X}G_X(n)^2-D-O-B.
$
这里的 $\lambda_s^2$ 保留了数值相同的不同指数标签之间的交叉项。主窗口中，原始平方和为 $1\,026\,104\,306\,002$，$D=46\,538\,499\,562$，$O=10\,216$。未归一化余项约为 $+36\,350\,663.084325$。只把 $B$ 的各对长度换成 $X$，余项就变成约 $-26\,735\,539\,935.399169$。

算法用滑动切片形成整个 $G_X$，把逐对扫描窗口的 $O(XJ^2)$ 工作降为 $O(XJ)$，其中 $J$ 是不同移位数。独立复验按目标分块，用平方坐标表重建每一个 $G_X(n)$ 及整个 $D$。主项按位移差归组后用有理数计算，归一化用对数的有理上下界。这给出一个可复验的固定 $X$ 输入。沿增长的 $X$ 控制余项以及 #380 所需的其他误差仍是独立问题，本证书没有给出统一衰减率、有限例外比例或数值 $X_0$。[#208 固定版本](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) · [#380 立方根转移固定提交](https://github.com/Samsen879/a303656/commit/f8485e63239610e94efaef24d263f73537dad0f9)


Run `python3 -B endpoint.py` with NumPy. This is a fixed-window certificate, not a uniform shifted-correlation estimate.
