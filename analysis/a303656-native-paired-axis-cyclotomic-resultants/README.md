# Exact paired-axis cyclotomic resultants and a verified factor support floor

**得到了完整的双轴小阶结果式判据。** 对原生 \(k=0\)，若两轴的阶共同整除 \(7,9,13,17,19,25,31\) 中任一个数，则在所述范围内，该素数不能整除任一早余量。判据在同一原生家族中确实能找回 \(751\)，而且精确复验区分了奇赋值和偶赋值。**原生 \(k=0\) 的两个早余量仍未判定。**

### 双轴结果式

保持原标签 \((H,h_1,h_2)\)，令 \(F=n-H\)、\(X=3^U\)、\(Y=5^U\)，以及 \(e=C/U,\ j=K/U,\ w=W/U\)。两个未归一化的早余量严格等于
\[
\begin{aligned}
f_1(X,Y)&=F+X^e+Y^e-X^{j+1}-Y,\\
f_2(X,Y)&=F+X^e+Y^e-X^j-Y^{w+1}.
\end{aligned}
\]
在 \(p\nmid15G\) 时，这两个式子与归一化余量 \(R_i=(n-h_i)/G\) 有相同的 \(p\)-赋值。

给定素数幂 \(m=\ell^b\)。若模 \(p\) 的两个阶都整除 \(m\)，设最大阶为 \(d=\ell^a>1\)。其中一个轴生成这两个轴所在的子群。交换两轴若有必要，即可写成
\[
X=t,\quad Y=t^r,\qquad \operatorname{ord}_p(t)=d,\quad 0\le r<d .
\]
于是 \(p\mid R_i\) 迫使
\[
p\mid \operatorname{Res}_t\!\left(\Phi_d(t), f_i(t,t^r)\right).
\]
交换两轴的分支同理。反过来，在结果式整数上再检查字面相位 \(\Phi_d(t)=0\)、另一轴等于 \(t^r\)、以及 \(f_i=0\)，得到该分支的**精确素数支持**，范围为 \(p\nmid15G\ell\)。当 \(p=\ell\) 时，两轴阶若都整除 \(m\) 就只能都为 1。两轴阶均为 1 时，两个式子都退成 \(F\)。原生 \(F=GD\cdot5\cdot13\cdot17\cdot29\)，所以这一分支也没有 \(p\nmid15G\) 的惰性因子。

结果式可用乘法矩阵的整数行列式计算。所有幂先模 \(d\) 降阶，对于任一个分支，结果式的绝对值至多 \((F+4)^{\varphi(d)}\)。原生 \(F\) 只有 123 位。对上述七个时钟，**所有非平凡分支的字面相位 gcd 都等于 1**。

### 真正命中的原生分支

在 \(d=5\)、两轴相等的分支，原指数满足 \(e\equiv2,\ j\equiv w\equiv1\bmod5\)。两个早余量折叠为同一个 \(t^2-t+F\)，所以共用一个四次结果式：
\[
\operatorname{Res}_t(\Phi_5(t),t^2-t+F)=F^4-5F+5.
\]
模 \(751\) 的两个实际轴都等于 80，且阶恰为 5。用原来保持六处读数和普通高度的 \(\mu_k=(2+Lk)^2+179^2\) 比较：

| 真实目标参数 \(k\) | 该分支字面 gcd | \((v_{751}(R_1),v_{751}(R_2))\) |
|---:|---:|---:|
| 0 | 1 | \((0,0)\) |
| 2741 | 751 | \((1,1)\) |
| 32781 | 751 | \((2,1)\) |

所以 \(k=2741\) 的两个早余量均被严格否决，而 \(k=32781\) 上的同一个因子只否决第二条。结果式负责找因子，奇偶赋值负责判范数。

还有一条适用范围上的限制。**奇素数处不能用单位的非平方字符单独否决两平方。** 在惯性素数处，有限域范数覆盖全部非零元素，再由至少一个坐标的导数为单位逐层提升。真正的惯性障碍是余量的奇赋值。原生两个余量还满足 \((R_1,R_2)\equiv(20,9)\bmod64\)，去掉各自的 2 幂后奇部均为 \(1\bmod4\)，故也通过 2 进范数门。

### 独立复验

以下代码只用标准库，不展开原始高幂。归一化赋值只在最后用实际标签和模 \(751^3\) 读取。


The separately replayed `scan.py` certifies zero new factors among 663,350 primes from 10,001 through 10,000,000. `#1467` certifies the earlier interval and known factors. After removing 7540 from R1 and 13 from R2, the two quadratic squareclasses are independent, detected by character pairs (-,+) at 7 and (+,-) at 13. Each large remainder has an odd prime valuation above ten million; orientations and inertness remain unknown. Run `python -I -B verify.py` and `python -I -B scan.py`.
