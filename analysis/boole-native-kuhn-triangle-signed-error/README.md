# Exact triangular marked-corner budgets and a real absolute-error limitation

**保持 #1432 的 `.065` 剩余扣除门槛，可以把已控制角区从 \(\ell_1\ell_2\le X^{.430}\) 扩至 \(\ell_1\ell_2\le X^{.444}\)。** 若扩至 \(X^{.450}\)，剩余门槛须收紧至 `.056`。我复算了基线积分，逐小区间取两个端点中的较大核值。补因子换元也给出一个严格障碍：在一块真正的宏观带上，逐地址绝对余项至少等于该带的全部素数进程参考量。尚无保留符号的估计能支付这块，也没有新的 \(P_2\) 结论。 [#1432 原扣除](https://github.com/Samsen879/a303656/pull/1432/files) · [#1422 原余项](https://github.com/Samsen879/a303656/pull/1422/files)

### 三角区的精确预算

保留原窗、移动 \(R=Sr_1\)、真 \(r_2\) 素性，以及 #1432 的 \(z=X^{.120},y=X^{.291},D=X^{.480}\) 和 Kuhn 权。所有系数以 \(2e^\gamma\mathfrak M_X\) 为单位。基线的标记积分核在 `.240` 左侧递减、右侧递增。取每格较大端点，得到净下筛主系数
\[
\frac{\log3}{4}-\frac12
\int_{.120}^{.291}\frac{dv}{v\min(3,(.480-v)/.120)}
>.083359671014.
\tag{1}
\]

对任意固定 \(.411<\sigma<.480\)，角区 \(e=\ell_1\ell_2\le X^\sigma\) 内 \(W=1/2\)，因为 \(\sigma<2(.291)\)。保留真 \(r_2\)，对 \(p/e\) 上筛到 \((D/e)^{1/3}\)。该界严格低于 \(\ell_3\)，所有筛余项的额外除数为 \(ed\le D\)。有序 \(e\) 只读一次。于是角区扣除系数至多为 \(K(\sigma)+o(1)\)，其中
\[
K(\sigma)=\frac{.120}{2}
\int_{\substack{u\ge.120,\ v\ge.291\\u+v\le\sigma}}
\frac{du\,dv}{uv(.480-u-v)}.
\tag{2}
\]
这里用原作用于 \(r_2\) 进程的标记密度上界 \(1/((\ell_1-1)(\ell_2-1))\)，以及筛到 \((D/e)^{1/3}\) 的线性上筛系数。因 \(\sigma\) 固定，最短筛深仍有正幂裕量。这让素数倒数和可在三角形上直接取极限。

| 已控制角区指数 \(\sigma\) | \(K(\sigma)\) 的有理上界 | 足够的剩余扣除上界 |
|---:|---:|---:|
| .430 | .005157735289 | .078 |
| .444 | .018025414901 | **.065** |
| .450 | .027349828058 | .056 |
| .460 | .051821243813 | .0315 |
| .465 | .071383517435 | .0119 |

最后一列是对真有序三因子余量的 **limsup 条件**，仍含原权 \(2\log q/L\) 和 \(W(p)\)。例如 `.444` 行要求证明
\[
\limsup_X\frac{\mathcal T_{\,\ell_1\ell_2>X^{.444}}(X)}
                   {2e^\gamma\mathfrak M_X}\le .065 .
\]
(1)–(2) 为此留下超过 `.000334` 的严格裕量。

### 补因子方向的可证限制

固定 \(e=\ell_1\ell_2\) 后打开补因子 \(c=p/e\)。保留原窗和 \(r_2\) 素性时，双向读法都是同一个整数方程
\[
Rr_2-Cec=h,\qquad
\frac{X-t}{9R}<r_2\le\frac{2X-t}{9R},\qquad
\frac{X-s}{9Ce}<c\le\frac{2X-s}{9Ce}.
\]
例如取 \(u\in[.160,.161]\)、\(v\in[.331,.332]\)，删除整除 \(168CRh\) 的标记。此带的排序和 \(W=1/2\) 都有固定裕量。正向读 \(r_2\) 的约化模为 \(168Ce\gg X^{.502}\)，而窗内 \(r_2\ll X^{.495}\)。令 \(\mu_{\mathfrak f,e}\) 为这个**真实窗**上通常的素数进程参考量，则一致有 \(0<\mu_{\mathfrak f,e}<1/2\)。真素数命中数 \(N_{\mathfrak f,e}\) 是非负整数，因此
\[
|N_{\mathfrak f,e}-\mu_{\mathfrak f,e}|
 \ge \mu_{\mathfrak f,e}.
\]
乘任何非负权并求和仍成立。该带的标记倒数质量有正极限，所以这个障碍覆盖正比例的**进程参考量**。增加同纤维的平均或再计算绝对余项，不能给这套背景获得相对 \(o(1)\) 节省；联合有符号求和仍有可能。

反向读 \(c\) 的单纤维模是 \(168R\)，在选定带上同样超过实际 \(c\) 窗长。A signed multi-fiber estimate is still required; no reported dispersion theorem has been used to assert it.

### 整数与有理复验

积分网格沿三角边界使用半格。分母分别用格内的 \(u,v\) 下端点及 \(u+v\) 上端点，逐格向上舍入。最后一段是在同一原生窗、同一 \(e\) 上改变 \(R\) 的一命中、零命中对照。


`verify.py` replays the rational triangular bounds and an actual hit/no-hit pair at fixed e. No P2 lower bound is established.
