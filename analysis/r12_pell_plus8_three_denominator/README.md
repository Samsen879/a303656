# Bound cross-norm witness denominators by the set {1,3,5}

对原 \(+8\) 余因子得到了一个**只需三个分母的精确交叉范数判据**。分母 1 确实不够，有同一范数直线上的严格反控。原保护进程上的 \(+8\) 仍未判定。

令 \(F=\mathbb Q(\sqrt{41})\)、\(L=F(i)\)，沿用原整数
\[
\alpha=A+B\sqrt{41},\qquad A=122+533j,\quad B=19+83j,\qquad
W=N_{F/\mathbb Q}(\alpha)=\frac{t+8}{328}.
\]
在原保护进程上，有如下等价：
\[
\boxed{
W\text{ 是两个整数平方之和}
\iff
\exists\,d\in\{1,3,5\},\ U,V\in\mathcal O_F:
\quad U^2+V^2=d^2\alpha .
}
\]
同一个 \(W\) 贯穿两边。若有右侧证书，先取 \((U+iV)/d\) 到 \(\mathbb Q(i)\) 的相对范数，再用高斯 gcd，即可恢复 \(W\) 的整数坐标，无需分解 \(W\)。

### 局部条件与分母界

原保护条件给出 \(W\equiv1\bmod8\)，而 \(W=1640j^2+738j+83\)，故 \(j\equiv3\bmod4\)。在 \(F\) 的两个 2 进分量上，\(\sqrt{41}\equiv\pm1\bmod4\)，代入得 \(\alpha\equiv1\bmod4\)，所以两处分量都是 \(\mathbb Z_2[i]\) 的单位范数。两个实嵌入也都为正。

在奇素数处，前一轮已证每个 \(p\mid W\) 都在 \(F\) 分裂。又因 \(\gcd(A,B)=1\)，\(p\) 的全部赋值只落在 \(\alpha\) 的一个取向上。若 \(p\equiv3\bmod4\)，这个取向在 \(L/F\) 中不分裂，局部范数条件恰好是 \(v_p(W)\) 为偶数。其余奇素数没有新增条件。因此 \(W\) 是高斯范数时，循环扩张 \(L/F\) 的 Hasse 范数定理给出 \(z\in L\) 满足 \(N_{L/F}(z)=\alpha\)。[Hasse 范数定理的精确陈述](https://doi.org/10.1112/blms.12978)

分母缩减可在理想层完成。取处理想 \(\mathfrak A\) 满足 \(\mathfrak A\bar{\mathfrak A}=(\alpha)\)，其中横线表示 \(i\mapsto-i\)。将 \(\mathfrak A/(z)\) 写成 \(\mathfrak B/\bar{\mathfrak B}\)。在 \(\mathfrak B\) 的逆理想类中取 Minkowski 代表 \(\mathfrak J\)。由 \(|\Delta_L|=26896\)，可取
\[
N\mathfrak J\le246/\pi^2<25.
\]
若 \(\mathfrak B\mathfrak J=(\beta)\)，用 \(\beta/\bar\beta\) 乘 \(z\)，相对范数保持为 \(\alpha\)，而其主理想变为 \(\mathfrak A\mathfrak J/\bar{\mathfrak J}\)。

范数小于 25 的 \(\mathfrak J\) 只能涉及 2、3、5 上的素理想。理由是奇素数的剩余次数为 1 或 2，而小于 25 的完全分裂奇素数只有 5。2 上的素理想被复共轭固定，在商中抵消；3 上的素理想范数为 9，5 上的为 5，故两者不能同时出现，也不能各自重复。于是只需分别乘 1、3 或 5 清分母。这里 \(\mathcal O_L=\mathcal O_F[i]\)，可由判别式 \(41,-4\) 互素得到。

反向恢复时，若得到高斯有理数 \((a+ib)/q\) 的范数为 \(W\)，先约掉 \(\gcd(a,b,q)\)。对剩下的 \(p\mid q\)，\(p\) 必为高斯分裂素数，且只有一个取向整除 \(a+ib\)。因此 \(\gcd_{\mathbb Z[i]}(a+ib,q^2)\) 的范数恰为 \(q^2\)。除以这个 gcd 即得整数坐标。

### 严格反控与复验

在同一范数直线上取 \(j=11\)，有 \(W=206641=345^2+296^2\)。取 \(d=3\) 可以提升，但 \(d=1\) 不行。若 \(U=(x+y\sqrt{41})/2,\ V=(z+w\sqrt{41})/2\)，令 \(H=y^2+w^2\)，则 \(d=1\) 必须满足
\[
(xw-zy)^2=4AH-41H^2-4B^2,\qquad 0\le H\le583.
\]
整个区间无平方命中。这个反控位于范数直线上，既有处处局部整数范数，也有全局有理范数，却没有全局整数环范数。它不是受保护 Pell 点。



Replay: `python3 -I -S -B verify.py`.
