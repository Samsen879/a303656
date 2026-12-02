**原 Ramanujan 分支复核通过，并可扩大到角频率只含部分素数幂的内区。** 令 \(a_o\) 为 \(a\) 中与 \(L=864d\) 互素的完整部分，记 \(G=(a_o,\ell)\)。在原 \(g=6\) 光滑宽层，所有满足 \(G\ge X^{3/50}\) 的驻相内区模式，合计为
\[
O_\epsilon(HX^{-23/4000+\epsilon}).
\]
这对每个实起点、每个硬 \(q\) 上截断、两相位分别成立，保留原 \(v=X^{1/2000}\)、\(K=X^{1/5}\)、完整 Brun 权和两个字面端点。新的部分幂情形允许 \(p^j\Vert a_o\)、\(0<v_p(\ell)<j\)。证明只使用原单行完成。

## 可移植证明

令 \(R=X^{-1/40}\)、\(A_w=H/(XR)\)、\(D=v^{29}\)。使用原 \(X/32<q\le X/16\) 和正角向活动层。对 \(Y\in[Z,Z+H]\)，令 \(U_Y=2\sqrt{(Y-M(q))/q}\)，其中 \(M(q)=9q-12+4/q\)。两端点差按原高度积分表示，原纵频 \(h'\) 满足 \(4\mid h'\)、\(|h'|\asymp dK\)，未平均的全模完成前因子为 \(1/L\)。

固定原行截取下，两个端点的活动深度界保持到中间高度，且 \(|U_{Y,ss}|\asymp R^{-3}\)，其中 \(s=b/a\)。故角相位的二阶差分尺度为 \(\lambda\asymp K/(a^2R^3)\)。在角向支撑上，相邻相位差单调，总扫幅 \(O(K/(aR))=o(1)\)。距整数不超过 \(\sqrt\lambda\) 的格点有 \(O(\lambda^{-1/2})\) 个，其余区间由一阶差分给出同一预算。硬 \(q\) 边只截短区间。乘高度积分振幅并按 \(aL\) 归一化，得到
\[
|\widehat{\mathcal W}(\ell)|\ll A_w\frac{R^{3/2}}{L\sqrt K},
\qquad
0<|\ell|\ll LK/R\quad\text{在驻相内区}.
\]
上端 \(+\tfrac12\)、下端 \(-\tfrac12\) 的字面原子仍单列。 [原双端点核](https://github.com/Samsen879/a303656/pull/2426) · [宽层角向尺度](https://github.com/Samsen879/a303656/pull/2434) · [端点归属](https://github.com/Samsen879/a303656/pull/2431)

### 原 Ramanujan 划分与部分幂

原分支可按**最小合格 \(r\)** 划分。当 \(r\mid a\)、\((r,a/r)=(r,L)=1\)、\(r\mid\ell\) 时，\(r\) 是完整 CRT 因子。对给定 \(a,d\)，至多有 \(\tau(a)=X^{o(1)}\) 个候选。只在估计时对这些块求绝对值，原和中的每个频率只归属一次。在 \(r\) 上，单位 \(b\) 及 \(bc\equiv-4\bmod r\) 给出精确局部因子 \(c_r(h')\)。

为纳入部分幂，改按唯一的 \(G=(a_o,\ell)\) 划分。写 \(G=rU\)，其中 \(r\) 收集全部满足 \(v_p(\ell)\ge j\) 的完整 \(p^j\Vert a_o\)，\(U\) 收集 \(0<k=v_p(\ell)<j\) 的 \(p^k\)。仍只有至多 \(\tau(a)\) 个块。各类局部计算如下。

- **完整幂。** 线性角频率在该因子上为零，局部恰为 Ramanujan 和。CRT 乘入的单位及 \(-4\) 不改变它。
- **部分幂。** 若 \(p^k\nmid h'\)，先提出两个系数的公共幂，剩余模数至少为 \(p^2\)。其线性系数模 \(p\) 为零，逆元系数是单位。在最高位平移 \(b\mapsto b+p^{j'-1}t\) 的每个轨道上，字符和精确为零。若 \(p^k\mid h'\)，原和等于 \(p^k\) 乘模 \(p^{j-k}\) 的 Kloosterman 和。降阶后的线性系数为单位，故局部界为 \(O_\epsilon(X^\epsilon p^{(j+k)/2})\)。
- **共享幂。** \(p^j\Vert a,\ p\mid d\) 完整保留 \(p^{j+1}\)。对每个单位 \(b\)，合法 \(e\bmod p\) 至多四个，每个唯一确定 \(c\bmod p^{j+1}\)。\(2,3\) 处保留 \(2^{j+5},3^{j+3}\)。这些因子都在 \(a_o\) 之外。对 \(p\mid d,\ p\nmid a\)，原 split 门槛化成四个有理分支，去极点并扣重后用 Weil 界，得到 \(O(\sqrt p\sqrt{(p,h')})\)。 [原共享模数与 split 分支](https://github.com/Samsen879/a303656/pull/2430) · [Estermann 原文](https://doi.org/10.1112/S0025579300002187)

令 \(a_s=a/a_o\)、\(d_0=d/(d,a)\)。因此固定 \(G\) 后，全模和的界为
\[
X^\epsilon\sqrt{ad}\sqrt{a_s(a_s,d)}
\frac{|c_r(h')|}{\sqrt r}\sqrt U\,\mathbf1_{U\mid h'}
\sqrt{(d_0,h')}.
\]
这里 \(r,U,d_0\) 两两互素。用 \(|c_r(h')|\le\sum_{j\mid(r,h')}j\)，在原非零纵频上数 \(Ujt\) 的倍数，得到
\[
\sum_{0<|h'|\ll dK}
\mathbf1_{U\mid h'}|c_r(h')|\sqrt{(d_0,h')}
\ll_\epsilon \frac{dK}{U}X^\epsilon.
\]
纵频预算因此省 \(G^{1/2}\)。角频率又有 \(G\mid\ell\)，在内区至多 \(O(LK/(GR))\) 项。这里 \(G\le|\ell|\ll LK/R\)，所以无额外的短区间 \(+1\) 损失。乘 Fourier 上界，角向花费 \(O(A_w\sqrt{KR}/G)\)。

最后在 \(a\) 上求和，共享损失由
\[
\sum_{p\mid f\,\Rightarrow\,p\mid L}\sqrt{(f,d)/f}
\ll_\epsilon X^\epsilon
\]
吸收。除以 \(L\)，汇总原 \(|\rho(d)y_0(d)|\sqrt d\) 至多为 \(D^{3/2}\)。于是 \(G\ge X^\beta\) 的预算相对 \(H\) 为
\[
-\frac{13}{4000}+\frac7{80}-\frac32\beta
=\frac{337}{4000}-\frac32\beta.
\]
故幂次节省的阈值是 **\(\beta>337/6000\)**，取 \(\beta=3/50\) 得 \(-23/4000\)。没有达到这个 gcd 尺度的其余驻相内区，仍需别的带符号估计。

