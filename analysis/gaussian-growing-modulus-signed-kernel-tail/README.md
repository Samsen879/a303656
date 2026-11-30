**可以无条件把全窗 Gaussian 投影剩余压到 \(O((\log X)^{-1/2})\)。** 取一个明确的增长模数 \(Q_X\le X^{1/4}\)，完整原生 3/5 标签族的结论对任意有界实标签权都成立。关键新估计是大素因子遗漏项的 \(P^{-1/2}/\log P\) 分箱界，来自真实标签差的乘法阶。

## 定理

沿用实际窗 \(\Omega=(X,2X]\cap\mathbb Z\)、\(L=\log X\)、\(M=L^2/(\log3\log5)\) 及全部指数标签 \(h_\lambda=3^c+5^d\le2X\)，保留重数。设 \(R(m)=r_2(m)/4\) 对 \(m>0\) 成立，其他处取零，并写
\[
G_w(n)=\frac1M\sum_\lambda w_\lambda R(n-h_\lambda),
\qquad |w_\lambda|\le1 .
\]

令
\[
Q(Y)=\prod_{p\le Y}p^{\lfloor\log(Y^3)/\log p\rfloor},
\]
取最大的整数 \(Y\ge2\) 使 \(Q(Y)\le X^{1/4}\)，并令 \(Q_X=Q(Y)\)。对充分大的 \(X\)，Chebyshev 界给 \(Y\asymp L\)。若 \(P_{Q_X}\) 是按**实际纤维大小**作的条件期望，则一致地对所有有界实权 \(w,v\)，
\[
\boxed{\quad
\left|\left\langle (1-P_{Q_X})G_w,\,
                         (1-P_{Q_X})G_v\right\rangle_\Omega\right|
\ll L^{-1/2}.
\quad}
\tag{1}
\]
权可以随 \(X\) 变化。结合上一轮的短窗比较，(1) 也一致适用于长度至少 \(X^{4/5}\) 的实际子窗，投影按该子窗的纤维大小重算。

## 主核与遗漏导子

