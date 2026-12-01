# Reduce even H91 two-square representations to an exact bounded determinant criterion

For every nonzero even Z, an integral determinant −11 reduction gives a necessary-and-sufficient square test J²=11D²−TD−1 with T/11<D≤floor(T/2), and exact Gaussian gcd recovery without factoring W. One real positive and one negative match five frozen congruence controls but are off orbit. No tenth frozen positive. Root replay passed; independent proof queued.

**冻结 H91 的两平方问题可精确化成一个有界的整数平方判据，并且行列式 \(-11\) 的两个整等价类中，有一个被冻结奇偶性全域排除。** 判据成立时，用高斯欧几里得算法即可恢复原整数坐标，无须分解 \(W\)。

九个受保护整数正项、全部 47 个负门及 \(e=73\) 原否决已重跑。下方正控确有整数坐标，并匹配五项冻结同余。它是辅助整数 \(Z\)，第十个冻结正项仍未知。

### 精确判据

对任意非零偶数 \(Z\)，令
\[
T=50Z^2+9,\qquad W=100Z^4+36Z^2+5.
\]
则 \(W\) 是两整数平方之和，当且仅当存在整数 \(D,J\) 满足
\[
\boxed{\quad \frac{T}{11}<D\le\left\lfloor\frac T2\right\rfloor,
\qquad J^2=11D^2-TD-1.\quad}
\]
还可以同时要求 \(D\equiv2,\ J\equiv0\bmod5\)。这个可选条件使构造的高斯坐标可以直接除以 \(5\)。一般的合格 \(D,J\) 也能构造坐标，可能需要改除 \(3+4i\) 或 \(3-4i\)。

### 为什么只剩一个整等价类

若 \(W=a^2+b^2\)，取 \(a\) 奇、\(b\) 偶。由 \(25W=T^2+44\)，矩阵
\[
M=\frac12\begin{pmatrix}T+5a&5b\\5b&T-5a\end{pmatrix}
\]
是迹 \(T\)、行列式 \(-11\) 的整数对称矩阵，且 \(M\equiv2I\bmod5\)。

任意行列式为 \(-11\) 的整数对称矩阵，在 \(\mathrm{SL}_2(\mathbf Z)\) 整合同下属于 \(\operatorname{diag}(1,-11)\) 或 \(\operatorname{diag}(-1,11)\)。可直接下降证明：取使二次型绝对值最小的本原向量，扩张为整基，并将非对角项 \(b_0\) 剪切到 \(|b_0|\le |a_0|/2\)。另一对角项为 \((b_0^2-11)/a_0\)。若 \(|a_0|\ge4\)，它绝对值更小。若 \(|a_0|=3\)，整除条件不成立。若 \(|a_0|=2\)，则 \(|b_0|=1\)，取 \((1,\pm1)\) 即得到绝对值一。最后再剪切一次即可对角化。两类不同，因为 \(x^2-11y^2=-1\) 模 \(11\) 无解。

写
\[
U=\begin{pmatrix}r&s\\u&v\end{pmatrix}\in\mathrm{SL}_2(\mathbf Z),
\quad R=r^2+s^2,\quad D=u^2+v^2,\quad J=ru+sv.
\]
本原行的范数模 \(8\) 只能是 \(1,2,5\)，其中偶数情形必为 \(2\)。由于 \(T\equiv1\bmod8\)，若 \(T=R-11D\)，恰有一行范数为偶数，右侧只能为 \(3\) 或 \(7\bmod8\)，矛盾。因此只有
\[
M=U^{\!T}\operatorname{diag}(-1,11)U,\qquad T=11D-R
\]
可能成立。再用 \(RD-J^2=1\)，即得平方判据的方程。

### 有界化与反向构造

令 \(v_\pm=(r\pm\sqrt{11}u,s\pm\sqrt{11}v)\)。它们的点积为 \(-T\)，面积的绝对值为 \(2\sqrt{11}\)，所以范数之积为 \(\sqrt{T^2+44}\)。左乘
\[
\begin{pmatrix}10&33\\3&10\end{pmatrix}^{k}
\]
保留 \(M\)，并按互逆比例缩放 \(v_\pm\)。选择整数 \(k\)，使两范数之比落在 \([\varepsilon^{-1},\varepsilon]\)，其中 \(\varepsilon=10+3\sqrt{11}\)。因 \(\varepsilon+\varepsilon^{-1}=20\)，得到
\[
D\le\frac{20\sqrt{T^2+44}+2T}{44}<\frac T2+\frac{10}{T}.
\]
\(T\) 为奇数且 \(T\ge209\)，故 \(D\le\lfloor T/2\rfloor\)。而 \(R\ge1\) 给出 \(D>T/11\)。若从原坐标构造 \(M\)，则 \(M\equiv2I\bmod5\) 等价于 \(UU^T\equiv\operatorname{diag}(3,2)\bmod5\)，恰给出上述可选的 \(D,J\) 同余。

反过来，给定合格 \(D,J\)，取 \(\delta=\gcd_{\mathbf Z[i]}(D,J-i)\)。映射 \(i\mapsto J\bmod D\) 的核为 \((D,J-i)\)，故 \(N(\delta)=D\)。令底行为 \(\overline\delta\) 的坐标，顶行为 \(\overline\delta(J-i)/D\) 的坐标。所得 \(U\) 的行列式为一。构造 \(M=U^T\operatorname{diag}(-1,11)U\)，则
\[
N\bigl((M_{11}-M_{22})+2iM_{12}\bigr)=T^2+44=25W.
\]
三个范数为 \(25\) 的候选 \(5,3+4i,3-4i\) 中必有一个整除这个高斯整数。整除后直接得到 \(W\) 的整数坐标。

### 原式控制与复验

两个辅助整数 \(1444608,325248\) 都匹配整条冻结轨道的 \(Z\bmod(128,3,5,11,53)\)，余数为 \((0,0,3,0,40)\)。

- **整数正控** \(Z=1444608\)，取 \(D=11450051110522,\ J=15728611349665\)，恢复坐标 \((19688492713153,6919190044510)\)。
- **整数负控** \(Z=325248\)，原 \(W\) 在 \(15139\equiv3\bmod4\) 的赋值恰为一。
- **除法反控** \(Z=4,\ D=89,\ J=123\) 满足主判据，却不满足可选模 \(5\) 条件。高斯重构需要除以 \(3-4i\)，得到 \((159,-30)\)。

将此前完整标准库复验保存为 `h91_crossphase.py`，下方保存为 `forms.py`，运行 `python3 forms.py h91_crossphase.py`。入口先重跑 9/47/e73，再检查原式、真实冻结余数及高斯逆构造。

Run `python3 -I -B determinant.py h91_crossphase.py`. The second file is the pinned protected replay.
