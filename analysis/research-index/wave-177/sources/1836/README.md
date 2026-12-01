# Bound a moving-offset H91 cover by two real quadratic fields

For D_c = W − (7Z² + c)², a Matveev height bound excludes every |c| ≤ 10^130 at any frozen orbit exponent, including phase-dependent selections. Shows the four-embedding norm-truncation barrier and validates a real off-orbit control. No new tenth positive; 9/47/e73 and constants replayed. Independent proof review pending.

首系数非平方的覆盖族得到一个有效界。令
\[
D_c(Z)=W(Z)-(7Z^2+c)^2=51Z^4+(36-14c)Z^2+5-c^2,\qquad c\in\mathbb Z.
\]
**\(c\) 可以随实际指数 \(e\) 改变。** 若 \(e\ge1000\) 且 \(D_c(Z_e)\) 在 \(\mathbb Q(\sqrt{10})\) 中有平方根，令 \(H=\max(2,|c|)\)，则
\[
\boxed{e<10^{20}(1+\log H)(1+\log(60e)).}
\]
因此对全部 \(|c|\le10^{130}\)，命中必有 \(e<10^{25}\)，远低于冻结起点 \(E\)。这同时排除整个系数盒中的固定图和随相位选图。没有枚举到 \(10^{25}\)，也没有展开任何冻结大指数。

这次还精确定位了上一轮的整数范数方法为何失效：加入首系数的平方根后，全范数的最高指数等于截断余式的**指数跨度**，所以延长同类截断无法使范数趋零。有效界改由第二个 Pell 单位和非零对数线性形式给出。第十个受保护整数坐标仍未知。

### 四嵌入的范数障碍

令 \(K=\mathbb Q(\sqrt{10})\)、\(T=\gamma^e\)。若 Laurent 首项的平方根需要扩域 \(L=K(\sqrt a)\)，形式截断 \(G\) 的各项都属于 \(\sqrt a K[T,T^{-1}]\)。对假定的 \(Y\in K\)、\(Y^2=D\)，扩域符号共轭给出
\[
N_{L/K}(Y-G)=D-G^2=R.
\]
若 \(R\ne0\) 的两端指数是 \(l\le h\)，则
\[
N_{L/\mathbb Q}(Y-G)=R(T)R^\sigma(T^{-1})
\]
的最高指数恰为 \(h-l\)，其系数是唯一的乘积 \(r_h\,\sigma(r_l)\ne0\)。再乘固定分母只改变系数。因而这类纯平方根截断的范数最多保持常数阶，不能得到原先的 \(O(T^{-1})\)。

原坐标控制取 \(c=2\)。首项为 \(51T^4/10^6\)，在 \(K\) 中非平方。把平方根截到 \(T^{-2}\)，精确余式为
\[
R=-\frac{136430}{2601}T^{-2}
  -\frac{306341035}{132651}T^{-4}.
\]
所以四嵌入范数实际增长如 \(T^2\)。这张图在冻结模 5、53 分别读成非零平方 4、40，两个低位条件均允许它。

### 为什么第二个 Pell 单位给出有效界

设 \(b=36-14c\)、\(\Delta=b^2-204(5-c^2)=400c^2-1008c+276\)。\(\Delta/4\equiv1\bmod4\)，所以 \(\Delta\ne0\)。由于 \(D_c(Z_e)\) 为整数，其在 \(K\) 中为平方时，必可写成 \(d_0 y^2\)，其中 \(d_0=1\) 或 \(10\)，\(y\) 是非负整数。于是
\[
X=102Z_e^2+b,\qquad
\alpha=X+2y\sqrt{51d_0},\qquad
N(\alpha)=\Delta .
\]
在两种实二次域中分别取范数一单位
\(\varepsilon=50+7\sqrt{51}\) 或 \(271+12\sqrt{510}\)。

只需处理 \(\log H\le e\)，因为另一情形自动满足所证不等式。此时 \(T^2>10^8H^2\)，\(|b|\le50H\)、\(|\Delta|<10^4H^2\)，故 \(X>T^2/20\)、\(|\bar\alpha|<1\)、\(1<\alpha<T^2\)。由
\[
2X=\frac{51}{250}(T^2-2+T^{-2})+2b,\qquad
\alpha=2X-\bar\alpha
\]
得到
\[
0<\left|\frac{250}{51}\alpha\gamma^{-2e}-1\right|
 <\frac{1000H}{T^2}<\exp(-e).
\]
非零性来自 \(\mathbb Q(\sqrt{51d_0})\cap K=\mathbb Q\)，而 \(\gamma^{2e}\) 不在 \(\mathbb Q\)。

写 \(\alpha=\alpha_0\varepsilon^n\)，使 \(1\le\alpha_0<\varepsilon<600\)。则 \(0\le n<60e\)，且 \(|\alpha_0'|\le10^4H^2\)。对三个正实代数数 \(\rho=(250/51)\alpha_0,\varepsilon,\gamma\)，在实四次复合域中用 Matveev 的实数乘积型下界。三个 \(A_i\) 可取 \(100(1+\log H),100,200\)，它们分别覆盖 \(4h(\rho),4h(\varepsilon),4h(\gamma)\) 及绝对对数。指数绝对值界取 \(60e\)，若 \(n=0\) 则删掉该项。标准系数
\[
1.4\,30^6\,3^{4.5}\,4^2(1+\log4)
\]
乘上述 \(A_i\) 后，小于 \(10^{20}(1+\log H)\)。与显式上界比较即得结论。取 \(H\le10^{130}\)，在 \(e=10^{25}\) 代入已有矛盾，且 \(e/(1+\log(60e))\) 此后递增。

**整数正控**取已知原指数 8，用其真实高斯坐标 \(x_8,y_8\) 设 \(c=x_8-7Z_8^2\)。复验确认 \(c\) 有 124 位十进制且 \(D_c(Z_8)=y_8^2\)。这是系数盒内的实际离轨命中。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已重跑。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.

```text
Matveev envelope 34012224000000000000 cutoff 10000000000000000000000000
literal off-orbit hit 8 offset digits 124
four-embedding residual -136430/2601 -306341035/132651 norm top exponent 2
protected 9/47/e73 checked
```

Reference: [Matveev (2000)](https://doi.org/10.1070/IM2000v064n06ABEH000314); [explicit multiplicative corollary as used in Theorem 2.1](https://doi.org/10.1016/j.jnt.2020.05.005).
