# An actual-window label-averaged colored Boolean sieve bound

Continues #764. This is a strict improvement over the single-root version of this specific sieve, on the two actual low-modulus subcells. It does not improve the currently verified global Boolean exception rate. The common joint label-period distribution is retained rather than multiplying per-prime marginals.

彩色 Gram 筛可以推进到**实际整数窗口上的完整标签二阶矩**。在固定模 \(432\) 子单元 \(4\) 或 \(220\) 内，加入同根交集后，归一化 Boolean 二阶矩的筛上界主常数至少降低
\[
\boxed{\frac{2}{a_*}\frac{234}{527725}}.
\]
\(a_*>0\) 是下文给出的共同筛常数。这个差额只用 \(p=11\) 的精确共根概率。证明控制所有其余共根素数的尾部，保留共享指数周期。它改善的是这套 \(v_p=1\) 筛的上界，尚未改进已验证的例外率。

## 实际整数定理

取 \(B\in\{4,220\}\)，固定 \(a\bmod M\)，其中 \(M=432\cdot343\)、\(a\equiv B\bmod432\)。令 \(\Lambda_{X,B}\) 为所有满足
\[
s=3^c+5^d<X,\qquad s\equiv2\pmod3,\qquad B-s\equiv4\pmod{16}
\]
的指数标签。保留重复数值的标签重数。设 \(\Omega_{X,a}=\{X<n\le2X:n\equiv a\bmod M\}\)，并用真实两平方指示 \(b\) 定义
\[
T_{X,B}(n)=\sum_{\lambda\in\Lambda_{X,B}}b(n-s_\lambda).
\]

对 \(p>7,\ p\equiv3\bmod4\)，令 \(\tau=(p-1)/p^2\)、\(g_*(p)=2\tau/(1-2\tau)\)。用 \(g_0\) 表示只读单根的筛，用 \(g_1\) 表示在 \(v_p(h)=1\) 时也读交集的筛，\(h=t-s\)。其精确局部分母增量为

| \(v_p(h)\) | \(g_0(p,h)\) | \(g_1(p,h)\) |
|---|---:|---:|
| \(0\) | \(g_*(p)\) | \(g_*(p)\) |
| \(1\) | \(\displaystyle\frac{2}{\,p^2(2p-3)/(p-1)^2-2\,}\) | \(\displaystyle\frac1{p-1}\) |
| \(\ge2\) | \(\tau/(1-\tau)\) | \(\tau/(1-\tau)\) |

记 \(R_j=\prod_p(1+g_*(p))/(1+g_j(p,h_p))\)。这里的 \(\mathbb E_B\) **使用共同指数**：\(B=4\) 的相位均匀取 \((c,d)\bmod4\in\{(1,3),(3,1)\}\)，\(B=220\) 取 \(\{(1,1),(3,3)\}\)。每个标签的两个剩余指数是 Haar 坐标。所有素数读取同一组坐标，\(h_p\bmod p^2\) 由实际幂周期确定。

对 \(j=0,1\)，有
\[
\boxed{\displaystyle
\limsup_{X\to\infty}
  \frac{\log X}{|\Lambda_{X,B}|^2}\,
  \mathbb E_{n\in\Omega_{X,a}}T_{X,B}(n)^2
\le \frac{2}{a_*}\mathbb E_B R_j .}
\tag{1}
\]
两个右端有限，且 \(\mathbb E_B(R_0-R_1)\ge234/527725\)。共同常数为
\[
a_*=\frac{2}{\pi}\frac{3-1}{3+1}\frac{7-1}{7+1}
\prod_{\substack{p>7\\p\equiv3(4)}}
 (1+g_*(p))\frac{p-1}{p+1}.
\]

### 实际 CRT 误差

