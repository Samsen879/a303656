**双中心化可以把所选素数对的交互项控制在实际整数切片上。** 在固定分隔模数和有界选择权重下，若两轴素数截点同为 \(Y=o(J^{1/3})\)，两轴下截点趋于无穷，则这些交互项之和的实际 \(L^2\) 范数趋于零。这里 \(J\) 是切片中的实际整数数目。界允许按实际目标选择相位，并保留同一个素数对内部的相位交叉项。

### 实际切片的双素数频率界

固定切片 \(\Omega=\{X<n\le2X:n\equiv r\bmod216\}\)，记 \(J=|\Omega|>0\)。用 \(\alpha\) 标记真实相位和共享指数状态。对每个 \(p>71\)，令 \(f_{p,\alpha}(a)\) 是模 \(p\) 目标上的零均值消息。取任意确定的素数对集 \(\mathcal E\)，每个无序对只出现一次，并以某个方向写成 \(p\le P,\ q\le Q\)。置
\[
T_\alpha(n)=
\sum_{(p,q)\in\mathcal E}
c_{pq,\alpha}\,f_{p,\alpha}(n\bmod p)f_{q,\alpha}(n\bmod q).
\]
系数 \(c_{pq,\alpha}\) 固定。实际目标权重 \(\lambda(n)\) 可以随 \(n\) 任意变化，只要有一个固定半正定矩阵 \(H\) 满足 \(\lambda(n)\lambda(n)^{\mathsf T}\preceq H\)。定义
\[
\Gamma_p(\alpha,\beta)=\frac1p\sum_{a\bmod p}
f_{p,\alpha}(a)f_{p,\beta}(a).
\]
则
\[
\boxed{\quad
\|\lambda(n)^{\mathsf T}T(n)\|_{2,\Omega}^2
\le
\left(7+\frac{(PQ)^2}{J}\right)
\sum_{(p,q)\in\mathcal E}\sum_{\alpha,\beta}
H_{\alpha\beta}c_{pq,\alpha}c_{pq,\beta}
\Gamma_p(\alpha,\beta)\Gamma_q(\alpha,\beta).
\quad}
\]

两条消息各自零均值，所以每个乘积的傅里叶频率只可能有既约分母 \(pq\)。不同素数对的频率相异，即使它们共用一个素数。写 \(n=r+216j\) 后，频率间距仍至少为 \((PQ)^{-2}\)。先用 \(|\lambda^{\mathsf T}T|^2\le T^{\mathsf T}HT\)，再对 \(H^{1/2}T\) 的坐标使用对偶大筛。单对的频率能量由 CRT 和 Parseval 给出，恰为上式的 \(\Gamma_p\Gamma_q\) 组合。常数 \(7\) 可由间隔为 \(\delta\) 的不交频率小区间得到。每个采样点的平方模用区间均值加总变差控制，Parseval 与 Cauchy–Schwarz 给出 \(\delta^{-1}+2\pi J\)，再取对偶。 [Montgomery–Vaughan 的经典大筛](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

固定混合权重可取 \(H=\lambda\lambda^{\mathsf T}\)，完整保留相位交叉项。若实际目标上的概率权重满足 \(\lambda_\alpha(n)\le C\nu_\alpha\)，其中 \(\nu\) 是固定概率律，则取 \(H=C\operatorname{diag}\nu\)。这里的权重须对整个素数对和式共用。若输入是未中心化的运输响应，应另行保留展开产生的常数项和单素数项。

### 原生阶数给出的显式尾界

取 \(f_{p,\alpha}=1/p-h_{p,\alpha}\)，其中 \(h_{p,\alpha}\) 是给定共享状态后，私有指数仍均匀时的命中率。若第一轴冻结模数为 \(G\)，记 \(a_p=\operatorname{ord}_p(3^{16})\)，则
\[
\frac1p\sum_a h_{p,\alpha}(a)=\frac1p,\qquad
h_{p,\alpha}(a)\le \frac G{a_p},\qquad
\Gamma_p(\alpha,\alpha)\le \frac G{p a_p}.
\]
中间一式来自给定第二轴后，第一轴的幂轨道至多有一个命中值。 [原生消息和归一化的项目基线](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/README.md)

令 \(A(U)=1+16\log3/\log U\)。整数 \(U\ge3\) 时，
\[
\sum_{U<p\le2U}\frac1{p a_p}\le \frac{A(U)}{\sqrt U}.
\]
精确阶 \(d\) 的素数乘积整除 \(3^{16d}-1\)。先对 \(d\le\sqrt U\) 用这个乘积界，再对 \(d>\sqrt U\) 用 \(1/d<1/\sqrt U\)，即可得到该式。

在 \(|c_{pq,\alpha}|\le1\)、\(\lambda_\alpha(n)\le C\nu_\alpha\) 下，将 \(Z<p\le P,\ W<q\le Q\) 划成二进矩形，对每个矩形使用频率界，再用 Minkowski 求和，得到
\[
\boxed{
\|\lambda^{\mathsf T}T\|_{2,\Omega}
\le G\sqrt{C A(Z)A(W)}
\left[
\frac{\sqrt7\,(ZW)^{-1/4}}{(1-2^{-1/4})^2}
+\frac{4(PQ)^{3/4}}{(1-2^{-3/4})^2\sqrt J}
\right].
}
\]
取 \(P=Q=Y\) 即得开头的范围。这一步无需完整 CRT 模数小于 \(X\)，也无需沿变化数域使用素数分布定理。

### 原生交叉检验

使用原切片 \(2^{15}<n\le2^{16}\)、\(n\equiv11\bmod216\) 的 152 个实际目标。比较核心相位 \((c_0,d_0)=(0,0),(0,5)\)，其低位残差 \((\bmod 8,\bmod27)\) 分别是 \((1,10),(5,18)\)。在两相位中使用同样两个共享状态 \((u,v)\equiv(0,0),(1,0)\bmod17\)，各占一半。

| 内积 | 完整 CRT 平均 | 152 个实际目标的平均 |
|---|---:|---:|
| 同一素数对 \((443,647)\)，跨两个相位 | \(3905133/4951842978634011772\) | \(263235679583/185911992789835337967968\) |
| \((443,647)\) 的第一相位与 \((443,1259)\) 的第二相位 | \(0\) | \(4965672529/9269651063858442704408\) |

第二行说明完整 CRT 的正交性不能直接代替实际切片的交叉项。脚本另按 \(n\bmod16\) 交替选择两个相位，并在实际目标上核对加权界。

### Replay

Run `python prime_pair_large_sieve.py`. The estimate is for fixed selected pair terms with a common state-selection law, not a bound on uncentered remainder or the complete profile.
