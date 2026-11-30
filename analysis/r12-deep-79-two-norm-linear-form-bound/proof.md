**高深度剩余可以再缩小。** 对原冻结轨道，设 \(q=79^h,\ h\ge5\)，\(\det C\ne0,\ \|C\|_F\le100\)，并写
\[
S=P^{\mathsf T}C+C^{\mathsf T}P,\qquad
-\det F=Dd^2,\qquad \delta=-\det S.
\]
其中 \(D\) 是判别式的平方自由部分。在 [#689 的非对齐剩余](https://github.com/Samsen879/a303656/pull/689/files) 中，**若 \(\delta>0\) 且 \(D\le10^8\)，则所有冻结指数都无整数命中**。证明先从行列式约束 \(h\)，再从原 Pell 轨道约束指数，中途允许 \(C\) 和 \(D\) 随指数变化。

### 第一条界从行列式取得

令 \(c=\det C,\ r=\operatorname{tr}(P^{\mathsf T}C)\)。精确展开给出
\[
Dd^2=\delta q^2-2crq-c^2.
\]
这里 \(|c|\le5000,\ |r|<400,\ |\delta|\le10^5\)。由于 \(q\ge79^5\)，正判别量已排除 \(\delta<0\)。

当 \(\delta>0\) 时，令 \(x=\delta q-cr\)，则
\[
x^2-\delta Dd^2=c^2(r^2+\delta)=N_1,\qquad 0<N_1<10^{13}.
\]
若 \(\delta D\) 是平方，左边为两个正整数的乘积，直接给出 \(q<10^{14}\)。否则，令 \(E\) 为 \(\delta D\) 的平方自由部分，取 \(\mathbb Z[\sqrt E]\) 中的范数一 Pell 单位 \(\epsilon>1\)。把
\[
\Theta_1=x+d\sqrt{\delta D}=\rho_1\epsilon^{n_1},
\qquad 1\le\rho_1<\epsilon
\]
代入，得到
\[
0<\left|\frac{\rho_1}{2\delta}\epsilon^{n_1}79^{-h}-1\right|
=\frac{|2cr+N_1/\Theta_1|}{2\delta q}
<\frac{10^{14}}q.
\]
非零性来自 \(\Theta_1\) 的无理性。由于 \(E\le10^{13}\)，连分数周期的状态计数给出 \(\log\epsilon<10^{22}\)。三个对数项的高度参数可取 \(10^3,10^{23},10^{23}\)，指数上界为 \(200h\)。Matveev 下界在 \(h\ge10^{67}\) 时会要求 \(h/2<10^{63}(1+\log(200h))\)，不等式在该范围不成立。因此 **\(\log q<10^{68}\)**。[Matveev 原论文](https://doi.org/10.1070/IM2000v064n06ABEH000314) · [实数版，Theorem 2.1](https://real.mtak.hu/104757/)

### 第二条界回到原冻结指数

记 \(m=R+Mk\)、\(\lambda=(39480499+2496966\sqrt{250})^4\)、\(X=\lambda^m\)。原轨道给出 \(300A=X+X^{-1}+298\)。用 #689 的第二个固定范数，置 \(\Delta=Dd^2,\ T=\operatorname{tr}F\)，则整数命中给出
\[
\Theta_2=\Delta A-2Tq^2+V\sqrt\Delta,\qquad
N_2=4q^4(T^2+4\Delta),\qquad V=q^2|\det(z,Fz)|.
\]
将 \(\Theta_2\) 按 \(\mathbb Q(\sqrt D)\) 的范数一单位归一后，再比较 \(150\Theta_2/(\Delta X)\)。它与 1 的差非零，因为 \(D\ne10\)，且其绝对值至多
\[
\frac{299+600|T|q^2+150N_2}{X}.
\]

这次用第一条界控制移动系数的高度。具体地，\(|T|<1000q,\ \Delta<10^6q^2,\ N_2<10^8q^6\)。由 \(D\le10^8\)，第二个 Pell 单位的对数小于 \(10^{14}\)。三个高度参数可取 \(10^3,10^{15},10^{70}\)，指数上界为 \(200m\)。Matveev 下界给出 \(m/2<10^{102}(1+\log(200m))\)，排除 \(m\ge10^{106}\)。而原冻结 \(R>10^{110}\)。

### 剩余范围与原生对照

在 \(\|C\|_F\le100,\ h\ge5\) 的非对齐剩余中，现在只需考虑：

- **\(\delta>0,\ D>10^8\)**。
- **\(\delta=0\)**。此时 \(S\) 为秩一负半定，且 \(c=5s^2\)、\(1\le |s|\le31\)。这是因为 \(((P^{\mathsf T}C)_{12}-(P^{\mathsf T}C)_{21})^2=\delta+20c\)。行列式方程缩成 \(Dd^2+c^2=2c|r|79^h\)，其中 \(79\nmid c\)。

真实深层对照取 \(k=5988788457229889800\)、\(h=5\)、\(C=\begin{pmatrix}-18&-10\\-4&-11\end{pmatrix}\)。它有 \(\delta=936,\ D=14200138487211466>10^8\)。在 3、31、79 处的原生非奇异初值分别为 \((0,1),(4,12),(0,39)\)，所以这三处可以任意提升。它位于仍待处理的高 \(D\) 范围。

Run `python replay.py` for the actual depth-five local control and independently checked numeric bounds. The two analytic inequalities use the cited real Matveev estimate.