令 \(c_d(h)\) 为 Ramanujan 和，定义
\[
b(d)=
\begin{cases}
1&d\text{ 为奇数},\\
0&d\equiv2\pmod4,\\
4&4\mid d.
\end{cases}
\]
对非零差 \(h\)，有两个精确式
\[
\Gamma_Q(h)=\left(\frac\pi4\right)^2
   \sum_{d\mid Q}\frac{b(d)c_d(h)}{d^2},
\qquad
\kappa(h)=\left(\frac\pi4\right)^2
   \sum_{d\ge1}\frac{b(d)c_d(h)}{d^2}.
\tag{2}
\]
第一个式子来自模 \(Q\) 的圆范数密度。导子为 \(d\) 的 Fourier 系数绝对平方正好是 \(b(d)/d^2\)，由二次 Gauss 和的平方计算得到。第二个式子绝对收敛。奇素数因子是 \((1-p^{-2})\sum_{a=0}^{v_p(h)}p^{-a}\)。二进因子在 \(h\) 为奇数时为 \(1\)，在 \(v_2(h)=j\ge1\) 时为 \(2-3/2^j\)。相乘正好得到 Chamizo 的移位相关主系数，按 \(R=r_2/4\) 归一化。[Chamizo 的主项与一致误差](https://arxiv.org/pdf/2009.01667)

记 \(Z_Y(h)=\sum_{p>Y,\ p\mid h}1/p\)。对 \(0<|h|\le2X\)，Ramanujan 素数幂公式给
\[
\sum_{d\ge1}\frac{|c_d(h)|}{d^2}\ll \log(2L).
\]
具体地，\(p\nmid h\) 的局部因子是 \(1+p^{-2}\)，\(p\mid h\) 的局部因子至多 \(1+p^{-1}\)。对 (2) 中遗漏的 \(d\) 标记一个不合格素数幂并作正项求和，得到
\[
\boxed{
|\kappa(h)-\Gamma_{Q(Y)}(h)|
\ll \log(2L)
\left(
Z_Y(h)+\frac1{Y\log Y}+\frac1{Y^2}
\right).
}
\tag{3}
\]
其中 \(1/(Y\log Y)\) 支付不整除 \(h\) 的大素因子。若 \(p\le Y\)，第一个遗漏的 \(p^a\) 大于 \(Y^3\)，局部尾至多 \(2/Y^3\)。对这些小素数求和给 \(Y^{-2}\)。因此 (3) 同时支付混合导子，包含有大素因子且另带任意小素数幂的项。

## 真实标签差的大素因子尾

固定三个指数，数第四个指数 \(c\)。对 \(p>Y\)，若同余可解，\(c\) 只落在模 \(\operatorname{ord}_p(3)\) 的一个类。因此在全部实际标签对上，以 \(M^2\) 归一化，
\[
M^{-2}\#\{(\lambda,\mu):p\mid h_\lambda-h_\mu\}
\ll \frac1{\operatorname{ord}_p(3)}+\frac1L .
\tag{4}
\]
这使用真实指数端点，并允许两条标签的指数盒大小不同。

对 \(P\le p<2P\)，阶数至多 \(T\) 的素数都整除 \(\prod_{j\le T}(3^j-1)\)，故只有 \(O(T^2/\log P)\) 枚。将 \(\sqrt P\) 以下的阶数分成二进箱，对于阶数在 \([T,2T)\) 的一箱，其贡献至多 \(O(T/(P\log P))\)。较大阶数直接用 Chebyshev 素数计数。两段合起来给
\[
\boxed{\quad
\sum_{P\le p<2P}\frac1{p\,\operatorname{ord}_p(3)}
\ll \frac1{\sqrt P\log P}.
\quad}
\tag{5}
\]

在 (4) 中对 \(Y<p\le L^2\) 求和。因 \(Y\asymp L\)，这一带的素数倒数和为 \(O(1)\)，所以端点项只付 \(O(L^{-1})\)。对 \(p>L^2\)，每个非零的真实差 \(h\) 都满足
\(\sum_{p>L^2,\ p\mid h}1/p\ll1/(L\log L)\)，由 \(|h|\le2X\) 直接得到。因此
\[
\frac1{M^2}\sum_{h_\lambda\ne h_\mu} Z_Y(h_\lambda-h_\mu)
\ll \frac1{\sqrt Y\log Y}+\frac1L.
\]
代入 (3)，得到整个实际异值标签对上、取绝对值后仍成立的
\[
\frac1{M^2}\sum_{h_\lambda\ne h_\mu}
|\kappa(h_\lambda-h_\mu)-\Gamma_{Q_X}(h_\lambda-h_\mu)|
\ll L^{-1/2}.
\tag{6}
\]

从 (6) 回到真实协方差，只需上一轮的格点与移位相关误差。同值标签项为 \(O(L^{-1})\)。只有 \(O(L)\) 条标签高于 \(X\)，而 \(\kappa\)、\(\Gamma_Q\) 的逐项上界为 \(O(\log(2L))\)，所以全窗活动端点只付 \(O(\log(2L)/L)\)。Chamizo 的实际窗误差以及 \(Q_X\le X^{1/4}\) 的纤维格点误差均为多项式小量。由此得到 (1)。项目 [#197](https://github.com/Samsen879/a303656/pull/197) 的公开说明给出全窗 Gaussian 极限；这里给出具体增长模数以及按真实阶数计出的定量遗漏尾。

## 原生复验

以下直接比较模 \(Q\) 的整数圆范数直方图和 (2) 的有限导子和。输出除去了公共因子 \((\pi/4)^2\)。

Run `python3 -I -S -B verify.py`.

实跑输出

```text
12 2 4/9
12 4 4/3
12 192 11/6
36 2 4/9
36 4 4/3
36 192 16/9
360 2 32/75
360 4 16/15
360 192 448/225
```

(1) 支付了这个 \(Q_X\) 上的真实 Gaussian 协方差输入。要把它转成新的布尔例外率，仍需控制该增长投影的低均值纤维。这里没有从协方差趋零推断轮廓严格为正，也没有改变总体例外界。