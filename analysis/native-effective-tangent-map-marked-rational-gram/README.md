# Exact effective construction of an affine rational Gram witness with six marks

得到了原六标记的**显式有理仿射点**。构造用同一个切平面有理映射，六处分别选局部分支，再用固定 80 次牛顿迭代和两次整数 CRT 选出一对全局参数。原 \(3,5\) 指数和两个标签差保持精确。若 \(H=3^C+5^C\)，构造的有理目标及仿射坐标的分子、分母均有显式位长上界
\[
10^6\bigl(\lceil\log_2 H\rceil+1\bigr).
\]
这里得到的是同一**有理**目标的三个两平方表示。整数目标和整数坐标仍未得到。

### 从边界点到一个可计算的仿射点

令 \(C=20186395111860173428050\)、\(U=696150\)、\(V=156026934144900\)，并令 \(R=(103\cdot127\cdot131\cdot151+1)/2\)。用原来的差
\[
\begin{aligned}
d_i&=3^C-3^{C-Uj_i},& (j_1,j_2)&=(R-1,R),\\
e_i&=5^C-5^{C-V\ell_i},&(\ell_1,\ell_2)&=(R,R-1).
\end{aligned}
\]
因此两个早标签恰为 \(H-d_i-e_i\)。下方复验中的 `B,w,z` 定义原边界三角形。把 `gaps(p**45)` 换成上面四个**精确**幂差，按同一 Cramer 公式定义 \(W,A,J,M,N,L,F\)，再取
\[
\tau_1=1-\frac{2d_1WN}{L},\qquad
\tau_2=1-\frac{2d_2WJ}{L}.
\]
线性方程给 \(M=J-d_1W,\ N=J+(d_2-d_1)W\)。于是 \(d_1WN-L=JM,\ d_2WJ-L=MN\)，直接推出 \(\tau_i^2=1+d_i/F\)。模幂复验保证这些式子所需的分母非零，且 \(F=L^2/(4WJMN)>0\)。

