# Compute shared endpoint prime directions without factoring either endpoint

**共有素数有一个可直接由模幂判定的取向符号。** 对两端点都以奇赋值出现的共有素数，只有这一种 \(\sigma\) 能在深极点贡献奇分母指数。原生 \(37\) 要求 \(\sigma=+1\)，而原生 \(1093\) 要求 \(\sigma=-1\)。因此二者不能同时进入同一旋转的深极点奇支持，任意额外分母因子都无法消除这项冲突。

### 共有因子与分圆层

令 \(a=K/U,\ b=1+W/U,\ L=U/2\)，并记
\[
r_1=\frac{3^{a+1}}5,\qquad r_2=\frac{3^a}{5^b},\qquad
T=\frac{r_1}{r_2}=3\cdot5^{b-1}.
\]
原生 \(a\) 为偶数、\(b\) 为奇数。由
\[
h_1-3^Uh_2=5^U(1-T^U)
\]
及 \(5\nmid h_2\)，得精确等式
\[
\boxed{\gcd(h_1,h_2)=\gcd(h_2,T^{2L}-1).}
\]
它保留全部共有素数幂。对提出的任意模数，只需分别算原生幂与 \(T^{2L}\) 的余数。

若同一 \(p^k\) 分别整除前轮的两条分圆层 \(C_{1,d},C_{2,e}\)，置 \(l=\operatorname{lcm}(d,e)\)。由于 \(l/d,l/e\) 都为奇数，有 \(r_1^{2l}\equiv r_2^{2l}\equiv-1\bmod p^k\)，故
\[
p^k\mid T^{2l}-1.
\]
在无异常素数的层上，\(\operatorname{ord}_p(r_1)=4d,\ \operatorname{ord}_p(r_2)=4e\)。于是 \(\operatorname{ord}_p(T)\) 的 \(2\)-部分至多为 \(2\)。对任一奇素数 \(\ell\) 若 \(v_\ell(d)\ne v_\ell(e)\)，则 \(v_\ell(\operatorname{ord}_p T)=\max(v_\ell(d),v_\ell(e))\)。这来自循环群中两个不同阶的 \(\ell\)-分量之商。

还有一个更强的单素数筛选。对任何奇共有素数，\(r_1,r_2\) 的 \(2\)-部分都恰为 \(4\)。令 \(\delta=b(a+1)-a\)，它为奇数。由 \(r_1^b/r_2=3^\delta\) 和 \(r_1^a/r_2^{a+1}=5^\delta\)，得
\[
v_2(\operatorname{ord}_p3)\le1,\qquad
v_2(\operatorname{ord}_p5)=2.
\]
特别地，共有素数必有 \((3/p)=1\)，但只检查这一字符会漏掉严格反例。

### 共有奇赋值的唯一取向

对奇共有素数 \(p\)，令
\[
\varepsilon_p=T^L\bmod p=\frac{uw}{vz}\bmod p\in\{+1,-1\}.
\]
设 \(m=v_p(h_1),\,n=v_p(h_2)\)。在 \(\bar H=u-iz\) 消失的嵌入 \(i=u/z\bmod p\) 中，有 \(G_\sigma=v+\sigma iw\equiv v(1+\sigma\varepsilon_p)\)。由于每个端点范数的赋值集中于一个嵌入，\(\gamma=G_\sigma\bar H\) 的两个赋值是
\[
\begin{cases}
\{m,n\},&\sigma=\varepsilon_p,\\
\{0,m+n\},&\sigma=-\varepsilon_p.
\end{cases}
\]
所以 \(m,n\) 都为奇数时，只有 \(\sigma=\varepsilon_p\) 能提供深极点所需的奇赋值方向。对上述共有层的整个 \(p^k\)，也可把整除条件细化为 \(p^k\mid T^l-\varepsilon_p\)，因为 \(L/l\) 为奇数，且奇素数幂模数上的 \(\pm1\) 是不同的根。

### 原生核对

| \(p\) | \((\operatorname{ord}_p r_1,\operatorname{ord}_p r_2,\operatorname{ord}_p T)\) | \((v_p(h_1),v_p(h_2))\) | 结论 |
|---:|---:|---:|---|
| 37 | \((36,4,9)\) | \((1,1)\) | 跨不同层共有，深奇支持要求 \(\sigma=+1\) |
| 1093 | \((1092,1092,182)\) | \((1,1)\) | 同层共有，深奇支持要求 \(\sigma=-1\) |
| 409 | \((204,51,204)\) | \((1,0)\) | 第一端专有，虽有 \((3/p)=1\)，但 \(v_2(\operatorname{ord}_p3)=2\) |

三个素数都满足此前的 \((p/5)(p/67)=-1\)。以下标准库复验已运行，仅使用有限模幂。



Replay: `python3 -I -S -B verify.py`.
