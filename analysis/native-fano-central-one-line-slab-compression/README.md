**#1549 的 89 个代表都在 \(D\approx2U/3\) 和 \(D\approx4U/3\) 处有六行共用的完整空窗。** 每个空窗含约 \(U^{1/3}\) 个整数。更一般地，任意指定的同尺度中央区间，都可压缩为至多一条整数直线，再精确判定它与六个圆的交点。这个方法也给出全域上界：每个代表最多只有 \(72U^{2/3}+96\) 个整数 \(D\) 可能通过至少一条早标签的平方门。

### 六行共用一条候选直线

记 \(A_j=3^{c_j}\)、\(R_j=U^2-A_j\)。令 \(Q=\lfloor U^{1/3}\rfloor\)、\(V=\lfloor Q/2\rfloor\)。给定 \(0\le x_0\le3U/4\)，考虑 \(|x-x_0|\le V\) 内的非负整数点
\[
x^2+y^2=R_j.
\]

在大圆 \(y_0(x)=\sqrt{U^2-x^2}\) 上，取切线斜率 \(s=y_0'(x_0)\)。用连分数选 \(1\le q\le Q\) 及整数 \(p\)，使 \(|qs-p|\le5/(4Q)\)。这一选择可纯整数完成。先将 \(|s|\) 向下舍入到分母 \(4Q^2\)，再取分母不超过 \(Q\) 的最后一个收敛分数。

令 \(C=qy_0(x_0)-px_0\)。在原生参数下，\(x_0+V\le4U/5\)，故 \(|y_0''|<5/U\)。每条小圆与大圆的纵向距离至多 \(A_j/U\)。因此
\[
|qy-px-C|
\le \frac{5V}{4Q}+\frac{5qV^2}{2U}+\frac{q A_j}{U}
\le \frac58+\frac58+\frac15<\frac32 .
\]
原六行有 \(R_j\equiv8\bmod16\)，所以 \(x,y\equiv2\bmod4\)，进而 \(qy-px\equiv2(q-p)\bmod4\)。长度为 \(3\) 的投影区间至多含一个满足此同余的整数 \(\ell\)。**所有六行共用这一个候选。**

若有候选直线 \(qy-px=\ell\)，只需对每行检查一个整数
\[
B_j=(p^2+q^2)R_j-\ell^2.
\]
它只有在为非负平方时才能产生交点，此时
\[
x=\frac{-p\ell\pm q\sqrt{B_j}}{p^2+q^2},
\qquad y=\frac{px+\ell}{q}.
\]
取整性和区间归属均可直接验证。

对 \(x_0=\lfloor U/3\rfloor\) 的 89 个原生区间，**24 个连候选直线都没有**。余下 65 个区间共给出 390 个判别量，其中 192 个为负，198 个为正非平方。由 \(x=|U-D|\)，这正好排除了每个代表上以 \(U\pm\lfloor U/3\rfloor\) 为中心、半宽 \(V\) 的两个完整区间。

全域上界来自坐标交换。任一平方门幸存点的较小坐标不超过 \(U/\sqrt2<3U/4\)。按长度 \(2V+1\) 划分这一范围，每块每行至多两个圆交点。每个点交换坐标并反射后至多给四个 \(D\)。因此
\[
\#\{D:\text{至少一条早行通过}\}
\le48\left\lceil\frac{\lfloor3U/4\rfloor+1}{2V+1}\right\rceil
\le72U^{2/3}+96.
\]
这一上界无需展开全部区块。全部中央区间的穷尽判定和第二条真范数仍未完成。

### 标准库复验

正控 \(U=9611,\ A=81,\ x_0=6798\) 在同一候选直线上得到两个整数交点 \((6798,6794)\)、\((6794,6798)\)，达到单圆每块至多两点的上界。原生构造沿用 #1549 的固定版本。[固定构造](https://github.com/Samsen879/a303656/blob/676ac0b00e54582e531b3f82c065b1c0479dce18/analysis/native-fano-true-endpoint-ten-million-local-panel/verify.py)

See `verify.py`.

Root independently replayed the 89 native slabs and literal sharp positive control. The O(U^(2/3)) upper bound counts viable D, not exceptions to the original A303656 representation problem.
