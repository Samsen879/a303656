**原 \(C,T\) 仍为 UNKNOWN。** 对 \(\delta=1\) 做本原毕达哥拉斯下降后，我排除了将 \(k=bc\) 的整个平方自由核放入单一因子的四种分配中的三种。剩余分配要求字面 \(C\) 上, 同时存在一个四次根 \(\sqrt[4]{2}\) 和一个实 16 次分圆根证书。若这个分支有真正提升，它给出的两个饱和负证块都必须是 **\(15\bmod16\)**，比一般 \(\delta=1\) 分支的 \(7\bmod8\) 条件更强。

### 本原下降与排除范围

对 \(\delta=1\) 提升，写 \(U^2=x^2+kq^2,\ V^2=x^2-kq^2\)。置 \(A=(U+V)/2,\ B=(U-V)/2\)。于是 \(A^2+B^2=x^2,\ 2AB=kq^2\)。除去 \(g=\gcd(A,B)\) 后，用互素、奇偶相反的 \(m>n>0\) 参数化。交换两直角边至多改变 \(U V\) 的符号，得到
\[
 kq^2=4g^2mn(m-n)(m+n),\qquad
 C\mid (m^2-n^2+2mn)(m^2-n^2-2mn).
\]
这里 \(g\mid x\)，而弱四次同余保证 \(\gcd(x,C)=1\)，所以消去 \(g^2\) 合法。四个正因子 \(m,n,m-n,m+n\) 两两互素，故它们的平方自由核把 \(k\) 的平方自由核 \(S\) 分成四块。字面 \(v_2(k)=2,\ k/4\equiv7\bmod8,\ v_3(k)=1\)，所以 \(S\equiv7\bmod8\) 且 \(3\mid S\)。

若 \(S\) 整块只落在一个因子中：

- 落在 \(m\) 时，\(m\pm n\) 都是奇平方，迫使 \(m\equiv1\bmod4\)，与 \(m\) 的平方自由核 \(S\equiv3\bmod4\) 矛盾。
- 落在 \(m-n\) 时，模 3 有 \(m\equiv n\ne0\)。由于 \(m,n\) 都是平方，\(m+n\equiv2\bmod3\)，与它也须为平方矛盾。
- 落在 \(m+n\) 时，\(m,n\) 是奇偶相反的平方，和为 \(1\) 或 \(5\bmod8\)，与 \(S\equiv7\bmod8\) 矛盾。

唯一剩余的是 \(S\) 整块落在 \(n\)，此时 \(m,m+n,m-n\) 都是平方。

### 剩余分支的 \(C\) 耦合

模 \(C\) 置 \(t=n/m\)。若 \(p\mid C\) 同时整除 \(m\)，本原性给 \(p\nmid n\)，而两因子的乘积模 \(p\) 等于 \(n^4\ne0\)，矛盾，故取逆合法。上述两因子在 \(C\) 的素数支持上互斥，分别给出 \((1-t)^2=2\) 和 \((1+t)^2=2\)。由于 \(m,m\pm n\) 都有整数平方根，按这两个互素饱和块切换平方根，即可取得模 \(C\) 的 \(r,s\) 满足
\[
r^4=2,\qquad s^4-4s^2+2=0,\qquad r^2+s^2=2.
\]
对任意 \(p\mid C\)，取 \(\lambda+\lambda^{-1}=s\) 于代数闭包中。第二式给出 \(\lambda^4+\lambda^{-4}=0\)，故 \(\lambda\) 的阶为 16。Frobenius 必须将 \(\lambda\) 送到 \(\lambda\) 或 \(\lambda^{-1}\)，所以 \(p\equiv\pm1\bmod16\)。两个饱和块又各为 \(3\bmod4\)，于是均为 \(15\bmod16\)。

字面 \(C\equiv1\bmod16\) 与该必要条件相容。本轮没有得到字面 \(r,s\)、提升或真因子。把 \(S\) 分布到多个毕达哥拉斯因子的分支也仍然开放。


## Reproduce

Run `python3 -I -B verify.py`. An exact unrelated positive control supplies both 15 mod 16 saturated factors and actual simultaneous modular roots, so the surviving branch cannot be eliminated on those necessary conditions alone. All multiple-support branches of the literal problem are open. Dependencies: #1768, #1773, #1777, #1781.
