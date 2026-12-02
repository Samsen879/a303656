# Reduce the protected +8 norm lift to two denominators and two ellipses

**三分母可以严格缩成 \(\{1,3\}\)**。对原保护进程上的同一个 \(W=(t+8)/328\)，这给出两条有限二元椭圆，再加一个精确的高斯除数提升条件。尚未找到受保护指数上的命中，\( +8 \) 状态仍为未知。

### 去掉分母 5 的全局关系

沿用 \(\theta=\sqrt{41}\)、\(F=\mathbb Q(\theta)\)、\(L=F(i)\) 及 \(\alpha=A+B\theta\)。关键整数是
\[
\lambda=\frac{7+\theta+i(5+\theta)}2\in\mathcal O_L,\qquad
N_{L/F}(\lambda)=39+6\theta,\qquad
N_{L/\mathbb Q}(\lambda)=45.
\]
因此 \((\lambda)=\mathfrak p_5\mathfrak q_3\)，其中两个素理想的范数分别为 5 和 9。5 在 \(L/\mathbb Q\) 完全分裂，取 \(\lambda\) 的四个共轭就覆盖 5 上的每一种取向。3 在 \(F\) 惰性、在 \(L/F\) 分裂，因此 \((3)=\mathfrak q_3\bar{\mathfrak q}_3\)。这给出
\[
[\mathfrak p_5]=[\bar{\mathfrak q}_3].
\]

上一轮的 Minkowski 分母证明中，范数小于 25 的代表若含 5 上的素理想，就只能含一个，且不能同时含 3 上的素理想。用上面的类关系把该因子换成 3 上的代表即可。2 上的因子仍在 \(\mathfrak J/\bar{\mathfrak J}\) 中抵消。所以在**原 \(W\)** 上，
\[
W\text{ 是两个整数平方之和}
\iff
\exists\,d\in\{1,3\},\quad U,V\in\mathcal O_F,\quad U^2+V^2=d^2\alpha.
\]
而且此时取 \((U+iV)/d\) 到 \(\mathbb Q(i)\) 的相对范数，直接得到高斯整数坐标。所得高斯有理数的分母只能含 2、3，而整数范数禁止约分后的分母含这两个素数。

### 原目标的有限椭圆接口

写 \(U=(x+y\theta)/2,\ V=(z+w\theta)/2\)。整数环奇偶性推出 \(H=y^2+w^2\) 和 \(zy-xw\) 均为偶数。取 \(h=H/2,\ l=(zy-xw)/2\)，得到
\[
\boxed{X^2+41l^2=d^4 W,\qquad X=41h-d^2A.}
\]
原范数直线恒有 \(A\equiv-1\bmod41\)、\(W\equiv2\bmod3\)。故可直接限制 \(X\equiv d^2\bmod41\)，并在 \(d=1\) 支再要求 \(3\mid X\)。

椭圆点的提升也有充要条件。由 \(X\) 恢复 \(H=2(X+d^2A)/41>0\)，令 \(F_g=2d^2B+2il\)。只需存在高斯除数 \(G\mid F_g\)，使
\[
N(G)=H,\qquad F_g/G\equiv\bar G\pmod2.
\]
若命中，直接取 \(x+iz=F_g/G,\ y+iw=\bar G\)，即可复原四个整数。该接口把原四坐标问题降为**两个二元椭圆及一个取向条件**。两支的 \(h\) 区间总共至多含 \((56/123)\sqrt W+2\) 个候选，已计入 \(d=1\) 支的模 3 压缩。

还有一个可复用的格子入口。若能提供平方内容 \(g\) 以及 \(\rho^2\equiv-41\bmod N\)，其中 \(N=d^4W/g^2\)，则在格
\[
\{(u,v):u\equiv\rho v\bmod N\}
\]
上按 \(u^2+41v^2\) 做二维 Gauss 约化。非零范数都是 \(N\) 的倍数，故范数恰为 \(N\) 的点若存在，必是最短向量，至多六个。每个本原椭圆点除去平方内容后都产生这样一个根。**当前缺口是原余因子的平方内容和负根。** Pell 数据公开的是 \(+41\) 的根 \(AB^{-1}\bmod W\)，仅凭它不能提供上述格根。区间界和格子入口都还没有完成原字面 \(W\) 的判定。

### 原指数短复验

下面复验的是原保护首指数上的 \(j,A,B,W\) 余数，以及去掉分母 5 的范数 45 整数。未用其他 \(j\) 替代原目标。使用同一份 `verify47.py`。



Replay: `python3 -I -S -B verify.py`. An abstract finite interface is not a practical enumeration at the protected Pell heights.
