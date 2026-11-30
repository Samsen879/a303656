# A power-saving reduction for genuine mixed Boolean hits

This concerns the true Boolean count, not the finite sieve surrogate or a lower bound on the full count.

记 \(L=\log X\)。保留两个独立的原生标签族
\[
h=3^c+5^d,\quad h'=3^{c'}+5^{d'},\quad h,h'\le X/2,
\]
其中 \((c,d)\equiv(4,d_0)\) 与 \((c',d')\equiv(12,d_0)\pmod{(40,360)}\)，\(d_0=0,1\)。分别在 \(n\equiv10,14\pmod{24}\) 的切片计数，保留指数标签重数。设 \(\delta=(h-h')/9\)，并保留
\[
\begin{gathered}
X^{.280}\le9A\le X^{.284},\qquad X^{.351}\le p\le X^{.355},\\
X<n=h+9Apq\le2X,\qquad p<q,\quad p,q\text{ 为 }3\bmod4\text{ 的真素数},\\
b(A)=1,\quad 3\nmid A,\quad \gcd(Apq,|\delta|)=8.
\end{gathered}
\]
\(T\) 在这些元组上计 \(b(m)=1\)，其中 \(m=Apq+\delta\)，\(b\) 为两平方的 \(0/1\) 指示。以下也适用于任意预先固定的子窗 \((uX,vX]\subseteq(X,2X]\)。

写唯一分解
\[
A/8=a^2u_1,\qquad m/8=b_1^2u_2,\qquad u_1,u_2\text{ 平方自由}.
\]
原同余给 \(m\equiv8\pmod{32}\)。最大公因子门给 \(\gcd(A,m)=8\)，因此 \(\gcd(a u_1,b_1u_2)=1\)。真命中时，\(u_1,u_2\) 的素因子全是 \(1\bmod4\)。

对任意 \(Y\ge1\)，有联合尾界
\[
\boxed{\quad
T[a b_1>Y]\ll L^4\left(\frac{X\log(2Y)}{Y}+X^{.642}\right).
\quad}
\tag{1}
\]
证明只用真实窗的 CRT 计数。固定一对标签及 \(a,b_1\) 后，
\[
n\equiv h\pmod{a^2},\qquad n\equiv h'\pmod{b_1^2}
\]
合成一个模 \(a^2b_1^2\) 的类。固定标签和 \(n\) 也唯一恢复 \(A,p,q\)。在 \((n-h)/9\) 中，超过 \(X^{.351}\) 或等于下端阈值的素因子恰为 \(p,q\)，因为 \(A<X^{.284}\)，最后按 \(p<q\) 定序。故每个 CRT 地址贡献至多 \(X/(a^2b_1^2)+1\)。用 \(a\ll X^{.142}\)、\(b_1\ll X^{.5}\) 支付端点，主和则用 \(\sum_{a b_1>Y}(a b_1)^{-2}\ll \log(2Y)/Y\)。这一步没有把一个 \(n\) 的 Gaussian 表示数算入权重。

还可以无条件删去**任一平方自由核仅由 \((\log X)^K\) 以下素数构成**的真命中，其中 \(K>0\) 固定，核为 \(1\) 也计入删去部分。对任意
\[
0<\eta<.280\,\min(1/K,1/2),
\]
这部分是 \(O_{K,\eta}(X^{1-\eta})\)。取固定 \(\max(1/2,1-1/K)<s<1\)，则
\[
\sum_{\substack{w=r^2u\\
 u\ \text{平方自由},\ P^+(u)\le L^K}}w^{-s}
\le
\zeta(2s)\prod_{\ell\le L^K}(1+\ell^{-s})
=X^{o(1)} .
\]
在 \(m/8\asymp X\) 侧，用上述地址唯一性直接计数。在 \(A\asymp X^{.280}\) 至 \(X^{.284}\) 侧，固定 \(A,p\) 后用实际 \(q\) 区间的整数上界 \(O(X/(Ap))\)，再用 Rankin 权求和。四个指数的 \(O(L^4)\) 因子可吸收到严格的指数余量。

例如取 \(Y=X^{1/100}\)、\(K=10\)，可把原 \(T\) 缩减为
\[
a b_1\le X^{1/100},\qquad P^+(u_1),P^+(u_2)>L^{10}
\]
上的真布尔计数，总删除量 \(O(X^{.991})\)。这支付的是 **\(T\) 自身的一部分**。

## Exact native controls
同一实际窗、同一标签对、同一 \(A,p\) 上，\(F=449\) 同时出现于一个真命中和一个严格非范数。另一个真命中含 \(7^2\)，可检查联合平方分解确实保留偶赋值惯性因子。

Run `python3 -I -S -B verify.py`.

实跑输出在模 24 的两个切片相同，除首列分别为 \(10\) 和 \(14\)。切片 10 的三行为

```text
10 116239 [(449, 1), (2507220589, 1)] 1
10 116579 [(7, 2), (193, 1), (119386153, 1)] 1
10 125219 [(127, 1), (449, 1), (21267047, 1)] 0
```
