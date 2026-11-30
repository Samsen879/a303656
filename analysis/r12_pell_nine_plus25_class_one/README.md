# Give a denominator-free class-number-one norm criterion for the original Pell +25

替代曲线的 \(+8\) 仍未判定。两分母接口把问题缩到了两个椭圆，但原 Pell 数据只给出 \(+41\) 的模根。尚未得到可用的平方内容、\(-41\) 根或奇赋值否决。我转查了 **#213 原九正曲线的 \(+25\)**，得到一个适用于原保护进程的**无分母整数范数判据**。[原 #213](https://github.com/Samsen879/a303656/pull/213)

### 原 \(+25\) 的无分母判据

沿用 #213 的实际 \(Z=2yw\)，令
\[
C=\frac{t+25}{5}=100Z^4+36Z^2+5,\qquad
\theta=\sqrt{-11},\quad \omega=\frac{1+\theta}{2}.
\]
在 \(F=\mathbb Q(\theta)\) 中取
\[
\alpha=(-2-4Z^2)+(1+6Z^2)\omega
      =\frac{-(3+2Z^2)+(1+6Z^2)\theta}{2}.
\]
则 \(N_{F/\mathbb Q}(\alpha)=C\)。两半整数坐标的奇数分子互素，因为 \(3(3+2Z^2)-(1+6Z^2)=8\)。原进程上又有 \(11\mid Z\)，因此 \(11\nmid C\)。于是 \(C\) 的每个素因子都在 \(F\) 分裂，且只整除 \(\alpha\) 的一个取向。

设 \(L=F(i)\)。对原保护进程的每一个指数，
\[
\boxed{t+25\text{ 是两个整数平方之和}
\iff \exists\,U,V\in\mathbb Z[\omega]\ :\ U^2+V^2=\alpha.}
\]
右侧命中后，取 \(U+iV\) 到 \(\mathbb Q(i)\) 的相对范数，直接取得 \(C\) 的高斯整数坐标。再乘 \(2+i\)，即得同一个 \(t+25\) 的整数坐标。

证明的关键是 **\(L\) 的普通类数为 1**。其判别式绝对值为 \(44^2\)，Minkowski 界为 \(66/\pi^2<7\)。2 在 \(F\) 惰性，在 \(L/F\) 分歧，其唯一素理想由 \(1+i\) 生成，范数为 4。3 在 \(\mathbb Q(i)\) 惰性，因此没有范数 3 的素理想。5 完全分裂，而且
\[
N_{L/F}(\omega+i)=\omega^2+1=\omega-2,\qquad
N_{F/\mathbb Q}(\omega-2)=5 .
\]
所以 5 上的四个素理想也都是主理想，覆盖了 Minkowski 界内的所有候选。

若 \(C\) 是高斯范数，奇素数处的相对范数条件由上述本原分裂和偶赋值保证。在 2 处，原 \(4\mid Z\) 给出 \(\alpha/(\omega-2)\equiv1\bmod16\)，故该比值为局部平方，而 \(\omega-2\) 已有显式相对范数。循环扩张 \(L/F\) 的 Hasse 范数定理先给出域中的解。随后把其主理想改为满足 \(\mathfrak A\bar{\mathfrak A}=(\alpha)\) 的整理想。两者之比形如 \(\mathfrak B/\bar{\mathfrak B}\)，类数 1 使 \(\mathfrak B=(b)\)，故乘 \(b/\bar b\) 即可清除分母并保持相对范数。[Hasse 范数定理的陈述](https://doi.org/10.1112/blms.12978)

这也给出有限坐标范围。用相对范数一单位 \(10+3\sqrt{11}\) 平衡两个复绝对值后，写 \(U=(x+y\theta)/2,\ V=(z+w\theta)/2\)，可取 \(y^2+w^2\le(40/11)\sqrt C\)。这个范围仍很大，目前没有受保护指数命中。

### 原指数复验

使用 #213 的原 `verify_nine.py`，先重跑九正及全部 47 负门。以下全程只做模运算。



Replay: `python3 -I -S -B verify.py`.