取素数集支持 \(\prod_{p\mid k}p=k\le K=X^\theta\)，其中 \(0<\theta<1/2\) 固定。每个 \(k\) 使用完整的局部张量块。上一轮的 Gram 公式给出精确分母
\[
G_j(K,h)=\sum_{\substack{k\le K\\k\ {\rm squarefree}}}\prod_{p\mid k}g_j(p,h),
\]
只用 \(p>7,\ p\equiv3\bmod4\)。

设 \(\psi_{p,j}\) 是局部最优中心化函数，在通过局部筛的点上值为 \(1\)。不同根时它是两个根函数的平均；两根重合时保留一个读数；恰共根一阶并加入交集时，它是 \(1-p1_{n\equiv s\bmod p}\)。因此 \(g_j(p,h)\psi_{p,j}\) 展开为模 \(p,p^2\) 的等差进程时，系数绝对值之和至多 \(8\)，一致于 \(p,h\)。

最优振幅的绝对系数和遂为 \(O_\epsilon(K^{1+\epsilon})\)，因为第 \(k\) 项至多付 \(8^{\omega(k)}\)。每条实际 CRT 进程的端点误差小于 \(1\)，包括很大的物理模数。平方后得到逐标签对的真实上界
\[
\sum_{n\in\Omega_{X,a}} b(n-s)b(n-t)
\le \frac{X}{M G_j(K,h)}+O_\epsilon(K^{2+\epsilon}).
\tag{2}
\]
所以误差是 \(o(X/\log X)\)。这里使用 \(v_p=1\) 作为必要条件，不需恢复惯性平方尾。

### 共根尾与极限

记 \(L=\log X\)。固定三个指数、让第四个在它的实际模 \(4\) 相位内变化。对任意由筛素数构成的平方自由 \(d\)，\(d\mid h\) 至多容许一个模 \(\operatorname{ord}_d(81)\) 的类。因此，在真实有序标签对上
\[
\Pr_X(d\mid h,\ h\ne0)
\ll \frac1{\operatorname{ord}_d(81)}+\frac1L.
\tag{3}
\]
这是对实际不等式 \(s,t<X\) 的计数。特别地，令 \(S_Y(h)=\sum_{p>Y,p\mid h}1/p\)，则
\[
\mathbb E_X[1_{h\ne0}S_Y(h)]
\ll \frac1{\log(2Y)}+\frac{\log\log X}{L}.
\tag{4}
\]
用到 \(\operatorname{ord}_p(81)\gg\log p\) 和素数的 Chebyshev 界。

还需控制移动 \(h\) 的逆分母。令 \(D(h)=\prod_{p\mid h}(1+3/p)\)，乘积只用筛素数。对每个固定 \(r\)，有 \(\mathbb E_X[1_{h\ne0}D(h)^r]\ll_r1\)。证明先删除 \(p>L^2\)，其倒数和逐点 \(O(1/(L\log L))\)。对剩余素数展开平方自由除子，再用 (3)。端点项为 \(O_r((\log L)^{O_r(1)}/L)\)。主项按阶的二进区间分组：阶至多 \(T\) 的 \(d\) 的素因子都整除 \(\prod_{k\le T}(81^k-1)\)，该整数对数为 \(O(T^2)\)。把素因子在 \(T^3\) 处分开，得到这些 \(d\) 的总权至多 \((\log(2T))^{O_r(1)}\)，乘 \(1/\operatorname{ord}_d(81)\) 后可求和。

