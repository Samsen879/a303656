**从原指数构造出了一对相反平方类的范数一元素。** 它们能在不同平方深度同时命中时给出真正的高斯分裂种子。字面 \(C\) 上没有命中，但端点计算给出了一条逐素因子的约束，适用于每个可能的惯性因子，强于聚合 Jacobi 符号。**原 \(C\) 仍为 UNKNOWN。**

### 联合 Frobenius 与高斯种子

令 \(t=5^{10},\ S=5^{35},\ d=1-S^2\)。原关系 \(G(t)\equiv0\pmod C\) 给出
\[
d\,t^{20}\equiv A\pmod C.
\]
所以对每个 \(p\mid C\)，\(\left(\frac d p\right)=\left(\frac A p\right)\)，而原 \(F\) 的 Frobenius 符号为 \(\left(\frac{-A}{p}\right)\)。这两个二次字符之比就是高斯分裂字符。

在平方类 \(d,-d\) 的两个二次代数中，原指数给出显式范数一元素
\[
w_+=\frac{1+\sqrt d}{S},\qquad w_-=S+\sqrt{-d}.
\]
若某两次幂分别为 \(x_++y_+\sqrt d\) 和 \(x_-+y_-\sqrt{-d}\)，且同一个 \(p\mid C\) 上 \(x_+=x_-=0\)，则
\[
d y_+^2=-1,\qquad d y_-^2=1,\qquad
(y_+/y_-)^2=-1\pmod p.
\]
故两条链可在**不同深度**命中，仍能从 \((y_+,y_-)\) 恢复分裂取向。此时 \(p\equiv1\pmod4\)，且 \(d\) 在 \(p\) 处为平方。后一条件来自范数一群的阶：若 \(p\equiv1\pmod4\) 且 \(d\) 非平方，群阶 \(p+1\) 不被 \(4\) 整除，不能出现零迹元素。

字面 \(\nu_2(C-1)=6\)。取 \(m=(C-1)/64\)，在两条 \(m2^j\) 链的六层上，实部与 \(C\) 的 gcd 全部为 \(1\)。独立正控 \(n=17\cdot97\) 使用同一个 \(S\)，在两条链的第 1、2 层联合析出 \(17\) 并得到根 \(13\bmod17\)。

### 对字面惯性因子的逐素数约束

两条链在指数 \(C-1,C+1\) 处的**虚系数**与 \(C\) 的 gcd 也全为 \(1\)。因此对每个 \(p\mid C\)，两个范数一元素的阶都不整除 \(C-1\) 或 \(C+1\)。

特别地，若 \(p\equiv3\pmod4\)，则 \(d,-d\) 的字符相反，两群的阶分别为 \(p-1,p+1\)，顺序可能交换。令 \(h=C/p^{v_p(C)}\)，便得到字面必要条件
\[
\boxed{\quad h\not\equiv\pm1\pmod{p-1},\qquad
h\not\equiv\pm1\pmod{p+1}.\quad}
\]
这是对**每个**可能惯性因子的限制，包括奇赋值惯性因子。它不依赖把各素数的字符相乘，也不确定实际惯性因子的个数。

See `verify.py`.

复验通过。两条字面链都已按指定指数完整验收，未得到原 \(C\) 的分裂块、奇赋值惯性因子或整数两平方坐标。

Root independently replayed both six-level chains, all four end gcds, and the literal mixed-depth positive control. The endpoint complement restrictions are necessary for each inert prime divisor, not an existence or parity decision for those divisors.
