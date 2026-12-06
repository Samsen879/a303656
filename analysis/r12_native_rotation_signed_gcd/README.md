# Split the shared native rotation support into two exact gcds

**原生两端的共有平方自由部分有统一的次指数界，并受分取向的整模字符约束。** 还能精确定位剩下的因子问题：只有达到差值赋值上界的共有素数，才需要额外检查两端是否都为奇赋值。

### 分取向的精确约化

令
\[
L=U/2,\qquad a=K/U,\qquad b=1+W/U,\qquad
C=T^L=3^L5^{W/2},\qquad \delta=b(a+1)-a.
\]
两端范数都恰有一个因子 \(2\)。定义
\[
G_\varepsilon=\tfrac12\gcd(h_2,C-\varepsilon),\qquad \varepsilon=\pm1.
\]
两个 \(G_\varepsilon\) 是互素奇数，且 \(\gcd(h_1,h_2)=2G_+G_-\)。更进一步，
\[
\boxed{G_\varepsilon=\tfrac12\gcd(C-\varepsilon,\ 5^{U\delta}+1).}
\]
因为在模 \(C-\varepsilon\) 下，\(3^K=(3^L)^{2a}\equiv5^{-aW}\)，所以 \(h_2\) 乘单位 \(5^{aW}\) 后恰为 \(5^{U\delta}+1\)。这把共有因子的计算转成两个较小模数上的幂与 gcd，无需展开 \(h_1,h_2\)。

对共有奇素因子的平方自由积，以及两端都为奇赋值的共有平方自由部分，同一个界都适用：
\[
\log_2(G_+G_-)<2U+3W
=468080803827000<K^{2/3}.
\]
若 \(U,W\) 固定而改变 \(K\)，上界甚至与 \(K\) 无关。该界仍远大于原系数盒所需的分母尺度。

### 整模字符约束

原生 \((b-1)/2\) 和 \(\delta\) 都是奇数。上式直接给出
\[
5^{U\delta}\equiv-1\pmod{G_\varepsilon},\qquad
3^{L\delta}\equiv-\varepsilon\pmod{G_\varepsilon}.
\]
第二式来自 \(C^\delta=\varepsilon\) 和 \(5^{(W/2)\delta}\equiv-1\)。因此对 \(G_\varepsilon\) 的任一非平凡因子，底数 \(5\) 的阶的 \(2\)-部分恰为 \(4\)。底数 \(3\) 的阶在 \(\varepsilon=-1\) 块为奇数，在 \(\varepsilon=+1\) 块恰含一个因子 \(2\)。

再用共有奇素因子均分裂于 \(\mathbb Q(i)\)，可得 \(p\equiv1\bmod12\) 且 \((5/p)=(2/p)\)。所以任一共有奇素因子只能落在
\[
\{1,13,37,49\}\pmod{120}.
\]
这四个类构成乘法子群，故**任一共有奇因子整体**也满足这一限制，包括两种平方自由部分。

### 剩余的精确因子问题

令 \(S_\varepsilon\) 为 \(G_\varepsilon\) 中在两端均有奇赋值的素数之积，记
\[
B=h_2/G_\varepsilon,\qquad M=(C^2-1)/G_\varepsilon.
\]
以 \(\operatorname{sf}\) 表示取奇赋值素数所得的平方自由部分。由于
\(h_1/G_\varepsilon=3^U B-5^UM\)，有
\[
\boxed{
S_\varepsilon=
\frac{\operatorname{sf}(G_\varepsilon)}
{\gcd\!\left(\operatorname{sf}(G_\varepsilon),
             \operatorname{sf}\bigl(B(3^UB-5^UM)\bigr)\right)}.
}
\]
对 \(\operatorname{sf}(G_\varepsilon)\) 中满足 \(p\mid M\) 的素数，两端赋值都等于共同的较小赋值，故必保留。只有 \(p\nmid M\) 的素数可能被删去。这正是 \(v_p(G_\varepsilon)=v_p(C-\varepsilon)\) 的饱和情形。

因此，尚未解决的算术步骤是：提取这两个较小 gcd 的平方类，再仅对饱和素数检查超出共有深度的赋值奇偶。当前没有算出这些平方类，也没有据此排除整种取向。

以下标准库复验已运行。小参数控制说明两种平方自由部分确会不同：在符合同一指数结构的例子中，\(G_-=13\)，而两端的 \(13\)-赋值分别为 1 和 2，所以 \(S_-=1\)。



Replay: `python3 -I -S -B verify.py`.