全不共根的分母满足 \(G_*(K)\sim a_*\log K\)。其 Dirichlet 级数除以 \(\zeta(1+z)/L(1+z,\chi_4)\) 后，在 \(z=0\) 有绝对收敛的 Euler 修正。对非负系数应用指标 \(1\) 的 Laplace–Stieltjes Tauber 定理即得该渐近。固定有限组局部改动只乘对应的 Euler 比。 [Karamata 定理的标量形式](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/#S3)

为处理移动 \(h\)，将 \(p>Y\) 的局部系数暂换回 \(g_*\)。非负除子展开给出 \(G_*/G_j\le D(h)\)，并且这次替换至多使分母乘 \(e^{3S_Y(h)}\)。由 Cauchy 和 (4)，在 \(L/G_j\) 的平均中，这次替换的误差在 \(X\to\infty\) 后为 \(O((\log Y)^{-1/2})\)。固定 \(Y\) 时，真实指数标签在该有限面板的**共同周期**上趋于均匀。随后令 \(Y\to\infty\)，得到
\[
\mathbb E_X[1_{h\ne0}L/G_j(K,h)]
\longrightarrow \frac1{\theta a_*}\mathbb E_B R_j.
\]
同一数值的标签对有 \(O(L^3)\) 个，单轴版本的筛给均值 \(O(L^{-1/2})\)，所以它们在 (1) 的归一化下消失。最后用 (2)，在取完 \(X\) 极限后令 \(\theta\uparrow1/2\)，得到 (1)。

## 严格差额及其边界

在两个原生相位混合上，\(p=11\) 都给出
\[
\Pr(11\mid h)=13/125,\qquad \Pr(v_{11}(h)=1)=26/275.
\]
模 \(11\) 的两基阶为 \(5,5\)，模 \(121\) 的阶为 \(5,55\)。后一条轴提供均匀的提升位，所以这里的精确一阶概率是 \(10/11\) 乘模 \(11\) 碰撞概率。发生该事件时，\(R_0,R_1\) 的局部因子之差为 \(9/1919\)。其余局部因子均至少为 \(1\)，因此总体差额至少为 \(234/527725\)。

也有一个架构内的上限。每个同根交集的分母增量小于 \(1/(2(p-1)^2)\)。非负展开给出 \(G_1/G_0\le e^{7/400}\)，这里甚至把所有 \(11+4j\) 都算入。更重要的是，**若已读取两个禁例的精确并集**，同一局部读数上分母已是 \(\rho/(1-\rho)\)，其中 \(\rho\) 为并集密度。即使用该模 \(p^2\) 上的全部局部函数，这个值也是最优的。因此交集修正关闭的是单根空间的缺口，不能在相同素数集支持下进一步改善已用精确并集的筛。

## 精确复验

同时重放 \(11,31\) 的联合一阶事件。联合概率与边际乘积不同。

```python
from collections import Counter
from fractions import Fraction as F

phases = {4: ((1,3),(3,1)), 220: ((1,1),(3,3))}

def orbit(a,m):
    out = [1]
    x = a % m
    while x != 1:
        out.append(x)
        x = x*a % m
    return out

def collision(m,B):
    u,v = orbit(81,m),orbit(625,m)
    C = Counter()
    for c,d in phases[B]:
        us = [pow(3,c,m)*x % m for x in u]
        vs = [pow(5,d,m)*y % m for y in v]
        for x in us:
            C.update((x+y)%m for y in vs)
    return F(sum(n*n for n in C.values()),(2*len(u)*len(v))**2)

p,q = 11,31
tau,beta = F(p-1,p*p),F(p-2,p*p)
star = 2*tau/(1-2*tau)
g0,g1 = F(2)/(1/tau+beta/tau**2-2),F(1,p-1)
diff = (1+star)*(1/(1+g0)-1/(1+g1))
print("orders",tuple(len(orbit(a,p)) for a in (81,625)),
               tuple(len(orbit(a,p*p)) for a in (81,625)))
print("local difference",diff)
for B in phases:
    hit = collision(p,B)
    exact = hit-collision(p*p,B)
    other = collision(q,B)-collision(q*q,B)
    joint = (collision(p*q,B)-collision(p*p*q,B)
             -collision(p*q*q,B)+collision(p*p*q*q,B))
    assert exact==(1-F(1,p))*hit
    assert joint!=exact*other
    print(B,hit,exact,exact*diff,joint,exact*other)
```

```text
orders (5, 5) (5, 55)
local difference 9/1919
4 13/125 26/275 234/527725 436/76725 1508/383625
220 13/125 26/275 234/527725 436/76725 1508/383625
```
