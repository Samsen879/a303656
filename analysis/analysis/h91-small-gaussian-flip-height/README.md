# Quantitative small-flip exclusion on the protected H91 chart

**A mixed orientation must flip a large product of prime-power blocks.** For the protected mixed chart, write \(x=5(Z+u)\), \(N=x^2+w^2\), and \(E=1+u+w\). If an integer square exists, let \(M\) be the smaller of the flipped and unflipped norms relative to \(x+iw\). Then
\[
\boxed{\quad
\log(ME)>\frac{\ell}{10^{20}(6+\log\ell)},\qquad
Y+Z\sqrt{250}=\beta^\ell,\quad \ell\ge10^{30}.
\quad}
\]
This is a bound on the Gaussian factorization itself. In particular, if one full prime-power block of \(N\) leaves a cofactor at or below \(\exp(\ell/[10^{20}(6+\log\ell)])/E\), **every orientation is excluded**.

## 第二 Pell 归约

记 \(X=\beta^\ell=Y+\sqrt{250}Z\)，其中 \(\beta=39480499+2496966\sqrt{250}\)。写
\[
x=5(Z+u),\qquad N=x^2+w^2,\qquad E=100Z^2+18+11N.
\]
原平方条件是 \(c^2=NE-4\)，取 \(c>0\)。令 \(\rho\) 为翻转的完整高斯素数幂块的乘积，\(m=N(\rho)\)，\(\rho^2=A+iB\)。完整共轭允许选择较小的互补块，同时把虚部条件写成 \(\pm2\)。于是
\[
g=a+ib=(x+iw)\bar\rho/\rho,\qquad
mb=wA-5(Z+u)B,\qquad
(c+2\sigma i)=g(r+is),\quad \sigma=\pm1.
\]
特别地，\(-ms=mb\,c/N-2\sigma ma/N\)。这个符号不会改变第二 Pell 方程的主项。

令 \(U=1+u+w\)。在上一轮反设 \(\log(mU)\le\ell/[10^{20}(6+\log\ell)]\)、\(\ell\ge10^{30}\) 下，\(mU\le Z/10\) 且 \(1000mU^2/Z<1\)。将 \((c/N)^2=11+(100Z^2+18)/N-4/N^2\) 展开，有
\[
\left|c/N-\sqrt{15}+\frac{4u}{\sqrt{15}Z}\right|
 \le 100U^2/Z^2.
\]
例如，先写 \(N/(25Z^2)=(1+u/Z)^2+w^2/(25Z^2)\)，则平方量减去 \(15-8u/Z\) 的误差至多 \(24U^2/Z^2\)，再用平方差取根。代入 \(mb\) 后，适当同时变号得到
\[
P=\pm(-75B)>0,\quad Q=\pm(15wA-55uB),\quad v=\pm(-ms),\qquad
\left|v-\frac{PZ+Q}{\sqrt{15}}\right|\le1000mU^2/Z.
\]
这里 \(B=0\) 时，原始性迫使翻转因子为单位，上一轮的轴界已排除该情形。对 \(B\ne0\)，有 \(PZ+Q>0\)、\(v>0\)，且
\[
0<|L|<10^7m^2U^2,\qquad L=(PZ+Q)^2-15v^2.
\]
非零来自 \(\sqrt{15}\) 的无理性。

取 \(\eta=PZ+Q+\sqrt{15}v\)、\(a_0=P/\sqrt{250}>0\)，令 \(\epsilon=4+\sqrt{15}\) 并写 \(\eta=\gamma\epsilon^n\)，使 \(\sqrt{|L|}\le\gamma<\epsilon\sqrt{|L|}\)。这里 \(0\le n<30\ell\)。迹恒等式
\[
\eta+L/\eta=a_0(X-X^{-1})+2Q
\]
给出 \(|\eta/(a_0X)-1|\le10^9mU/X\)。**该量严格非零**。在四次全实域 \(\mathbb Q(\sqrt{10},\sqrt{15})\) 中，固定 \(\sqrt{15}\) 并反转 \(\sqrt{10}\) 的自同构固定 \(\eta\)，却把 \(a_0X>0\) 送到 \(-a_0X^{-1}<0\)。

Matveev 的三个正实底数是 \((\gamma/a_0,\epsilon,\beta)\)，整数指数是 \((1,n,-\ell)\)，所以 \(B_{\mathrm{exp}}=\max(1,n,\ell)<30\ell\)。修正高度可分别取 \(100(1+\log(mU)),6,40\)。第一项使用 \(\gamma\) 是代数整数、\(|\gamma'|=|L|/\gamma\)，其余两项使用范数为一。所用实数版乘积下界只要求乘积减一非零。代入 \(D=4\)、三项，得到
\[
\ell\log\beta-\log(10^9mU)
 <3\cdot10^{17}(1+\log(mU))(6+\log\ell),
\]
与反设矛盾。这个推导认证的是较小翻转块的下界。 [Bugeaud–Mignotte–Siksek，定理 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

### A genuine norm-13 block on the protected orbit

On \(k=K+6513005139480Tj\), take \(w=2552059\) and \(u=397\cdot1276000w\). Here \(3+2i\) divides \(x+iw\), and \(N\equiv91\bmod169\), so this is a full norm-\(13\) block. The chart passes the four local tests at \(2,5,11,29\) and also passes the previous \(131\) test, with \(F\equiv84=52^2\bmod131\). The new bound excludes the orientation flipping this block alone, as well as its complementary orientation. Other mixed orientations of this \(D\) remain undecided.

I checked the frozen phase, inherited \(e73\), and all 47 negative blocks. The finite exact Pell control at half-index \(6\) has the same full norm-\(13\) block and local passes, and its \(F\) is nonsquare by direct integer arithmetic. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B check.py` beside the bundled immutable orbit verifier.

This closes small flipped blocks at native heights. It does not close all orientations of the protected chart, and no tenth integer-coordinate positive was found.
