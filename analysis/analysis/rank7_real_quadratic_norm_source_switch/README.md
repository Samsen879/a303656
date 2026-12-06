**原 \(C,T\) 仍为 UNKNOWN。** 我从字面三平方见证构造了两条新的正 Pell 范数来源，并给出无分解换源算法。任一来源上的有理点都足以恢复原 \(C\) 的整数两平方坐标，包括坐标有公共因子的情形。本轮未取得任何字面有理点。

### 实际来源与换源

用旧的字面见证 \(C=a^2+b^2+c^2,\ c=2370\)。对 \(B=b,c\) 各取
\[
r=\frac{C+B^2+1}{2},\qquad L=(r-1)^2+B^2.
\]
这给出精确的 \(r^2-C=L\)，且 \(L\) 自带整数高斯坐标。两个字面 \(L\) 分别为 1663、1662 位，均与 \(C\) 互素，彼此 gcd 为 8。两个 \(L/8\) 都不是平方，所以两条正范数行没有直接形成平方类配对。

更一般地，给定实二次元 \(h=r+s\sqrt C\) 且 \(\operatorname{Nm}(h)=L>0\)，圆锥
\[
X^2+LY^2=C
\]
与范数 \(-1\) 方程可显式互换。正向取
\[
\alpha=\frac{X+\sqrt C}{Yh}.
\]
它的范数为 \(-1\)。反向若 \(\alpha h=A+B\sqrt C\)，取 \(X=A/B,\ Y=1/B\)。字面 \(C\) 非平方，故这里 \(Y=0\) 不会遗漏解，而 \(-L<0\) 保证反向的 \(B\ne0\)。若已在一个来源取得点，先求 \(\alpha\)，再乘另一个 \(h\) 即可换源。若 \(\alpha=u+v\sqrt C\)，则 \(C=(u/v)^2+(1/v)^2\)。

对这里的奇数 $C$，最后一步也无需分解。将有理两平方写成 \(A^2+B^2=CD^2\)，其中 \(\gcd(A,B,D)=1\)，令 \(\gamma=\gcd_{\mathbb Z[i]}(A+iB,D)\)。\(D\) 必为奇数。对每个 \(p\mid D\)，本原性迫使 \(p\) 分裂，且 \(A+iB\) 只含一个高斯取向，其赋值至少为 \(2v_p(D)\)。所以 \(\operatorname{Nm}(\gamma)=D\)，而 \((A+iB)/\gamma^2\) 就是整数范数 \(C\) 的证书。复验中的 \(153\) 对照用与目标不互素的分母 17 换源，仍恢复了普通坐标 \(3,12\)。

### 字面素数 \(N\) 给出的定分母下降

还有一个更小的固定来源。已知 \(\operatorname{Nm}(c+\sqrt C)=-N\)，故有理方程 \(u^2-Cv^2=N\) 与范数 \(-1\) 等价。利用 \(N\) 的素性可将转换写成整数三元组，并**保留分母 \(W\)**。

若 \(\gcd(U,V,W)=1\) 且 \(U^2-CV^2=NW^2\)，则 \(N\nmid V\)。否则 \(N\mid U\)，若 \(N\nmid W\) 会产生赋值矛盾，若 \(N\mid W\) 则破坏本原性。换 \(U\) 的符号使 \(U\equiv cV\bmod N\)，然后置
\[
Z=(U-cV)/N,\qquad A=V-cZ.
\]
直接得到 \(A^2-CZ^2=-W^2\)。逆式为 \(V=A+cZ,\ U=cV+NZ\)。在 \(N\mid W\) 的情况下，先选 \(A\) 的符号使 \(N\nmid V\)，即可保留本原性。

因此只搜索 \(W=1\) 会把问题收窄为整数负 Pell。严格反控为 \(305=4^2+17^2\)，其中 \(305-6^2=269\) 是素数。它有 \(329^2-305\cdot10^2=269\cdot17^2\)，但 \(\sqrt{305}\) 的周期长为 4，故不存在 \(W=1\) 的正 \(269\) 范数。字面上缺失的是这一固定方程的实际有理解，或任一新圆锥的有理点。



## Reproduce

Run `python3 -I -B verify.py`. Checks both actual source identities, unrelated integer and rational denominator examples, and the exact Gaussian denominator removal example. Literal C and T remain unresolved. Depends on #1760, #1781, #1802.
