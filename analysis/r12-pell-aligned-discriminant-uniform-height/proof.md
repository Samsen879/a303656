**排除了一整类通过模 3 的非分裂修正。** 若二次型判别量满足 \(-\det F=10d^2>0\)，则任何整数命中都必须满足
\[
U<2\cdot10^6\|C\|_F^{27}.
\]
因此原冻结轨道上，所有满足这一判别量条件、\(\det C\ne0\)、\(\|C\|_F\le10^{30}\) 的修正矩阵都失败，即使 \(C\) 随冻结指数和 79 进深度改变。这一障碍使用原 Pell 方程和整数范数下界，不依赖扩充素数筛。

### 跨深度的整数范数障碍

保留原参数 \(A=1+30U^2\)、\(Y^2=1+2250U^2\)。在 \(v_{79}(A)=2h\) 时，置 \(q=79^h,\ a=A/q^2\)。沿用 [#682 的秩二设置](https://github.com/Samsen879/a303656/pull/682/files)，整数命中要求
\[
z^{\mathsf T}z=a,\qquad z^{\mathsf T}Fz=-4,\qquad
F=q(P^{\mathsf T}C+C^{\mathsf T}P)+C^{\mathsf T}C,
\quad P=\begin{pmatrix}1&-2\\2&1\end{pmatrix}.
\]

先由 \(F\equiv C^{\mathsf T}C\bmod q\) 得
\[
10d^2+(\det C)^2\equiv0\bmod q.
\]
因为 \(-10\) 模 79 是非剩余，\(q\mid(\det C)^2\)，故 \(q\le\|C\|_F^4/4\)。这一步给出独立于冻结指数的深度上限。

再令 \(J=\det(z,Fz)\)、\(T=\operatorname{tr}F\)。Cayley–Hamilton 恒等式给出
\[
J^2=10d^2a^2-4Ta-16.
\]
设 \(V=q^2|J|\)、\(W=2dYU\)，两者都是整数。代入完整 Pell 方程后，四次项精确相消：
\[
V^2-W^2=L U^2+K,\qquad
L=596d^2-120Tq^2,\quad K=10d^2-4Tq^2-16q^4.
\]
写 \(n=V-W\)。由 \(V+W\ge W>90dU^2\)，可取
\[
|n|\le N_0:=\left\lfloor\frac{|L|+|K|}{90d}\right\rfloor .
\]
再用 \(Y-15\sqrt{10}U=1/(Y+15\sqrt{10}U)\)，得到
\[
|L-60d\sqrt{10}\,n|\,U^2\le |K|+n^2+d|n|.
\]
当 \((L,n)\ne(0,0)\) 时，乘以共轭后得到非零整数 \(L^2-36000d^2n^2\)。而 \(L=n=0\) 会要求 \(K=0\)，与 \(K=-148d^2/15-16q^4<0\) 矛盾。因此
\[
\boxed{U^2\le (|K|+N_0^2+dN_0)(|L|+190dN_0)}.
\]
这是可直接核验的逐矩阵上界。用 \(q\le\|C\|_F^4/4\) 和 \(\|F\|_F\le2\|C\|_F^5\) 代入，便得到开头的统一界。原冻结指数的初始指数已超过 1000，直接由正 Pell 递推得 \(U>10^{1000}\)。

### 原生局部对照

取真实冻结指数 \(k=47\)，其中 \(q=79\)。下列矩阵属于排除类：
\[
C=\begin{pmatrix}-18&-10\\-4&-11\end{pmatrix},\qquad
F=\begin{pmatrix}-3768&224\\224&1643\end{pmatrix},\qquad
-\det F=10\cdot790^2.
\]

| 模数 | 同时满足两式的 \((x,y)\) 初值 | Jacobian 行列式 |
|---:|---:|---:|
| 3 | \((0,1)\) | 1 |
| 31 | \((3,22)\) | 23 |
| 79 | \((19,68)\) | 25 |

三处的 Jacobian 都是单位，故都能提升到任意深度。但对此矩阵，上面的整数范数证书已给出 **\(U\le3680100725\)**，远低于原轨道的高度。

Run `python replay.py` for the exact frozen/local controls.
