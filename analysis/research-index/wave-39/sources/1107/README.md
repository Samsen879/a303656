**真实带符号 CRT 余项有两个可支付的区域。** 大公除子区在 \(X^{o(1)}\) 的截断处即可绝对删除。另一个区域允许两侧除子同时增长到接近 \(\sqrt X\)；只要它们在实际条件纤维上的周期互素，中心化主项就逐纤维精确消失。这两个结论都适用于两条零漏筛切片的完整双支撑块，并保留轴和标签重数。 [原生核心与实际窗口](https://github.com/Samsen879/a303656/pull/1071)

### 精确两段展开

取 \(L=\log X\)，\(48\mid Q\)，在 \([X,2X]\cap\{n\equiv r\bmod24\}\) 上平均，其中 \(r=10,14\)。记 \(P_Q\) 为按实际余类纤维计算的条件期望。令
\[
\ell(d)=
\begin{cases}
(-1)^{\Omega(d)},&d\text{ 的每个素因子均为 }3\bmod4,\\
0,&\text{其余情形}.
\end{cases}
\]
取 \(\ell(1)=1\)。对正整数 \(m\)，逐素数求和给出 \(b(m)=\sum_{d\mid m}\ell(d)\)。分成 \(d\mid Q\) 和 \(d\nmid Q\) 两段。第一段是模 \(Q\) 函数，所以对**每条**原生标签 \(h\)，有精确恒等式
\[
(I-P_Q)b(n-h)=
 \sum_{\substack{d\le2X\\d\nmid Q}}\ell(d)(I-P_Q)\mathbf1_{d\mid n-h}.
\tag{1}
\]
条件模数读到的素数幂深度决定哪些项被消掉。仅有素因子支撑包含关系还不够。

令 \(I_a=[X,2X]\cap\{n\equiv a\bmod Q\}\)，\(m_a=|I_a|\)。在每个非空纤维，(1) 的配对核为
\[
\frac{\#\{n\in I_a:d\mid n-h,\ e\mid n-h'\}}{m_a}
-\frac{\#\{n\in I_a:d\mid n-h\}\,\#\{n\in I_a:e\mid n-h'\}}{m_a^2}.
\tag{2}
\]
两项分别使用实际同点和同纤维两点。下面的界都按 \(m_a/|\Omega_{X,r}|\) 加权，再对原生有序异值标签对求和。

### 两个可删除区域

**一、大公除子区。** 设 \(U_X=\max_{1\le m\le2X}\tau(m)\)。对 \(Q\le X/10,\ D\ge2\)，在 \(\gcd(d,e)\ge D\) 的区域，即使把带符号项逐项取绝对值，总量也至多
\[
\boxed{\displaystyle
O\!\left(L^4 U_X^2\left(\frac{U_X+\tau(Q)}D+\frac{Q L}{X}\right)\right).}
\tag{3}
\]
证明同点项时，若 \(g=\gcd(d,e)\)，必有 \(g\mid h-h'\)。对每个目标，可供选择的 \(d,e\) 至多 \(U_X^2\) 对。由于 \(h\ne h'\)，可用的 \(g\ge D\) 至多 \(U_X\) 个，每个 \(g\mid n-h\) 在粗切片上的比例为 \(O(1/g)\)。这给出 \(O(U_X^3/D)\) 的逐标签对界。

背景项先均匀取粗切片上的 \(n\)，再在同一实际纤维均匀取 \(n'\)。对 \(g\le2X\)，
\[
\mathbb P(g\mid n-h,\ g\mid n'-h')
\ll \frac1g\left(\frac{\gcd(g,Q)}g+\frac QX\right).
\]
第二个括号来自纤维内的真实步长和端点。用 \(\gcd(g,Q)=\sum_{t\mid g,\ t\mid Q}\varphi(t)\)，对 \(g\ge D\) 求和得到 \(O(\tau(Q)/D+QL/X)\)。乘上 \(U_X^2\) 和 \(O(L^4)\) 个有序标签对即得 (3)。

特别地，对任意固定 \(\kappa>0\) 和 \(Q\le X^{1-\kappa}\)，取
\[
D=\exp\!\left(\frac{11\log(2X)}{\log\log(2X)}\right)
\]
即可使 (3) 为 \(o(L^3)\)。这里 \(U_X\le \exp(3\log(2X)/\log\log(2X))\) 对充分大的 \(X\) 成立。一个初等证明是将素因子在 \(\sqrt{\log(2X)}\) 处分段：小素数对 \(\log\tau\) 的贡献为 \(O(\sqrt{\log X}\log\log X)\)，大素数的带重数个数至多 \(2\log(2X)/\log\log(2X)\)。

**二、条件周期互素且乘积适中的区。** 写
\[
d_*=\frac d{\gcd(d,Q)},\qquad e_*=\frac e{\gcd(e,Q)}.
\]
在 \(d,e\nmid Q\)、\(\gcd(d_*,e_*)=1\)、\(d_*e_*\le W\) 的整个区域，绝对总量至多
\[
\boxed{\displaystyle
O\!\left(L^4\frac QX\,\tau(Q)^2 W\log(2W)\right).}
\tag{4}
\]
在 \(n=a+Qj\) 中，两侧若单独兼容，就各指定一个模 \(d_*\)、\(e_*\) 的实际根。互素时联合计数为 \(m_a/(d_*e_*)+O(1)\)。边际计数分别为 \(m_a/d_*+O(1)\)、\(m_a/e_*+O(1)\)。代入 (2)，主项精确抵消，只剩 \(O(1/m_a)=O(Q/X)\)。单侧不兼容时整个核为零。每个有效周期最多有 \(\tau(Q)\) 个原除子提升，而 \(d_*e_*\le W\) 的有序正整数对有 \(O(W\log(2W))\) 个，故得 (4)。

对上一轮的对角链，可取 \(W=X/(Q\tau(Q)^2L^3)\)，此时 (4) 为 \(O(L^2)\)。该区包含两侧都趋于无穷的有效周期。互素条件也等价于 \(\gcd(d,e)\mid Q\)。

这些估计支付了真正的布尔展开中的两个尾区。余下仍包含条件周期不互素的中小公除子区，以及乘积超过 \(W\) 的互素短窗区。两区中的有符号协方差尚未受控。

### 内联复验

下面取 \(X=1024,\ Q=48\)，在两条切片各取完整双支撑块。用平方坐标核对 (1)，随后按实际 \(n,n'\) 枚举 (2)。三列依次为全部异值对余项、\(\gcd(d,e)\ge7\) 区、有效周期互素且乘积至多 \(100\) 的区。


Run `python3 -I -S -B replay.py` to independently compare the genuine square-coordinate and signed CRT finite terms.
