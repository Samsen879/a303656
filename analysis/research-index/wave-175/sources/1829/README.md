**原 \(C,T\) 仍为 UNKNOWN。** 这轮保持原来的 243 个状态，把检查从二挠推进到了**整个 2-主部**。字面实算表明，这 243 个类在类群的奇阶商中仍两两不同，且其像与共轭像完全不交。因此原先覆盖的全部 3125 个中点词都具有非平凡奇阶分量。**对其中任何一个中点反复平方，都不能把它变成歧义类来提取因子。**

### 完整的奇阶投影

记 \(G=\operatorname{Cl}(-4C)\)。约化型写成 \((A,2R,B)\)，满足 \(A\le B,\ |2R|\le A\)，故 \(3A^2\le4C\)。对每个 \(A\)，\(R\) 至多有 \(A+1\) 种，且 \(B\) 由判别式决定。取
\[
L=\left\lfloor\sqrt{4C/3}\right\rfloor,\qquad
|G|\le L(L+3)/2.
\]
字面上这个上界为 832 位，所以幂映射 \(f\mapsto f^{2^{831}}\) 消去整个 2-主部，并在奇阶部分上为自同构。这个界无需分解 \(C\)，也无需假定判别式是基本判别式。

对原 243 个状态逐个做 831 次精确类平方。平方时先选奇首系数 \(A\)。若 \(\gcd(A,2R)=\gcd(A,C)=1\)，取向根可唯一提升到模 \(A^2\)，得到平方理想的型，再约化。字面运算成功完成，终点有 **243** 个不同型，与其共轭集合的交集为 **0**。终点排序的 SHA-256 为 `d523e5eda3c3682d159041ff8b3b0907ff4a216e627690d6d38d551a92599b66`。由两集合不交，奇阶商至少有 487 个元素。

若原状态为 \(S_v=gH(v)^2\)，中点为 \(m=gH(v+w)\)，则 \(S_vS_w=m^2\)。因此终点共轭碰撞等价于 \(m\) 的奇阶分量消失。终点互异还说明，任何非零差词 \(H(v-w)\) 也不能纯属 2-主部。**这只封闭既定指数盒内的二进路线**。用独立算术消去奇阶分量，仍可能产生新类关系。

严格正控 \(185\) 的起始型 \((9,2,21)\) 不自逆，所以原来的二挠检查不会命中。平方却得到歧义型 \((10,5,21)\)，实际分出 \(5\cdot37\)。负控 \(129\) 的起始类在投影后保留三阶分量，且 \(v_3(129)=1\)。这两例核验了投影与原整数两平方判定的不同量词。


## Reproduce

Run `python3 -I -B verify.py`. Exact class-group 831-squaring projection on all 243 literal forms verifies no odd-quotient collisions or inverse hits, with boundary reduction and genuine composite controls. Applies only to the stated finite midpoint/difference word sets, not all classes. No original C/T resolution. Depends on #1760, #1820 and #1825.
