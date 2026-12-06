# Fourth-power descent and sign coupling for the two rational norm quartics

**得到四次幂下降，以及分母素数之间的符号联锁。** 对任意互素 \(r=m/n\)、\(n>0\)，若两条互反四次式 \(N_{15}(r),N_{75}(r)\) 都是有理平方，则 \(m+n\) 的奇素因子只能落在 \(1,11,49,59\bmod60\)。此外，\(m,n\) 上的若干局部平方根必须服从同一个全局单位符号。下降给出一个精确的 \(O(H)\) 候选前沿，其中 \(H=\max(|m|,n)\)，无需枚举 \(O(H^2)\) 个普通分子分母对。

### 整除与素因子支撑

令 \(a=m+n,\ b=m-n\)。将两个范数平方分别乘 \(n^4,25n^4\)，可取正整数 \(x,y\) 满足
\[
x^2=a^4-\frac{16}{15}mn\,b^2,\qquad
y^2=25a^4-\frac{16}{3}mn\,b^2,\qquad
y^2-5x^2=20a^4.
\]
整数性来自平方分母分别整除平方自由数 \(15,3\)。

由此得到三条固定门：

- \(3,5\nmid a\)。否则 \(mn\,b^2\) 在相应素数处为单位，与 \(15\mid mn\,b^2\) 矛盾。
- \(v_3(mn),v_5(mn)\ne1\)。若 \(v_3(mn)=1\)，模 \(3\) 的两个平方分别为 \(1+z,1-z\)，其中 \(z=mn/3\) 为单位，必有一个等于 \(2\)。若 \(v_5(mn)=1\)，第二式右边的 \(5\)-赋值为一。
- \(v_2(a)\le1\)。若 \(4\mid a\)，互素性给出 \(v_2(b)=1\)，于是 \(x^2,y^2\) 的赋值都为六。将第三式除以 \(64\)，左边模 \(8\) 为 \(1-5=4\)，右边为零。

若奇素数 \(p\mid a\)，则 \(m,n,b\) 都是模 \(p\) 的单位。前两式化为 \(x^2\equiv4b^4/15\)、\(y^2\equiv4b^4/3\)，所以 \(3,5\) 都是模 \(p\) 的平方，给出上述四个剩余类。特别地，\(3\) 或 \(5\) 如果出现在约分后的分母中，指数至少为二。

### 四次幂下降与分母符号

令 \(\omega=(1+\sqrt5)/2\)、\(e=v_2(a)\)、\(a_0=a/2^e\)。则存在 \(\gamma\in\mathbb Z[\omega]\) 及 \(j\in\{1,3\}\)，使
\[
\boxed{\displaystyle
\frac{x+(y/5)\sqrt5}{2}=4^e\omega^j\gamma^4,\qquad
|N(\gamma)|=|a_0|.}
\]
证明是将左边记为 \(\alpha\)。它是代数整数，因为 \(5\mid y\) 且 \(x,y\) 同奇偶，且 \(N(\alpha)=-a^4\)。\(2\) 在该环中惰性，除去 \(4^e\) 后，所得元素与其共轭互素。事实上，若奇素理想同时整除两者，则下方素数同时整除 \(a,x\)，而前面的模 \(p\) 等式排除了这种情况。因此所有剩余理想指数都是四的倍数。该环是范数欧几里得环：在基 \(1,\omega\) 中逐坐标舍入，余项范数绝对值至多 \(3/4\)。正单位由 \(\omega\) 生成，范数 \(-1\) 留下指数 \(1,3\bmod4\)，即得公式。

对每个 \(p\ge7\) 且 \(p\mid mn\)，定义
\[
\xi_p=x/a^2\bmod p,\qquad \eta_p=y/(5a^2)\bmod p .
\]
两者都是 \(\pm1\)。令 \(\varepsilon=(-1)^{(j-1)/2}\)，则有同一个全局符号约束：

| \(p\) 在 \(\mathbb Q(\sqrt5)\) 中 | \(p\bmod4\) | 必要条件 |
|---|---:|---|
| 惰性 | 1 | \(\xi_p=\varepsilon\) |
| 惰性 | 3 | \(\xi_p\eta_p=\varepsilon\) |
| 分裂 | 3 | \(\eta_p=1\) |

而且这个符号可在模 \(5\) 处钉住，\(\varepsilon\equiv(-1)^e x\pmod5\)。证明是把下降除以 \(a^2\)，得到 \(\alpha/a^2=\omega^j(\gamma/\bar\gamma)^2\)。在模 \(p\) 下，左边为 \(\eta_p\omega^{\xi_p\eta_p}\)，故可在范数一群中直接比较平方类。惰性时 \(\omega^2\) 的两个平方根范数均为 \(-1\)，分裂时则可在两个分量独立改号。模 \(\sqrt5\) 时 \(\omega\equiv3\)，给出模 \(5\) 的符号公式。

### 可逆恢复与最小复验

从 \((\gamma,j,e)\) 恢复 \(a,x,y\) 后，余下的精确门是
\[
d^2=15x^2-14a^4,\qquad b^2=(a^2\pm d)/2.
\]
要求右边给出整数平方，再核对 \(m=(a+b)/2,\ n=(a-b)/2\) 的奇偶、互素和高度。这一步可逆地恢复两个四次范数方程。若 \(\max(|m|,n)\le H\)，则 \(x<5H^2,\ y<21H^2\)，下降式给出 \(|\gamma|,|\bar\gamma|<3\sqrt H\)。所以只需考虑 \(\gamma=u+v\omega\) 的 \(|u|<9\sqrt H,\ |v|<3\sqrt H\)，共 \(O(H)\) 个候选。本轮没有运行这项搜索。

下面核验一个下降后仍过不了恢复门的例子，以及一个局部符号反控。\(161/81\) 的两条四次式在 \(7,23\) 处都能分别提升所列平方根，但这两组选定符号无法拼成全局解。


Run `python replay_fourth_descent.py` for direct sign-class checks in 11 finite norm-one groups, recovery controls, and the local Hensel sign mismatch. The finite harness does not carry out the O(H) frontier search. The theorem treats necessary norm quartics only.
