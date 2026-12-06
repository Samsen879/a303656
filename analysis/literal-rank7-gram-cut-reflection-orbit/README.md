# The literal rank-seven Gram conic cut and full small reflection orbit

原 rank‑7 的 \(C\) **仍是 UNKNOWN**。本轮把 \(t^2=A\) 写成了固定 Gram 圆锥上的一条直线切割，并严格排除了同一小反射群的**整个整数轨道**。该群有无限多条词，但字面三平方见证的整数轨道恰有 **12 点**。其中任取四点、任意排序，切割余式都与 \(C\) 互素。这不是再试若干反射步数。

### 切割及其 CRT 条件

固定三个见证 \(v_1,v_2,v_3\)，假设两两内积 \(d_{ij}=v_i\cdot v_j\) 在模 \(C\) 下为单位。设第四点 \(V\) 位于 Gram 圆锥 \(V\cdot V=0\pmod C\)，且与前三点的内积也都是单位。上一轮的有向交比满足
\[
t^2=\frac{(v_1\cdot V)d_{23}}{d_{13}(v_2\cdot V)}\pmod C.
\]
故目标恰是直线切割
\[
\boxed{(d_{23}v_1-A d_{13}v_2)\cdot V=0\pmod C.}
\]

这个切割还可以直接参数化。取 \(a=v_1,\ b=v_2,\ c=a\times b,\ d=a\cdot b\)。在模 \(C\) 的基 \(a,b,c\) 中，圆锥点可写成
\[
P(r)=a+\frac d2r^2b+rc.
\]
若 \(v_3\) 的基坐标为 \((\alpha_3,\beta_3,\gamma_3)\)，令 \(r_3=\gamma_3/\alpha_3\)。由单位内积条件，\(r_3\) 是单位。第四点 \(P(r_3t)\) 的有向交比就是 \(t\)，并且它与三个锚点的内积都是单位，当且仅当 \(t\) 和 \(1-t\) 都是单位。

因此在每个 \(p^e\parallel C\) 上，这个**非奇异 CRT 图表**有解当且仅当 \(A\) 在模 \(p\) 下为平方。单位根可简单提升；即使一根为 \(1\bmod p\)，也可取另一根。对 #925 的 \(\rho^2\equiv-A\)，这等价于所有 \(p\mid C\) 都为 \(1\bmod4\)。这条图表比一般两平方判定强：它也排除存在偶次惰性因子的正例。构造模 \(C\) 的点还没有提供实际整数三平方见证。

### 整个小反射群的整数轨道

令 \(U=x-y,\ L=x+y,\ q=U+\sqrt{-2}\,z\)，并令
\[
\pi=1+\sqrt{-2},\qquad \lambda=\pi/\bar\pi.
\]
沿 \((1,-1,\pm1)\) 的两个反射分别作用为 \(\lambda^{\mp1}\bar q\)，交换 \(x,y\) 作用为 \(-\bar q\)。三者生成的群固定 \(L\)，每条词的作用必为
\[
q\longmapsto(-\lambda)^j q
\quad\text{或}\quad
q\longmapsto-(-\lambda)^j\bar q,\qquad j\in\mathbb Z.
\]

若 \(a=v_\pi(q),\,b=v_{\bar\pi}(q)\)，两个分支能回到整数坐标的指数范围**恰好**为 \([-a,b]\) 和 \([-b,a]\)。这是因为 \(\lambda\) 把两个赋值分别加一、减一，且分母只含 \(3\)。两赋值非负即保证 \(U,z\) 整数；\(U\equiv L\bmod2\) 在奇分母作用下保留。这也覆盖中途经过非整数点、最后回到整数的任意长词。

字面见证给 \((a,b)=(4,1)\)，两个分支的 12 个整数点互异。其全部 66 个点对内积在模 \(C\) 下都是单位。四点子集可按共同左乘反射群元素归并，因为共同正交变换保持内积。495 个四点子集归为 **155 类**。对每类的三个对边内积积 \(F_1,F_2,F_3\)，把六个有序切割余式 \(F_i-AF_j\) 相乘。最终乘积与 \(C\) 的 gcd 为 **1**。所以这 12 点的任意四点、任意次序，甚至在 \(C\) 的任一素因子上也没有命中切割。

**同群正反控。** \(n=65\) 从 \((2,5,6)\) 出发，同一群给四点 \((7,0,-4),(2,5,-6),(-1,8,0),(0,7,4)\)，有向交比 \(t=17\) 命中 \(A=29\)，并提升到完整 \(65^2\) 证书，恢复 \(65=8^2+1^2\)。\(n=161\) 从 \((1,4,12)\) 出发，同一群的两个整数点内积为 \(-133\)，gcd 提取出 \(7\)，而 \(v_7(161)=1\) 严格拒绝该范数。字面 \(C\) 没有出现这两种证书。


## Replay

Run `python3 -I -S -B replay.py`. This closes the entire specified group's actual integer orbit, not the full set of three-square representations. The nondegenerate CRT chart excludes even inert factors as well as odd, so its local requirement is stronger than the two-square condition.
