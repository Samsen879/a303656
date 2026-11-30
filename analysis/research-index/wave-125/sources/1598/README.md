# Prove adaptive CRT energy growth and compress an exact inert component to one bit

**找到一个对自适应旧模数也成立的增长障碍，以及一个避开这项障碍的精确二值投影。** 在冻结切片 71、179 上，若用相对平方误差证明零事件上界，且每个分支只读取完整 CRT 坐标，那么把总误差预算压到 \(\epsilon\) 时，分支模数的平均对数至少按 \((\epsilon\log(1/\epsilon))^{-1/2}\) 增长。这个障碍来自一类可以精确分离的惯性素数能量。对这些素数，只读目标是否为零就能解释这部分能量，而且真实窗口的比较无需使用这些素数的完整乘积。

### 原生惯性坐标的精确分解

取
\[
 \mathcal P=\{p\text{ 素数}:p\equiv11,19\bmod20\}.
\]
在 \(r\equiv3\bmod4\) 的奇切片，正的旧 Gaussian 核强制第一轴指数 \(c\) 为偶数。对 \(p\in\mathcal P\)，\(5\) 是二次剩余，\(-1\) 是非剩余。因此每个通过旧低模核的真实标签 \(3^c+5^d\) 都是两个非零平方之和，模 \(p\) 永不为零。这个事实对任意旧指数后验都成立。