设 \(a_i=d_i/(F+d_i),\ b_i=e_i/F\)。用 \(U_i=S_i/(F\tau_i)\) 归一化后，两个行列式平方条件是
\[
U_i^2=Y^2+a_iX^2+b_iZ^2.
\]
边界点为 \([0:1:0:1:1]\)。写 \(x=U_1-Y,\ y=U_2-Y,\ t=y/x\)，消去 \(Y\) 得
\[
t(a_1X^2+b_1Z^2)-(a_2X^2+b_2Z^2)=t(1-t)x^2.
\]
取 \(K=C-UR=20186395021793935607400\)、\(\sigma=3^{1-K/2}/2\)，记 \(\bar a_i=\sigma^2a_i\)。下面的有理映射在 \(x=1\) 的图上给两个平方：
\[
\begin{aligned}
\zeta&=\sigma\eta,&
t&=\frac{\bar a_2\eta^2+b_2}{\bar a_1\eta^2+b_1},&
\rho&=\frac{t(1-t)}{b_2-tb_1},\\
X'&=\frac{\zeta}{2}(v+\rho/v),&
Z'&=\tfrac12(v-\rho/v),&
Y'&=\tfrac12(a_1X'^2+b_1Z'^2-1).
\end{aligned}
\]
恒等式 \(X'^2/\zeta^2-Z'^2=\rho\) 即为复验。所求仿射坐标取
\[
\lambda=X'/Z',\qquad r=Y'/Z',\qquad
S_1=F\tau_1(Y'+1)/Z',\qquad S_2=F\tau_2(Y'+t)/Z'.
\]

### 六处局部像与确定的全局参数

在 \(p=2\) 取 \((\lambda_p,r_p)=(15,32)\)，其余五处取 \((-1,2349199168378848088)\)。按下列分支取 \(U_i^2=r_p^2+a_i\lambda_p^2+b_i\) 的局部平方根。表中种子是 \(U_i/p^{n_i}\) 的剩余类，在 2 处读模 4，其余读模 \(p\)。

| \(p\) | \((n_1,n_2)\) | 两个种子 |
|---:|---:|---:|
| 2 | \(3,2\) | \(-1,-1\) |
| 3 | \(0,0\) | \(1,-1\) |
| 103 | \(1,1\) | \(10,51\) |
| 127 | \(1,1\) | \(22,10\) |
| 131 | \(1,1\) | \(38,53\) |
| 151 | \(1,1\) | \(46,2\) |

置 \(x=U_1-r_p,\ y=U_2-r_p\)。切平面提升所需的额外平方是
\[
G_p=\frac{b_2x-b_1y}{\bar a_1y-\bar a_2x}.
\]
六处的 \(G_p\) 均为平方单位。取 \(\eta_p=\sqrt{G_p}\)，在 2 处选 \(1\bmod4\)，在 3 处选 \(1\bmod3\)，在四个 reserve 处选 \(-1/\sigma\bmod p\)。再取
\[
v_p=\frac{1+\lambda_p/(\sigma\eta_p)}{x}.
\]
代回有理映射得到 \((X',Y',Z')=(\lambda_p,r_p,1)/x\)。这一步给的是同一个映射对六个标记邻域的命中。

三进缩放是关键。原式中 \(v_3(a_2)=K-2\)，而
\[
\bar a_2=\frac{9(3^{UR}-1)}{4(F+d_2)},\qquad v_3(\bar a_1)=U .
\]
所以低精度复验可把 \(\bar a_2\) 化为 \(-9/(4F)\)。这时 \(x/27\equiv2,\ y\equiv1\bmod3\)，\(G_3\) 的分子、分母同为三阶，除以 \(27\) 后均为 \(2\bmod3\)。直接把未缩放的 \(d_1,d_2\) 截成零会丢掉这一读数。

以下有限算法指定实际的全局有理参数。令 \(\mathcal N(c,s)\) 从种子 \(s\) 开始，执行恰好 80 次 \(s\leftarrow(s+c/s)/2\)。

1. 对每个 \(p\)，用 \(\widehat U_i=p^{n_i}\mathcal N((r_p^2+a_i\lambda_p^2+b_i)/p^{2n_i},s_i)\) 代入 \(G_p\) 得 \(\widehat G_p\)。用上述 \(\eta_p\) 种子求 \(\widehat\eta_p=\mathcal N(\widehat G_p,s_\eta)\)，再用同一公式求 \(\widehat v_p\)。
2. 令 \(E=K+512\)，\(D_*=\prod_{p\in\mathcal P}p^3\)，其中 \(\mathcal P=\{2,3,103,127,131,151\}\)。取 \(\eta\) 为满足 \(\eta\equiv\widehat\eta_p\bmod p^E\) 的最小非负 CRT 代表。取 \(v=T/D_*\)，其中 \(T\) 为满足 \(T\equiv D_*\widehat v_p\bmod p^{E+3}\) 的最小非负 CRT 代表。有理剩余类用约分后的分母逆元计算。

误差界只用整数赋值。牛顿误差在奇素数处至少倍增，在 2 处由初始精度 2 按 \(j\mapsto2j-1\) 增长。\(G_p\) 的分母阶至多 7，取带符号平方根至多再损失一位，计算 \(v_p\) 至多再损失六位。因此两种近似均达到 \(2^{80}-32>E\) 位，CRT 后 \(\eta,v\) 各保留至少 \(E\) 位。映射中 \(t\) 的分母阶至多 3，\(\rho\) 的分母阶至多 4，且 \(v_p,Z'\) 的阶均为负。逐项相减，\(t\) 保留至少 \(E-6\) 位，\(\rho\) 至少 \(E-20\) 位，\(Z'\) 至少 \(E-21\) 位。\(X'\) 额外付出至多 \(K/2\) 位，最后 \(\lambda,r\) 均保留至少 \(E-K/2-32>12\) 位。故两个头及四个 reserve 的原读数都保留。

位长界来自 CRT 代表本身。\(\prod_{p\in\mathcal P}p<2^{31}\)，所以 \(\eta,v\) 的分子、分母位长至多 \(31(E+3)+1\)。用有理数乘除的位长可加、加减额外至多一位，沿上述有限公式传播，就得到开头的上界。牛顿中间分数的位长无需计入最终坐标。

最后，令 \(J_0\) 为平面转 \(90^\circ\)，以复数记
\[
q_0=\frac{L}{2B\,A\,(A+w)(A+z)},\qquad q_i=\tau_i q_0,\qquad d_0=S_0-Fr=0.
\]
取 \(S_0=Fr\)，以及
\[
q_i'=\frac{F\lambda q_i+S_iJ_0q_i}{F+d_i}\quad(0\le i\le2).
\]
则 \(\|q_i+q_i'\|^2=F((1+\lambda)^2+r^2)+d_i+e_i\)，其中 \(d_0=e_0=0\)。这给同一个 \(n=H+F((1+\lambda)^2+r^2)\) 的三组有理坐标。若将坐标统一乘以公共分母，两个差 \(d_i+e_i\) 会乘以分母的平方，因而不能据此得到原标签的整数证书。

### 内联复验

以下标准库脚本复验六处平方分支、切平面额外平方、分母阶、两个头及四个完整 \(p^3\) 读数。它用真实指数的模幂，所打印的 `PASS` 对应局部算术。全局点由上面的有限公式和精度证明指定，无需展开巨幂。

Run `python3 replay.py` for the exact six local branches and precision checks.

The finite formulas specify the original-scale rational point without expanding its enormous coordinates; replay verifies the local branches and does not materialize those coordinates. No integer solution is claimed.
