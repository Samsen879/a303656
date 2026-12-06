# An unconditional rational point in the six-marked original Gram locus

**找到了无条件的全局入口。** 我构造了一组新的有理首列和一个显式边界有理点，保留原 \(H,h_1,h_2\) 与六处标记。由此可以应用无条件弱逼近，得到**同一个满足六处标记的仿射有理 Gram 点**。边界点的坐标由下列算式精确定义，无需展开巨幂。仿射点目前是存在性结论，整数坐标和高度界仍未取得。

### 显式边界点

记原两轴幂差为 \(d_i,e_i\)，并令 \(s=d_2-d_1>0\)。取下方复验中的三个辅助有理向量 \(B,w,z\)，置 \(W=\|B\|^2\)。用 Cramer 解出 \(A\)：
\[
2w\cdot A=-d_1W-\|w\|^2,\qquad
2z\cdot A=sW-\|z\|^2.
\]
于是三个实际范数
\[
P_0=\|A\|^2,\qquad M=\|A+w\|^2=P_0-d_1W,\qquad
N=\|A+z\|^2=P_0+sW
\]
已由两条线性方程同时给出。令
\[
L=-P_0^2+2d_1WP_0+d_1sW^2,\qquad
F=\frac{L^2}{4WP_0MN},
\]
\[
\rho_1=1-\frac{2d_1WN}{L},\qquad
\rho_2=1-\frac{2d_2WP_0}{L}.
\]
由 \(-L+d_1WN=P_0M\) 和 \(-L+d_2WP_0=MN\)，逐项平方即得
\[
\rho_i^2=1+\frac{d_i}{F}.
\]

把二维向量视为高斯有理数，取
\[
a=\frac{L}{2B\,A(A+w)(A+z)}.
\]
那么 \(\|a\|^2=F\)。新首列可选为 \(a,-\rho_1a,\rho_2 ia\)，三者不共线，范数依次为 \(F,F+d_1,F+d_2\)。原 Gram 曲面
\[
S_i^2=Fd_iX^2+F(F+d_i)Y^2+(F+d_i)e_iZ^2
\]
因此有精确有理点
\[
\boxed{[X:Y:Z:S_1:S_2]=[0:1:0:F\rho_1:F\rho_2].}
\]
这一步只用有理运算，未使用 Sha 有限性。 [原两轴 Gram 模型](https://github.com/Samsen879/a303656/pull/688/files)

### 六处标记如何回到同一仿射点

新 \(F\) 在 \(2,3,103,127,131,151\) 依次接近
\[
1/2,\quad 9,\quad 2,\quad 2,\quad 1,\quad 3.
\]
用复验中的 \((\lambda,r)\) 检查仿射局部点，锚余量仍为 \(128\bmod512\)、\(198\bmod243\)，故原两头仍是 \(n\equiv2\bmod8\)、\(n\equiv1\bmod9\)。四条 reserve 的锚读数仍为 \(0,127^2,0,0\bmod p^3\)，两早标签除以 \(p^2\) 后仍为 \((85,40),(1,122),(15,70),(30,36)\)。六处的两个行列式都是真局部平方。

新曲面的五个退化参数有理且互异。五个秩四判别式在 \(2\) 处的「赋值、奇单位模 \(8\)」依次为
\[
(8,7),(8,3),(16,1),(19,1),(7,5).
\]
它们在 \(\mathbb Q_2^\times/\mathbb Q_2^{\times2}\) 两两不同。由于五个退化参数全有理，非平凡 Brauer 类所需的平方判别式对不存在，故 \(\operatorname{Br}S=\operatorname{Br}_0S\)。 [Várilly-Alvarado–Viray，定理 3.4](https://arxiv.org/pdf/1210.0920)

现在已有边界有理点，Salberger–Skorobogatov 的弱逼近定理可直接应用。取六个仿射标记开集，再加上实处要求 \(Z\ne0,\ Y\ne0\)，即可得到同一个有理点。把它归一到 \(Z=1\)，令 \(\gamma=FX,\ S_0=FY\)。若第 \(i\) 条首列为 \(a_i\)，第二列就是
\[
\frac{\gamma a_i+S_i\,i a_i}{\|a_i\|^2}.
\]
这完成的是**无条件的同点有理 Gram 存在性**。仍未给出定标整数表示：简单乘分母会改动原生幂差。 [Salberger–Skorobogatov，定理 0.1](https://doi.org/10.1215/S0012-7094-91-06322-2)

### 内联复验

代码中的常数定义上面的精确边界点。程序只展开模幂余数，并核验 Cramer 精度、六处读数及 Brauer 首位。

Run `python3 replay.py`.

The new first columns differ from #728. The boundary point is explicit. The affine rational point is an unconditional existence result via weak approximation, not an exhibited coordinate, effective height bound, or original-scale integer representation.