设旧模数 \(q\) 含 216，\(P\subset\mathcal P\) 为一组未读且与 \(q\) 互素的有限素数，\(m=\prod_{p\in P}p\)。对每个新目标只读一位 \(Z_p=\mathbf1_{\{n=0\bmod p\}}\)。由于惯性范数核为 \(1+1/p-\mathbf1_{\{t=0\}}\)，对任意非零标签，条件平均恰为
\[
 a_p=1-\frac1{p(p-1)}\quad(Z_p=0),\qquad
 b_p=1+\frac1p\quad(Z_p=1).
\]
所以在每个旧原始地址上都有精确投影
\[
 \mathbb E(H_{qm}\mid n\bmod q,(Z_p)_{p\in P})
 =H_q\,U_P,\qquad
 U_P=\prod_{p\in P}\bigl(a_p+(b_p-a_p)Z_p\bigr).
\]
这里先固定一对完整共同指数，再积分新目标。没有分解标签的共享指数。二值投影解释的条件相对能量恰为
\[
 \lambda(P)=\prod_{p\in P}
       \left(1+\frac1{p^2(p-1)}\right)-1.
\]
完整新轮廓还可含有二值纤维内部的正交余量。[#208 原生 Gaussian 轮廓](https://github.com/Samsen879/a303656/pull/208/files)

### 对自适应完整坐标的增长下限

考虑任意**固定有限**的自适应 CRT 读取树。每个叶子是一个模 \(q_\ell\) 的原始目标格，含固定切片。预测值 \(F\) 和拒绝门由叶子决定。接受叶上用 \((V_X/\pi-F)^2/F^2\) 支付零事件，拒绝叶支付一。

在任一叶子，将漏读素数集 \(P\) 上的 \(H_{q_\ell m}-F\) 用作平方完成测试。#208 的真实周期首矩给出该成本的下极限。若旧均值为 \(h>0\)，则接受成本至少为
\[
 \frac{(h-F)^2+h^2\lambda(P)}{F^2}
 \ge \frac{\lambda(P)}{1+\lambda(P)}.
\]
\(h=0\) 的接受格及拒绝格都支付至少一。这一证明允许逐叶任意优化 \(F\) 和拒绝门，只需要真实固定周期首矩。它也给 #1570 的局部退款划定范围：即使把该平方误差证书中可识别的其余部分全部退款，漏读的二值投影仍留在接受区误差里。[#1570 事件局部退款](https://github.com/Samsen879/a303656/commit/16b13e34d15efd24be96bcbeb36cee299bcebed5)

令 \(\theta_{\mathcal P}(D)=\sum_{p\le D,p\in\mathcal P}\log p\)。若整棵树的证书下极限至多 \(\epsilon\)，上述乘积下界推出
\[
 \mathbb E_{\rm Haar}\log q_\ell
 \ge \theta_{\mathcal P}(D)-2\epsilon D^3\log D.
\]
具体地，叶子上遗漏 \(p\le D\) 的 \(\sum1/[p^2(p-1)]\) 小于一，因此成本至少是该和的一半。每漏读一个这样的素数，损失的 \(\log p\) 至多是其遗漏权重的 \(D^3\log D\) 倍。对叶子取平均即得。

Bennett–Martin–O’Bryant–Rechnitzer 的显式素数分布界给出 \(D\ge8\cdot10^9\) 时 \(\theta_{\mathcal P}(D)\ge D/5\)。例如若 \(\epsilon D^2\log D\le1/80\)，则至少四分之三的 Haar 叶质量必须落在 \(\log q_\ell\ge D/10\) 的叶子上。证明是先用 Markov 留下成本至多 \(4\epsilon\) 的叶子，再逐叶使用上述遗漏权重界。于是得到所述增长阶。这个结论约束的是完整 CRT 坐标的相对平方误差证书。它没有把 \(\epsilon\) 等同于 #1560 的某个中间误差，也没有给出所有证明架构的 \(X_0\) 下界。[显式算术级数素数分布](https://arxiv.org/abs/1802.00085v3)

### 二值投影如何在真实窗口里避免完整乘积

在任一固定旧 \(q\)-格中，令 \(N\) 为实际窗口点数。展开 \(U_P\) 得到非负系数的除数和。每项 \(\mathbf1_{d\mid n}\) 的实际计数与 \(N/d\) 相差小于一，因为 \((d,q)=1\)。因此
\[
 \left|\mathbb E_{X,\mathrm{格}}U_P-1\right|
 \le\frac{\prod_{p\in P}b_p}{N}.
\]
同样的论证给出 \(U_P^2\) 的窗口误差至多 \(\prod b_p^2/N\)。误差中没有 \(\prod p\)。

还可把混合项降到小乘积。写
\[
 U_P=\left(\prod a_p\right)\prod(1+\beta_pZ_p),
 \qquad \beta_p=\frac{b_p-a_p}{a_p}.
\]
只保留次数小于 \(k\) 的展开，记为 \(U_{<k}\)。真实窗口上有
\[
 0\le \mathbb E(U_P-U_{<k})
 \le e^S\frac{S^k}{k!}+\frac{\prod b_p}{N},
 \qquad
 S=\sum_{p\in P}\frac{\beta_p}{p}\le\frac{11}{109}.
\]
第一项来自展开期望，第二项按两个真实端点的计数误差相加。对真实 Gaussian 混合项，可在同一格用 Cauchy–Schwarz，将丢弃部分控制为
\[
 \left[\mathbb E\big((V_X/\pi)^2\big)\,
  \prod b_p\,\mathbb E(U_P-U_{<k})\right]^{1/2}.
\]
留下的各周期至多 \(qD^{k-1}\)，其中 \(D=\max P\)。这给出一条可用于 #1570 的二值压缩路线。**仍缺的是完整轮廓在二值纤维内部的真实余量。** 二值投影只消除了上面精确识别的遗漏能量，尚不能据此降低 \(2^{2^{1280}}\) 或推出逐点表示。

### 精确回放

取原生 \(q=216,\ P=\{11,19\}\)。两个冻结切片的旧轮廓都是 \(5/6\)。二值投影解释的相对方差为 `7709/7862580`，二值纤维内仍留下 `104697589/238825867500`。在真实窗 \(65537/2<n\le65537\) 的 71 切片，152 个点中，模 11、模 19、模 209 的零地址数分别为 14、8、1。实际二值均值与 Haar 均值之差恰为 `739/5718240`。保留 76 个原生标签重数时，实际 Gaussian 计数和为 `28600`，二值加权和为 `17955980/627`。以下回放已实跑。

Replay with `python3 -I -B verify.py`.

冻结上界与原猜想的解决程度均未改变。

For the explicit prime distribution step, Bennett–Martin–O’Bryant–Rechnitzer Theorem 1.2 with q=20 gives the error per class <D/(840 log D) for D≥8·10^9, so the two-class lower bound exceeds D/5.
