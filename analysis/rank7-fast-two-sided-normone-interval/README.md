**原 \(C\) 通过了一个长度 \(1\,048\,575\) 的双向余数区间排除。** 它同时约束每个可能的惯性素因子在 \(p-1\) 和 \(p+1\) 两个模数上的余因子位置。计算用迹的 baby-step/giant-step 和多点余式树，并未逐个测试这一百万个差值。**原 \(C\) 仍为 UNKNOWN。**

令 \(S=5^{35}\)、\(d=1-S^2\)，沿用原来的两个范数一元素
\[
w_+=\frac{1+\sqrt d}{S},\qquad w_-=S+\sqrt{-d}.
\]
本次证书取 \(B=1024,\ H=B^2-1=1\,048\,575\)，证明对每个 \(p\mid C\)、两个 \(w\)、以及 \(m=C-1,C+1\)，都有
\[
w^m\ne w^\delta \pmod p\qquad(-H\le\delta\le H).
\]

### 对原因子形状的推论

若 \(p^e\parallel C,\ p\equiv3\pmod4\)，令 \(h=C/p^e\)。记 \(\operatorname{dist}_M(x,a)=\min_{j\in\mathbb Z}|x-a-jM|\)。则
\[
\boxed{\quad
\operatorname{dist}_{p-1}(h,a)>H,\qquad
\operatorname{dist}_{p+1}(h,a)>H
\quad(a=1,-1).\quad}
\]
因为惯性 \(p\) 上两条范数一群的阶分别为 \(p-1,p+1\)，而 \(C\equiv h\bmod(p-1)\)、\(C\equiv(-1)^e h\bmod(p+1)\)。这排除的是所有 \(h=k(p\pm1)\pm1+\delta\) 的近带，\(k\) 无大小限制。

另外，每个 \(p\mid C\) 上的两个元素阶都大于 \(2H\)，否则任意指数模该阶都可由 \([-H,H]\) 代表。对惯性 \(p\)，其中一个群阶为 \(p-1\)，故 \(p>2H+1=2\,097\,151\)。结合 \(C<2^{832}\) 和原奇赋值惯性素数个数为偶数，这份证书单独给出该个数至多 **38**。

### 为什么无需逐个试差值

写 \(|\delta|=Bk+j\)，其中 \(0\le j,k<B\)。若 \(w^m=w^\delta\)，取对应方向便有
\[
\Re(w^{m\mp Bk})=\Re(w^j).
\]
构造 \(P(X)=\prod_{j=0}^{B-1}(X-\Re(w^j))\)，再对两个方向的 giant traces 做多点求值。若上述等式在任何 \(p\mid C\) 成立，至少一个求值会被 \(p\) 整除。实际八个批次的乘积 gcd 全为 \(1\)。乘积树和余式树只用模 \(C\) 加乘及首一多项式除法，适用于合数模数。

下面的标准库复验同时包含一个直接乘积对照，以及 \(47\cdot59\) 的命中对照。字面运行用时 **12.33 秒**。

See `verify.py`.

这份证书排除了具体的因子余数区间，并未得到原 \(C\) 的奇赋值惯性证书或整数两平方坐标。

Root independently replayed the exact checker and its stated native controls. The construction supplies exclusion/certificate information only.
