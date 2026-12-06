# Exact conditional prime density of disjoint index-five and index-seven H91 roots

在一个比上一轮更宽、可证非空的素数族中，**混合签名的精确条件密度为**
\[
\boxed{\frac{4176}{937890625}}.
\]
若再条件化于“冻结外层确实有根”，密度为 \(\boxed{4176/19189625}\)。这次计数不要求 \(\eta\) 的两个高层符号都为一。最常见的混合签名是 \((2,1,1,0)\)，即外层只需两个根，分别通过五门和七门。我没有计算出一个数值上的混合素数。以下是精确的有限 Galois 群计数，以及一个逐根核对原轨道门的数值反控。

## 更宽的素数族

沿用已审计的公共基域 \(F\) 和联合 Kummer 域 \(L\)。令 \(\mathcal B\) 为在 \(F\) 完全分裂，且满足
\[
p\equiv3\bmod4,\qquad \gcd(p-1,2M)=350
\]
的素数。这里不再固定单一的 \(p\bmod C\)，也不要求 \(v_5(p-1)=3,\ v_7(p-1)=2\) 恰好成立。完全分裂已保证 \(125\cdot49\mid p-1\)。素数 \(967751\) 证明基族非空。

取 \(J=F(\mu_C)\)。已证 \(L\cap J=F\)，所以 \(\mathcal B\) 中每个允许的 \(J\)-Frobenius 上方，\(L/F\) 的 Kummer 坐标都均匀。Chebotarev 按群元素计数给出相同的条件比例。再令 \(E\) 表示 \(\eta\in G_p^7\)。因为 \(\varepsilon=\eta^5\)，在这里 \(E\) 等价于上一轮的 \(\varepsilon\in G_p^{35}\)，且其条件概率为 \(1/7\)。下文的两个密度分别条件化于 \((\mathcal B,E)\) 和 \((\mathcal B,E,\text{外层有根})\)。 [Chebotarev 定理陈述，Thorner–Zaman §1.1](https://arxiv.org/pdf/1803.02823)

## 同根计数

用加法记号记录 \(x^{n/125}\) 和 \(x^{n/49}\) 的符号，分别取值于 \(\mathbb Z/125\) 和 \(\mathbb Z/49\)，其中 \(n=p-1\)。冻结平移 \(a=\varepsilon^{2R}=\eta^{10R}\) 的五符号记作 \(A\)。由于 \(v_5(10R)=1\)，\(A\) 在模 \(125\) 的 25 个五的倍数中均匀。条件 \(E\) 和 \(7\mid2R\) 使 \(a\) 的七符号为零。

每支有两个平方代表，且互为逆元。设该支单位的高层符号为 \(X,Y\)。这两个代表除以 \(a\) 后，符号为 \((X-A,Y)\) 和 \((-X-A,-Y)\)。对其中**同一个**代表，外层和两门条件如下：

- 外层要求五符号被 \(25\) 整除、七符号被 \(7\) 整除。
- 五门要求五符号为零。
- 七门要求七符号为零。

例如，取 \(A=5\)，两支的 \((X,Y)\) 分别为 \((5,7)\)、\((30,0)\)。每支只有一个逆向选择进入外层。它们的实际两门值 \(y^{n/1750},y^{n/2450}\) 分别为 \((1,\zeta_7)\) 和 \((\zeta_5^4,1)\)。因此联合门为空。原轨道的精确门是
\[
y^{T_p}=1,\qquad T_p=\operatorname{ord}_p(g).
\]
由于 \(T_p\mid n/12250\)，两个根都严格失败，无需把该整除假设成等号。

固定 \(A\) 后，令 \(c\) 为满足 \(X\equiv\pm A\bmod25\) 的模 \(125\) 值数，令 \(f\) 为满足 \(X=\pm A\bmod125\) 的值数。混合事件要求一支有五门根而七门失败，另一支有七门根而没有五门根。因此其条件概率是
\[
2\frac f{125}\frac6{49}\frac{c-f}{125}\frac1{49}.
\]
对 25 个 \(A\) 平均，得到以下精确账本。公共分母为 \(25(125\cdot49)^2=937890625\)。

| 混合签名（外层、五、七、联合） | 计数 |
|---|---:|
| \((2,1,1,0)\) | 3840 |
| \((4,1,2,0)\) | 288 |
| \((4,2,2,0)\) | 48 |

同一账本里，外层非空共有 \(19189625\) 项。故在外层候选中，混合情形确切占 \(4176/19189625\)。计数依赖的是冻结平移在各层的像与两支单位的独立 Kummer 坐标，可用于其他有相同独立性证书的分支系统。

## 数值控制与复验

在已核验的 \(p=271847185751\)，\(d=350\)，实际阶 \(T_p=22191607\) 为素数。两个外层根逐根给出：

| \((U,Z)\) | 五门值 | 七门值 | 原轨道值 \(y^{T_p}\) |
|---|---:|---:|---:|
| \((146496998237,84270634282)\) | 93690417645 | 3550065613 | 201643725157 |
| \((146496998237,187576551469)\) | 1 | 213040056535 | 317845921 |

这是反控：一个根过五门，两个根都不过七门和原轨道门。我运行了下列有限符号枚举及数值检查。从[冻结评价器目录](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)运行：


## Kummer rank and cyclotomic compatibility



Put \(s=\sqrt{-11}\), \(\theta=\sqrt{250}\), and choose
\[
U_\pm^2=-44\pm10s,\qquad V_\pm^2=-45\pm10s,\qquad
\xi_\pm=U_\pm+V_\pm.
\]
The two branches are \(\{\pm\xi_\pm,\pm\xi_\pm^{-1}\}\). Use the norm-one unit
\[
\eta=19+6\sqrt{10},\qquad \varepsilon=\eta^5,
\]
and work over \(F=\mathbb Q(s,\theta,U_\pm,V_\pm,\mu_{6125})\), where \(6125=125\cdot49\).

There are separate automorphisms of \(F\) flipping \(U_+\) and \(U_-\), each fixing the other \(U\), both \(V\)'s, \(\theta\), and the roots of unity. Indeed, \(23\) splits in \(\mathbb Q(s)\). The radicands \(U_+^2,U_-^2\) have product \(3036\) and opposite valuation-one primes above \(23\). The base before adjoining the two \(U\)'s is unramified at \(23\): the \(V\)-radicands are units there, with product \(3125\), and the remaining generators are unramified there. Hence those two odd valuations certify independent square classes.

At the prime \(967751\), which splits in \(F\), the three reductions have the following power-test values:

| Exponent | \(\xi_+\) | \(\xi_-\) | \(\eta\) |
|---|---:|---:|---:|
| \((p-1)/5\) | 383152 | 383152 | 531657 |
| \((p-1)/7\) | 685 | 685 | 685 |

Each unit is therefore a nonpower in \(F\) for both primes \(5,7\). To prove independence, apply the \(U_+\) flip to a putative power relation and divide by the original relation. The flip sends \(\xi_+\) to \(-\xi_+^{-1}\), so the result forces its exponent to vanish modulo \(\ell\), for \(\ell=5,7\). The other flip does the same for \(\xi_-\), and the nonpower test then treats \(\eta\).

This gives full Kummer groups \((\mathbb Z/125)^3\) and \((\mathbb Z/49)^3\) over \(F\) for the radicals of \(\xi_+,\xi_-,\eta\). Independence lifts from \(\ell\) to \(\ell^j\) by successively dividing the exponents by \(\ell\), using \(\mu_{\ell^j}\subset F\). In particular, the branch quotient has full Kummer class order \(49\) modulo \(49\)-th powers. Its seventh-power behavior is free to differ between branches after both branches pass the lower power test.

## Compatibility with the frozen congruence

Let \(L\) be the joint Kummer field above, \(B=2M\), \(C=\operatorname{lcm}(8,B,625,343)\), and \(J=F(\mu_C)\). The intersection \(L\cap J\) is exactly \(F\). Here is the field-entanglement check.

The two \(U\)-flips each invert their corresponding radical automorphism, fixing the roots of unity. Their commutators with that automorphism generate its entire odd-order coordinate. For the \(\eta\)-coordinate, use an automorphism fixing \(\mu_{6125}\) and flipping \(\theta\), which sends \(\eta\) to \(\eta^{-1}\). Such an automorphism exists because \(\mathbb Q(\sqrt{10})\) is ramified at \(2\), whereas \(\mathbb Q(\mu_{6125})\) is unramified there. Thus these commutators generate \(\operatorname{Gal}(L/F)\). On the other hand, \(\operatorname{Gal}(J/F)\) is central in \(\operatorname{Gal}(J/\mathbb Q)\), since its restriction to the cyclotomic field is injective. Restricting to \(L\cap J\) kills all the displayed commutators, proving the intersection claim.

The checked prime \(p_0=967751\) gives a Frobenius on \(J\) fixing \(F\). Its congruence modulo \(C\) forces \(p\equiv7\bmod8\), \(\gcd(p-1,B)=350\), \(v_5(p-1)=3\), and \(v_7(p-1)=2\). By the intersection result, combine it with a Kummer automorphism giving the following outputs, with \(n=p-1\):

| Unit \(x\) | \(x^{n/125}\) | \(x^{n/49}\) |
|---|---|---|
| \(\eta\) | \(1\) | \(1\) |
| \(\xi_+\) | \(1\) | \(\zeta_7\) |
| \(\xi_-\) | \(\zeta_5^4\) | \(1\) |

Here \(\zeta_5,\zeta_7\) are primitive roots of unity. These are exactly radical Frobenius outputs at split primes of \(F\). Chebotarev gives positive density for the resulting joint conjugacy class. [Chebotarev theorem statement, Thorner–Zaman §1.1](https://arxiv.org/pdf/1803.02823)

Now \(a=\varepsilon^{2R}\) is a square with trivial high power symbols, and \(g=\varepsilon^B\) lies in \(G_p^{35\cdot350}\). On each branch precisely two of the four signed roots give square quotients by \(a\), since \(-1\) is nonsquare. The prescribed symbols put all four of these square quotients in \(G_p^{350}\). Their exact pairs of refinement values, with exponents \(n/1750\) and \(n/2450\), are
\[
(1,\zeta_7),\quad(1,\zeta_7^{-1}),\quad
(\zeta_5,1),\quad(\zeta_5^{-1},1).
\]
Indeed \(1750/125=14\) and \(2450/49=50\), which give the stated conversions on the respective roots of unity. This proves the mixed signature \((4,2,2,0)\) for the outer, five, seven, and joint root counts. The empty joint test rules out actual membership throughout this prime class. It makes no claim about the weighted tail over all primes.


## Reproduce

From this directory run `python -I -B kummer.py && python -I -B density.py`. The sibling `verify.py` is the frozen #1400 evaluator at `97e535952ed09c24a4bb191fce80ea26f3c8bb20`. A mixed-prime numerical witness was not found; the prime-density conclusion uses Chebotarev plus an exact finite count, not an empirical estimate. The displayed numeric prime is a control only.
