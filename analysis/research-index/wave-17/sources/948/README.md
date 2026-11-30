# Count both reciprocal roots at one lifted integer in a native high band

Depends on #945's smoothed determinant band and actual D window. The exact in-window root subbudget saves a power. The full neighboring band only has the stated absolute budget and requires the signed density estimate; no complete Type II cancellation is claimed.

**把近窗 CRT 根提升为同一个整数 \(D'\) 后，#945 的真实 \(D\) 窗内根可以全部支付，节省 \(X^{-.003}\)。** 整个近窗带的绝对预算也可降到 \(HJ^2(\log X)^{O(1)}\)，没有额外的 \(X^{.006}\) 损失。真正剩下的是距离约 \(pq/K\) 的根，在原权下的带符号密度。这里 \(K\asymp X^{.330}\) 是 #945 的平滑行列式带尺度。 [#945 的行列式带和原权](https://github.com/Samsen879/a303656/pull/945/files)

### 同一整数上的倒数根计数

固定低模类 \(D=\rho+Cz\)。将 \(p,q\) 分在 \(p\asymp P_1,\ q\asymp P_2\) 的小盒，写 \(M_0=P_1P_2\)、\(V=M_0/K\)、\(T\asymp H/c\)。在实际 \(z\) 窗附近把 CRT 根提升为整数 \(Z\)，并置 \(D'=\rho+CZ\)。此时两条逆元条件就是
\[
p\mid D'e_1+w,\qquad q\mid D'e_2+w.
\]
两侧使用同一个字面上的 \(w\)。在 \(D'\) 上保留原内窗选定的 \(e\) 和伴随素数表，记
\[
a_p(Z)=\sum_{e,r}
  \frac{B(e)\chi_4(p)}r\,\mathbf1_{p\mid D'e+w}.
\]
真实 \(D\) 的硬端点和 \((D,w)=1\) 约束仍在外层 \(z\) 和中。\(D'\) 是频谱中恢复的根地址，可能在目标窗外。

对固定 \(Z,e\)，只要 \(D'e+w\ne0\)，它就只有 \(O(1)\) 枚原尺度读素数，因为近窗延拓中 \(|D'e+w|\le X^{O(1)}\)。每类只有 \(O(J)\) 个实际 \(e\)。故
\[
\sum_p|a_p(Z)|\ll J(\log X)^C.
\]
零值 \(D'e+w=0\) 单独处理：\(e\mid w\) 给至多 \(\tau(|w|)\) 个地址，每个地址只有一个这样的 \(e\)。即使让这个 \(e\) 读进所有素数，计入窗核的相对代价也至多
\[
X^{o(1)}\frac{P^2+J^2}{VJ^2}\ll X^{-.20},
\qquad P=\max(P_1,P_2),
\]
在 #945 的指数盒成立。

对其余地址，#945 的卷积核在根距离 \(s=|Z-z|\) 上有界于
\[
\frac{K}{M_0}(1+s/V)^{-64}.
\]
固定真实 \(z\)，直接对整数 \(Z\) 求和就得到 \(O(J^2(\log X)^C)\)。这证明整个近窗带的绝对预算为 \(O(HJ^2(\log X)^C)\)。如果只保留**落在真实 \(z\) 窗内的根**，同一估计多出 \(T/V\) 因子。在 #945 的指数盒，\(T/V\ll X^{-.0034}\)，吸收对数即得 \(O(HJ^2X^{-.003})\)。这部分包括真实双命中，节省来自同一整数上的倍数计数与窗宽比例。

### 剩余的可检验条件

一个足够的算术输入是，对每个实际低模类、每对读素数盒的任意前缀 \(P',Q'\)，以及近窗范围内任意长度至多 \(V\) 的整数区间 \(L\)，证明
\[
\left|
\sum_{Z\in L}
\sum_{\substack{p\le P',\,q\le Q'\\p\ne q}}
a_p(Z)a_q(Z)
\right|
\ll_A VJ^2(\log X)^{-A}.
\tag{*}
\]
真实伴随素数的联合门可留在内层两侧乘积中。这里的 \(a_p\) 含原 \(\chi_4(p)\) 和 Vaughan 权，故 \((*)\) 是实际带符号密度条件。

这个条件支付剩余平滑带时无需再损失模数分箱的正幂。把 \(pq\) 保留在卷积核里，对 \(Z,p,q\) 作三重分部求和即可。核对这三个变量的混合一阶导数，分别用 \(V,P_1,P_2\) 归一化后，仍以 \(O((K/M_0)(1+s/V)^{-60})\) 为界。这可直接从 #945 的 64 次整数盒几何和公式微分得到。把 \(Z\) 轴切成长度 \(V\) 的段，衰减权可求和。最后对真实 \(z\) 求和，得到 \(O_A(HJ^2(\log X)^{-A})\)。**尚未证明 \((*)\)**。当前的剩余尺度是 \(VJ^2\) 上的对数节省，且只针对 #945 的平滑带。

### 原生复验

第一行是实际窗内双命中。第二行保留同一对 \(e\) 和原生 \(w\)，更换为两枚真正合格的读、伴随素数，得到 \(Z=17811611\)。它在有限测试尺度 \(pq/128\) 的肩部，远离三个实际 \(D\) 地址，却精确满足同一个 \(D'\) 上的两条倍数条件。

