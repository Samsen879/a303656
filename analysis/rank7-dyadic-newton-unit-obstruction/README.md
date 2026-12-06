**五个已有的二进证书在字面 \(\beta=5^{10}\) 分量上都给出单位。** 对它们作任意深度的标量 Newton 校正，仍不会产生 \(C\) 的高斯分裂种子。我还把这个失败归约为一个精确的二次阶判据：沿原理想收缩相对判别式，可读取 \(C\) 的奇赋值素因子乘积。该判别式尚未算出，**原 \(C\) 仍为 UNKNOWN**。

### 二进提升的精确停止条件

记 \(u=t-\beta,\ t=5^{10},\ n=G(t)=441\cdot39929\,C\)。对已有的五组模 \(8\) 证书，取其系数为 \(0,\ldots,7\) 的提升 \(z_0=X+iY\)。复验逐组得到
\[
X^2+Y^2\equiv u\pmod{(8,G)},\qquad
\gcd\bigl(n,X(t)^2+Y(t)^2\bigr)=1.
\]
所以每个 \(z_0\) 在字面商 \((\mathbb Z/C)[i]\) 中都是单位。

对 Newton 校正
\[
\Phi(z)=\frac12\left(z+\frac{u}{\bar z}\right)
\]
而言，两处行为可以完全分开：

- 在二进处，\(N(\Phi(z))-u=(N(z)-u)^2/(4N(z))\)。范数为单位且误差从模 \(8\) 开始，所以误差赋值持续增长。
- 在原次数一商中，\(u=0\)，故 \(\Phi(z)\equiv z/2\pmod C\)。从这五个种子出发，任意有限深度的校正都仍是单位，无法命中高斯因子。

甚至允许任意 \(E\)-标量乘数也不能在这些射线上得到全局点。若 \(N(a z_0)=u\)，则 \(u/N(z_0)=a^2\)。然而字面 \(C\) 非平方，而 \(\gcd(G(t),G'(t))=1\) 保证每个 \(p\mid C\) 有一个指定次数一分量，其上 \(u\) 的赋值恰为 \(v_p(C)\)。五个 \(N(z_0)\) 在这些分量都为单位。因此至少有一处 \(u/N(z_0)\) 的赋值为奇数。这否决的是标量校正路线，与 \(p\) 在高斯环中分裂或惯性无关。

这个边界不能推广到任意非标量提升。固定任意有限二进精度后，用 \(2^k\) 的倍数调整两个系数，仍可指定它们在 \(\beta=t\bmod C\) 处的任意剩余。即使保留原支撑也一样，因为 \(t\) 是模 \(C\) 的单位，每个坐标只需一个允许的幂基位置。小正控 \(65=1^2+8^2\) 展示了区别。种子 \(1\) 的整条标量校正线都命不中，而同余于 \(1\bmod8\) 的 \(17+16i\) 给出 \(\gcd(65,17^2+16^2)=5\)，并恢复模 \(5\) 的 \(-1\) 根。负控 \(161=7\cdot23\) 同样允许初始种子 \(1\bmod8\)。

### 原理想的奇赋值读数

任选上述一个种子，设
\[
v=uN(z_0),\qquad E'=E(\sqrt v),\qquad
\mathfrak I=(C,u)\subseteq\mathcal O_E.
\]
\(v\) 在二进处为平方，但在指定的 \(p\mid C\) 分量有赋值 \(v_p(C)\)。若 \(\mathfrak d\) 是 \(E'/E\) 的相对判别式，则
\[
\boxed{\quad N_{E/\mathbb Q}(\mathfrak I+\mathfrak d)
       =\prod_{\substack{p\mid C\\ v_p(C)\ \mathrm{奇}}}p.\quad}
\]
证明只需在这些奇素数处考察整闭包。若 \(e=v_p(C)\)，用 \(\sqrt v/p^{\lfloor e/2\rfloor}\) 代替 \(\sqrt v\) 后，得到单位平方根或 Eisenstein 二次根。前者无判别式贡献，后者的判别式指数为一。理想和取最小赋值，并且 \(\mathfrak I\) 只保留次数一分量，故得到上式。

因此，一个局部二次阶整闭包的理想基就足以读取原 \(C\) 的奇赋值核。如果该核是真因子，会得到实际分块。如果它等于 \(C\)，只说明 \(C\) 平方自由。即使读出奇赋值核，其中的素数仍可能分裂，所以它还不能单独判定两平方性。本轮没有算出这个整闭包，也没有假定其计算比因子分解便宜。

See `verify.py`.

复验通过。五条字面 Newton 射线已确定不能提供新种子。尚未取得原 \(C\) 的非平凡分裂块、奇赋值惯性因子或整数两平方坐标。

Root independently verified the finite literal arithmetic. The relative discriminant identity is proved, not directly computed for the native C; it does not by itself distinguish split and inert support.
