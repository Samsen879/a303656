# H91 residual torus: geometric edge-square criterion and a conditional three-position bound

Three original normalized values are treated jointly. The edge-pair test is necessary but not sufficient; the checker keeps the explicit countercontrol and does not assign the original (7,44) value. The numerical density conclusion is conditional on supplying a residual prime in the stated size range, and no such prime has been identified. Retains the literal Hensel center and original torus step. Antecedent #2543.

**字面 \((7,44)\) 的模 \(R\) 平方判定仍是 UNKNOWN。** 一次由原平方类选定的群阶测试没有分出 \(R\)。新结果覆盖原粗格的每一行：它精确判定任意有限边积何时在几何函数域中成为平方，并给出三个连续原端点同时为模 \(p\) 平方的计数上界。证明只需五个二次结果式和一次模幂 gcd。

### 整个粗格的平方类判据

保留 \(D=250\)、原 Hensel 中心 \(r\)、\(F(a,b)=b^4f(a/b)\) 和原指数。模 \(R\) 写
\[
f(x)=(x-r)^2(Ax^2+Bx+C),\qquad
V(X)=\frac{L_+X+l+L_-X^{-1}}{D},
\]
其中 \(L_\pm=DA+C\pm B\sqrt D\)、\(l=2(DA-C)\)，且
\[
X=((\gamma/31)^j\beta^n)^2,\qquad
4F(a,b)=(a-rb)^2\,31^{2j}V(X).
\]
令 \(H=\beta^{100000}\)。原粗格的行步进是 \(X\mapsto HX\)。同时固定原来的 \(3,13\) 两处时，用 \(H^3\)。

对每个 \(p\mid R\)，在几何坐标中令 \(z_1,z_2\) 为 \(P(X)=L_+X^2+lX+L_-\) 的两根。核验表明它们不同且非零。将有限边积的偶重端点消去，记余下的不同乘法地址为 \(I\)。则
\[
\prod_{g\in I}V(gX)\text{ 是 }\overline{\mathbf F}_p(X)\text{ 中的平方}
\quad\Longleftrightarrow\quad
|I|\text{ 为偶数且 }(z_2/z_1)I=I.
\]
理由是有限零点分别落在 \(z_1I^{-1}\) 和 \(z_2I^{-1}\)。每个集合内部无重数，故有限零点全为偶重恰等价于两集合相同。另两个极点 \(0,\infty\) 各贡献 \(|I|\) 的极点阶。这也适用于同时使用两条指数轴的有限地址集。

复验给出 \(H^3\) 在每个 \(p\mid R\) 的阶都大于 \(65536\)，所以 \(H\) 同样如此。在任一行内，若非空边界的步数都在 \([0,32768]\)，它就不可能由非平凡平移稳定：任何非平凡平移轨道的最大循环间距至多为半周，而该区间补弧严格大于半周。因此，若边界有 \(m\) 个点，分子、分母次数至多为 \(d\) 的任一有理开根公式，在整行上至多能匹配 \(2d+2m\) 个定义良好的位置。清分母后得到次数至多 \(2d+2m\) 的非零多项式。半周的严格界有反控：在 \(\mathbf F_{17}\)，取 \(H=2\)、\(V=X-X^{-1}\) 和地址 \(\{0,4\}\)，则 \(V(X)V(-X)=(4V(X))^2\)。

### 三个连续端点的计数上界

对 \(k=1,2,3,6,9\)，核验均得到
\[
\gcd\!\left(R,N\!\left(\operatorname{Res}_X(P(X),P(H^kX))\right)\right)=1.
\]
因此，在步长 \(H\) 或 \(H^3\) 下，三个连续 \(V\) 有六个不同的有限分支点。记步进的模 \(p\) 阶为 \(o\)，令 \(J=(p-(D/p))/o\)。将整行写作 \(X=X_jT^J\)，其中 \(T\) 遍历模 \(p\) 范数一群。两条边积 \(V_0V_1,V_1V_2\) 的开根覆盖是几何连通的四重覆盖，有 \(6J\) 个分支点，每处惯性阶为 2，故亏格为 \(6J-3\)。

两个边积均为非零平方时，一个轨道位置贡献 \(4J\) 个有理点。另有至多九个位置需要单列，即三个端点各自的一个节点和两个 \(V\) 零点。因此，**三个原 \(F\) 值同时为模 \(p\) 平方**的位置数至多为
\[
9+\frac{p+1+2(6J-3)\sqrt p}{4J}.
\]
特别地，**若** \(R\) 有一个 \(p\le 2^{26}\) 的素因子，每行满足三端同时平方的比例严格小于 \(313/500\)。目前没有取到这样的因子。这个计数使用 [Weil 的有限域曲线点数界](https://www.bibliotheque.nat.tn/BNT/doc/SYRACUSE/285454/sur-les-courbes-algebriques-et-les-varietes-qui-s-en-deduisent?_lg=fr-FR)。

边积只是必要条件。真反控在 \(\mathbf F_{101}\)：取 \(H=4,\ V=X-3+2/X\)，指数 \(18\) 起的三值 \(31,96,5\) 全是平方。指数 \(4\) 起的三值 \(66,40,35\) 全非平方，却同样通过两条边积。该轨道有 50 个位置，其中 13 个通过两条边积。

### 字面 \((7,44)\) 的定向测试

令 \(V_0=V(X_{7,44})\)、\(d=1-V_0\)，两者都是模 \(R\) 单位。取 \(s_0^2=d\)。在模 \(R\) 的二次代数中，
\[
u=\frac{1+s_0}{1-s_0}
\]
是范数一元素。\(V_0\) 有标量平方根，当且仅当 \(u\) 有范数一平方根。两个方向的解码分别是 \(a\mapsto(1+s_0)/a\) 和 \(U\mapsto(1+s_0)/U\)，后者由共轭固定。

只测试了 \(E=\operatorname{lcm}(1,\ldots,100000)\) 及 \(E\ell\)，其中 \(\ell\) 是 \(100000<\ell\le2000000\) 的素数。两层的实分量减一之积与 \(R\) 的 gcd 都是 1，第二层有 **139341** 项。这精确排除了相应群阶形状，未取得子因子或平方根。字面 \(V_0\) 的 Jacobi 仍为 \(+1\)。模 65 的反控同时给出 Jacobi \(+1\) 的真平方 4 和非平方 2。

原 \(2,3,5,7,13,31,59,103\) 局部门保留。完整复验重新检查了粗格的 2 进余数和原 5 进深度控制，也独立重跑了 **9 正、47 负及 \(e=73\)**。孤立有理 \(w_1\) 仍开放。


Run `python3 -I -B check.py` to reproduce the five literal resultant gcds, order lower bound, and negative result of the specific splitting attempt.
