**构造出一个非空开参数族。** 对原 circle chart，所有满足
\[
\begin{aligned}
&s\in4\mathbb Z_2,\qquad s\in3^3\mathbb Z_3,\qquad
s\in7^3\mathbb Z_7,\qquad s\in11\mathbb Z_{11},\\
&s\in5+19^2\mathbb Z_{19}
\end{aligned}
\]
的有理半径都通过 \(2,3,7,11\) 的**完整局部函数范数条件**，却在 \(19\) 一致失败。四个通过处的精度可以任意加深。整数参数中，这个开族包含完整剩余类
\[
s\equiv112465584\pmod{147101724}.
\]
原始 832 位 \(C\) 仍为 **UNKNOWN**。

### 整个开族的固定证书

保留
\[
F(T)=T^{54}-T^{40}+3^{540}-3^{113}+7986363,\quad
T_0=5^5,\quad D=441\cdot39929,\quad C=F(T_0)/D
\]
及
\[
\phi_s(S)=T_0+\frac{2sS}{1+S^2},\qquad H_s(S)=F(\phi_s(S))/D.
\]

在 \(2\)，完整判别给出 \(s\in4\mathbb Z_2\) 即通过。在 \(p=3,7,11\)，\(C\) 都是单位，且 \(v_p(F(T_0))\) 分别为 \(2,2,0\)。若 \(v_p(s)>v_p(F(T_0))\)，对 \(F\) 的每个根 \(\alpha\)，都可在根域写成
\[
s^2-(\alpha-T_0)^2
=-(\alpha-T_0)^2
 \left(1-\frac{s^2}{(\alpha-T_0)^2}\right).
\]
括号中是平方，因为根均整，\(v_p(T_0-\alpha)\le v_p(F(T_0))\)，而 \(p\) 为奇数。故所有零点纤维都取得 \(i\)，极点阶数为偶数，锚点 \(S=0\) 的常数条件由 \(C\) 为单位保证。这证明的是完整局部范数性。

在 \(19\) 可固定同一个参数 **\(S=6\)**。当 \(s\equiv5\pmod{361}\) 时，
\[
\phi_s(6)\equiv63\pmod{361},
\qquad H_s(6)\equiv266=14\cdot19\pmod{361}.
\]
因此整个开族都有 \(v_{19}(H_s(6))=1\)。若 \(H_s\) 是两个 \(\mathbb Q_{19}(S)\) 平方之和，因 \(-1\) 在 \(\mathbb Q_{19}\) 非平方，两项在 \(S=6\) 的极点不能相消，故都可特化，所得值不能有奇赋值。与此同时 \(C\equiv18\pmod{19}\)，所以这个证书针对的是辅助 chart 的特化。

### 本 \(F\) 的精确全局闭合条件

令 \(G(Y)=Y^{27}-Y^{20}+A\)，其中 \(A=3^{540}-3^{113}+7986363\)，且 \(F(T)=G(T^2)\)。我重新核对了 \(G\) 的模 \(2\) 分解次数 \(8,19\) 和模 \(5\) 分解次数 \(10,17\)。两组可能的非平凡因子次数不交，故 \(G\) 不可约。令 \(E=\mathbb Q(\beta)\)，\(G(\beta)=0\)。因 \(N_{E/\mathbb Q}(\beta)=-A<0\)，\(F\) 也不可约。又因 \(N_{E/\mathbb Q}(-\beta)=A\) 的三进赋值为一，\(K=E(\sqrt\beta)\) 不含 \(i\)。

固定 \(s\in\mathbb Q^\times\)，设 \(\alpha^2=\beta\) 和 \(\Delta=s^2-(\alpha-T_0)^2\)。\(F\) 在实轴上恒正，故两个实分支值 \(T_0\pm s\) 都不是零点，\(\Delta\ne0\)。去掉偶阶分母后，分子的因子行为如下。

| 根域中的条件 | 分子在 \(\mathbb Q\) 上 | 在 \(\mathbb Q(i)\) 上 |
|---|---|---|
| \(\Delta\) 为平方 | 两个不可约 54 次因子 | 两个因子各自仍不可约，奇重数阻断范数 |
| \(-\Delta\) 为平方 | 一个不可约 108 次因子 | 分成两个共轭 54 次因子 |
| 两者均非平方 | 一个不可约 108 次因子 | 仍不可约，奇重数阻断范数 |

这是零点纤维的域 \(K\) 或 \(K(\sqrt\Delta)\) 的分类。它给出精确等价
\[
\boxed{\quad H_s\text{ 是全局高斯范数}
\iff -\Delta\in K^{\times2}
\ \text{且}\ C\in N_{\mathbb Q(i)/\mathbb Q}.\quad}
\]
因子配对后剩下的常数平方类可在 \(S=0\) 读取，值正是 \(C\)。局部版本须逐个检查 \(F\) 在 \(\mathbb Q_p\) 上的根域。已含 \(i\) 的分量自动通过，其余分量需要上述平方条件，最后再检查常数 \(C\) 的局部范数性。

### 任意有限通过面板仍有开族反控

更一般地，取任意有限素数集 \(P\)，假设 \(C\) 在所列各处都是局部范数。在 \(2\) 取 \(s\in4\mathbb Z_2\)，在所列奇惯性素数取 \(v_p(s)>v_p(F(T_0))\)，并可再提高任意指定深度。然后总能选择 \(q\notin P\)、\(q\nmid C D\)，使 \(q\equiv3\pmod4\) 且 \(F\bmod q\) 有简单根。证明是在包含 \(K(i)\) 的正规闭包中取一个固定 \(\alpha\)、翻转 \(i\) 的自同构，再应用切博塔廖夫定理。 [切博塔廖夫原文](https://doi.org/10.1007/BF01206606)

若该简单根为 \(t\bmod q\)，令 \(d=t-T_0\)，选 \(u\ne0\) 且 \(u^2\ne d^2\)。指定
\[
s\equiv \frac{u+d^2/u}{2}\pmod q
\]
即可使纤维判别式成为非零平方，从而在 \(q\) 产生一个简单有理零点。CRT 将这个失败条件与 \(P\) 的任意指定通过深度合在同一个开族中。对某个**固定**半径，若全局域平方条件失败，同样可以在正规闭包中固定 \(\alpha,\sqrt\Delta\) 而翻转 \(i\)，从而得到无穷多个此类辅助否决素数。这解释了有限面板通过与全局因子闭合之间的差别。

See `verify.py`.

复验输出为 `112465584 147101724 63 14`。得到的是一个辅助 chart 的一致全局否决，未得到原 \(C\) 的奇赋值惯性因子或整数两平方坐标。

Root checked the exact CRT class and the uniform fixed-point obstruction on p=19. At every other finite-panel odd inert prime, radius valuation strictly exceeding that of F(T) gives the whole function norm gate if the constant C is locally a norm. The auxiliary open-family obstruction does not settle C.
