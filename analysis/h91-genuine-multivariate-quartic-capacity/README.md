# Bound protected H91 positive shifts in a genuinely multivariate quartic template

This follows the one-variable bound [#1222](https://github.com/Samsen879/a303656/pull/1222) but assumes genuine multivariate dependence, not a polynomial in an affine linear form. It uses Stein's inequality in [Bodin, Dèbes and Najib](https://arxiv.org/pdf/0811.4029), introduction items (1)–(3), and the classical four-rational-squares progression obstruction as stated in [Knaf, Selder and Spindler](https://link.springer.com/article/10.1007/s00591-020-00279-z). The five-shift bound assumes integer centered constant and all native H91 negatives. It does not apply on an algebraic subvariety such as the actual Pell orbit.

**真正多变量的四次多项式铺排，若居中常数为整数，并要求保住 H91 的全部负门，则至多能给 5 个指定正偏移。** 这个结论容许奇次项，且坐标多项式可以有有理系数。居中常数允许为任意有理数时，我得到较弱的上界 14，尚不能判断这一类能否超过六项。没有新增原轨道的整数正项。

### 多变量分类

设 \(F\in\mathbb Q[x_1,\ldots,x_d]\) 的总次数为四，且在代数闭包上也不能写成一个仿射线性式的一元多项式。这里的两平方要求是在整个多项式环中成立的恒等式 \(F+a=U_a^2+V_a^2\)。

若 \(F\) 在代数闭包上不可复合，Stein 不等式给出至多三个可约平移纤维。每个两平方纤维都计入其中：两支高斯共轭因子均为二次，若整个纤维只有一个不同的不可约因子，它就是平方，反而使 \(F\) 可复合。 [Bodin–Dèbes–Najib，Stein 不等式](https://arxiv.org/pdf/0811.4029)

若有至少四个正偏移，则次数分解只能是二次复合二次。配方并归一化内层多项式的首项，可得
\[
F=A G^2+B,\qquad A,B\in\mathbb Q,\quad G\in\mathbb Q[\mathbf x],
\]
且 \(G\) 是不可复合的二次式。下降到 \(\mathbb Q\) 的理由是：使 \(F-B\) 成为平方的常数 \(B\) 唯一，否则两个平方之差是非零常数；\(G\) 的首项归一化后也唯一。

此时原多变量范数条件有一个精确化简：
\[
F+a\text{ 是有理多项式两平方}
\quad\Longleftrightarrow\quad
A\text{ 是有理两平方，且 } B+a=Aq^2\ \text{对某个 }q\in\mathbb Q.
\]
对于 \(B+a\ne0\)，写 \(F+a=A(G-r)(G+r)\)。不可复合的二次 \(G\) 至多有一个可约纤维，故这两片至少一片绝对不可约。它必须占满一个二次高斯因子。共轭因子只能占另一片，于是 \(r\in i\mathbb Q\)。首项给出 \(A\) 的两平方条件。反向用高斯范数乘法即可。\(B+a=0\) 直接由 \(AG^2\) 处理。

### H91 的容量与真反控

若 \(B\in\mathbb Z\)，将 \(A\) 的正平方类写成平方自由整数 \(d_0\)，则每个正偏移都满足 \(B+a=d_0j^2\)，其中 \(j\) 是整数。跨度 29 内若有六项，六个非负整数平方根的跨度强制 \(d_0=1\)，且根恰为 \(0,1,\ldots,5\)。所以六项偏移一定是
\[
q+\{0,1,4,9,16,25\},\qquad q=-B.
\]
在 H91 的 16 项中，只有 \(q=0,1,4\) 可行。但 \(q+36\) 分别是原要求为负的 \(36,37,40\)，而 \(F+q+36=(\sqrt A\,G)^2+6^2\)。在任何整数目标上，\(\sqrt A\,G\) 是平方为整数的有理数，因此本身为整数。这是真坐标冲突，给出 **至多五项**。 [H91 指定清单及负门 #184](https://github.com/Samsen879/a303656/pull/184/files)

若 \(B\) 只是有理数，仍可利用清单中互不重叠的四项等差组 \(\{1,5,9,13\}\)、\(\{2,10,18,26\}\)。每组至少缺一项，否则 \((B+a)/A\) 给出四个非恒定等差的有理平方。因此上界为 14。 [四个等差有理平方的障碍](https://link.springer.com/article/10.1007/s00591-020-00279-z)

一个真多变量控制是
\[
g=28224\bigl(857538+4259^2(x^2+y)\bigr),\qquad F=g^2.
\]
它在非负整数网格上保持 \(28224\mid F\) 和原 \(e=73\) 余数 \(2F+73\equiv4259\cdot4017\bmod4259^2\)。六项 \(F+j^2=g^2+j^2\) 都有整数坐标，但 \(F+36=g^2+6^2\) 精确破坏了另一负门。六正与 \(e=73\) 可以共存，缺口确实出在联合负门。

The complete [exact finite replay](verify.py) uses the frozen #213 verifier beside it.

实跑通过，并重放了旧 Pell 的九正和全部 47 负门。旧 \(1,13,16\) 正项依赖 Pell 曲线关系，正好标出本定理的边界：它覆盖独立多项式变量上的恒等式，也允许奇次项；受代数关系约束的参数空间仍是实质不同的路线。这里停止重复四次多项式容量搜索。未写 GitHub。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)
