# Endpoint projection bounds for growing CRT supports

Continues #773. The strict negative formula is for a projection of the actual signed endpoint error, not for its full residual. It survives full outside Selberg hard support, but is of lower order in the normalized native problem. No new global Boolean exception rate follows.

**结论。** 对原平方自由硬截止 Selberg 平方，端点修正可以在增长的 CRT 支撑上精确投影。即使所读模数远大于实际窗口，只要所读素数及其精度满足下述预算，投影修正仍一致低于筛主阶。模 \(7\) 还有一个逐标签对严格为负的完整外层支撑公式。在 #553 的归一化下，这项修正恰为 \(X^{-1}\) 阶。其余未投影端点误差仍未控制，真实 Boolean 上界没有因此降低。

## 1. 增长 CRT 支撑的端点界

取 \(X=432Z\)，沿用 #553 的有序标签对 \(s=3^c+5^d,\ t=3^{c'}+5^{d'}\le 2X\)。四指数为奇数，\(c,c'\ge3\)，两轴分别不同，\(s\ne t\)，且 \(s\equiv t\bmod16\)。每对在模 \(216\) 的第 \(4\) 单元中有一个活跃进程 \(n=a+432k\)，其中 \(a=4\) 或 \(220\)，实际窗恰为 \(Z\le k<2Z\)。始终保留指数标签重数。 [#553 的实际窗口与归一化](https://github.com/Samsen879/a303656/pull/553/files)

对 \(7\le p\le K,\ p\equiv3\bmod4\)，选任意整数深度 \(r_p\ge1\)。令 \(B_p(k)\) 指示两个余量中至少一个的 \(p\)-赋值属于 \(\{1,3,\ldots,2r_p-1\}\)，\(\rho_p\) 为其周期均值，并置
\[
g_p=\frac{\rho_p}{1-\rho_p},\qquad A_p=\frac{\rho_p-B_p}{1-\rho_p},
\qquad
W(k)=\frac1G\sum_{d\le K}\prod_{p\mid d}A_p(k),\qquad
G=\sum_{d\le K}\prod_{p\mid d}g_p .
\]
两和只取这些素数支撑的平方自由 \(d\)。若两个余量确为两平方，则所有 \(B_p=0\)，因而 \(W^2=1\)。全周期 \(P=\prod_p p^{2r_p}\) 上，\(W^2\) 的均值为 \(\mu=1/G\)。

先冻结每对标签和筛参数，再定义周期端点函数
\[
E(z)=\sum_{z\le k<2z}\bigl(W(k)^2-\mu\bigr).
\]
设 \(\Pi_R\) 是按起点 \(z\bmod R\) 做的条件投影，令 \(R_0=\gcd(R,P)\)。对每个 \(Z\)、每对标签、每组深度及每个 \(R\ge1\)，有
\[
\boxed{
\frac{|\Pi_R E(Z)|}{Z/G}
\le \frac1Z\min\left\{
 R_0,\ 
 \prod_{p\mid R_0}\bigl(1+20\min(r_p,1+v_p(R_0))\bigr)
\right\}.}
\tag{1}
\]
特别地，固定读 \(m\) 个素数、深度为 \(O(\log X)\) 时，右侧为 \(O((\log X)^m/X)\)。读的素数集合也可以增长。只要乘积预算不超过 \(X^{1-\delta}\)，相对修正就是 \(O(X^{-\delta})\)。这些界逐对成立，故可直接对真实有序标签求和。

**证明。** 记 \(P_R\) 为对单点函数 \(k\bmod R_0\) 的投影。周期零均值前缀 \(H\) 满足 \(E(z)=H(2z)-H(z)\)。由于 \(P\) 为奇数，乘 \(2\) 将 \(z\equiv b\bmod R_0\) 的纤维双射到 \(2z\equiv2b\bmod R_0\) 的纤维。投影后的前缀差分于是给出
\[
\Pi_R E(Z)=\sum_{Z\le k<2Z}\bigl(P_R W^2(k)-1/G\bigr).
\tag{2}
\]
这对只读某个素数幂的部分精度同样成立。非负性和整周期相消给出 (1) 中的 \(R_0\) 界。

对于另一界，将 \(B_p\) 写成带符号同余类之和。两根共用 \(p^v\) 以内的同余类，其中 \(v=v_p(t-s)\)。若 \(v<2r_p\) 为奇数，整个共同 \(p^v\) 类均被禁止。若 \(v<2r_p\) 为偶数，则其后的奇赋值层分成两条根。每个赋值层用两个同余类之差表示。整个展开至多 \(4r_p\) 项，每个模 \(p^j\) 至多两项。

投影到 \(p^\alpha\) 后，较深的 \(p^j\) 类变成一个系数为 \(p^{\alpha-j}\) 的 \(p^\alpha\) 类。浅层项与深层几何和给出系数绝对和至多 \(4b_p\)，其中 \(b_p=\min(r_p,1+\alpha)\)。于是 \(P_{p^\alpha}A_p\) 的同类预算至多 \(6b_p\)。再由
\[
A_p^2=g_p+(g_p-1)A_p,\qquad \mathbb EA_p=0
\]
展开 \(W^2\)。每个未读素数必须同时出现在左右除子中，或同时缺席。共同未读除子贡献 \(g(d)\)，其总和至多 \(G\)。每个已读素数的四种左右归属合计预算至多 \(1+20b_p\)。CRT 合并后，每个同余类在真实窗内的计数偏离长度除以模数至多 \(1\)，即得 (1)。这里使用的是固定标签后的目标坐标正交。

## 2. 完整外层支撑上的严格负号

在活跃进程 \(a=220\) 上，令 \(g=g_7\)，并记
\[
H_0=\sum_{\substack{d\le K\\7\nmid d}}g(d),\qquad
H_1=\sum_{\substack{d\le K/7\\7\nmid d}}g(d),\qquad G=H_0+gH_1.
\]
共同外层除子的正交性给出精确公式
\[
P_7W^2(k)=
\frac{H_0-H_1+H_1(1+g)^2\,\Pr(B_7=0\mid k\bmod7)}{G^2}.
\tag{3}
\]
其中 \(H_0-H_1\) 来自因硬截止而无法加上 \(7\) 的除子。其余除子的低位因子是 \((1+A_7)^2\)。

奇次 \(3\) 幂和奇次 \(5\) 幂模 \(7\) 均只取 \(\{3,5,6\}\)，所以原生标签永远非零模 \(7\)。而 \(k\equiv5\bmod7\) 时 \(220+432k\equiv0\bmod7\)，两条根均不命中。当 \(Z\equiv6\bmod7\)，真实窗除去完整周期后恰遍历除 \(5\) 外的六个余类。因此对该单元内**每个**原生标签对、每组外层深度，以及每个 \(K\ge7\)，
\[
\boxed{\Pi_7E_{s,t}(Z)=-\frac{g(1+g)H_1}{G^2}<0.}
\tag{4}
\]
特别地，外层仍含所有 \(d\le K\) 的原硬截止支持。

**原生标签平均的尺度。** 取 \(\log K\sim \tfrac12\log X\)，并让每个固定 \(p\) 的 \(r_p\to\infty\)。令 \(L=\log X,\ M_X=L^2/(\log3\log5)\)，\(h=|t-s|/4\)，\(\Gamma(h)=\prod_{p\ge7,\ p\equiv3(4)}\sum_{j\le v_p(h)}p^{-j}\)。记 \(g_{7,\infty}\) 为 \(g_7\) 的无限精度值。则
\[
\lim_{\substack{X=432Z\to\infty\\ Z\equiv6\ (7)}}
\frac{L}{M_X^2}\sum_{(s,t):\,a=220}\Pi_7E_{s,t}(Z)
=-\frac{\pi}{32}\,\mathbb E_{\rm sh}\!\left[\Gamma(h)g_{7,\infty}(h)\right].
\tag{5}
\]
这里 \(\mathbb E_{\rm sh}\) 对四个完整共享指数坐标取平均。乘积中 \(7\) 的因子化简后为 \((1+7^{-v_7(h)})/6\)，故右侧严格为负。再除以真实切片大小 \(2Z\)，即得 #553 归一化中精确的 \(X^{-1}\) 阶。

为核对 (5) 的极限顺序，先采用两根分离、无限深度的比较权 \(g_p^*=2/(p-1)\)。其非负 Euler 级数除以 \(\zeta(1+w)/L(1+w,\chi_4)\) 后，在 \(w=0\) 的乘积为 \(1/4\)，分别来自 \(2\) 和删去的 \(3\)。故比较分母为 \((1/\pi+o(1))\log K\)。固定低素数的权重修改产生有限乘积 \(\Gamma_{\le Y}\)。其余行的相对比较损失受 \(\prod_{p>Y}(1+O(p^{-3})+O(p^{-1})\mathbf1_{p\mid h})\) 控制。这个尾在原生平均上趋于零，且比较分母比值的二阶矩有界。具体地，展开平方自由除子权 \(C^{\omega(e)}/e\)，固定三个指数后，第四个指数的命中比例为 \(O(\operatorname{ord}_e(9)^{-1}+L^{-1})\)。按阶数分组，阶数 \(\le T\) 的素因子均来自 \(\prod_{j\le T}(9^j-1)\)，其权重和至多是 \(\log(2T)\) 的固定幂。对 \(e>\exp(\log^2(2L))\) 用 Rankin 权支付 \(L^{-1}\) 端点项的剩余尾。这与 #553 的除子尾证明相同，适用于任意固定 \(C\)。由此可先固定 \(Y\)，取 \(X\to\infty\)，再提高 \(Y\)。 [非负 Tauberian 输入，Nowak 引理 2](https://arxiv.org/pdf/math/0410010) [#553 的共享标签除子尾](https://github.com/Samsen879/a303656/pull/553/files)

最后，\(H_0-H_1\) 由比较分母在 \((K/7,K]\) 的增量控制，为 \(o(L)\)。(4) 等于 \(-g/G+g(H_0-H_1)/G^2\)，后项在 (5) 的归一化下由上述二阶矩控制为 \(o(1)\)。模 \(16\) 的标签奇偶相位与完整惯性周期分离，因为 \(9,25\) 在每个惯性素数幂处的阶均为奇数。\(a=220\) 因此占全体有序指数标签对的渐近比例 \(1/64\)，给出 (5) 的常数。

## 独立复验

用 `python -` 运行下列标准库代码。它保留 \(K=8192\) 的全部外层支持，以字面模 \(7^4\) 计数独立检查 (3)。同一对标签在第二个实际窗给出等量正修正。

```python
from fractions import Fraction as F
from math import isqrt

Z = 2**80
Z += (6-Z) % 7
K, a = 8192, 220
s, t = 3**3+5**19, 3**17+5**21
assert max(s,t) < 432*Z and s % 16 == t % 16 == 8
assert (a-s) % 16 == (a-t) % 16 == 4
assert s % 7 and t % 7 and (a+432*5) % 7 == 0

def prime(p):
    return all(p % d for d in range(2,isqrt(p)+1))

def val(x,p):
    j = 0
    while x % p == 0:
        x //= p
        j += 1
    return j

def atoms(p,r):
    v = val(t-s,p)
    def layer(z,j):
        return [(1,z,p**j),(-1,z,p**(j+1))]
    out = [term for j in range(1,min(v,2*r),2) for term in layer(s,j)]
    if v < 2*r:
        if v % 2:
            out.append((1,s,p**v))
        else:
            for j in range(v+1,2*r,2):
                out += layer(s,j) + layer(t,j)
    return out

low = atoms(7,2)
rho = sum(F(c,d) for c,z,d in low)
g = rho/(1-rho)
outer = [p for p in range(11,K+1,4) if prime(p)]
weights = {1:F(1)}
for p in outer:
    density = sum(F(c,d) for c,z,d in atoms(p,1))
    gp = density/(1-density)
    weights.update({d*p:w*gp for d,w in weights.items() if d*p <= K})
H0 = sum(weights.values())
H1 = sum(w for d,w in weights.items() if 7*d <= K)
G = H0+g*H1

def hit(x):
    return any(x % 7**j == 0 and x % 7**(j+1) != 0 for j in (1,3))

def projected(k):
    fail = sum(F(c*7,d) for c,z,d in low if (a+432*k-z) % 7 == 0)
    count = sum(hit(a+432*j-s) or hit(a+432*j-t)
                for j in range(k % 7,7**4,7))
    assert fail == F(count,7**3)
    return (H0-H1+H1*(1+g)**2*(1-fail))/G**2

assert sum(projected(k) for k in range(7)) == 7/G

def endpoint(z):
    b = z % 7
    return sum(projected(k)-1/G for k in range(b,2*b))

E = endpoint(Z)
assert E == -g*(1+g)*H1/G**2 < 0
assert endpoint(Z+2) == -E > 0
print(432*Z, 432*(Z+2), val(t-s,7))
print(len(outer), len(weights), rho)
print(-E*10**12//1, -E*G*10**12//1)
```

```text
522255954073519803473068896 522255954073519803473069760 3
516 726 43/343
42877836849 121974292068
```

式 (1) 划出了有限坐标端点投影的主阶障碍。即使把 (4) 的负号逐对保留下来，所得总收益仍只有 \(X^{-1}\) 阶。若要改变 Boolean 主系数，需要控制 \(E-\Pi_R E\)，或证明能在实际标签上读到超出 (1) 次主阶预算的联合坐标并取得净负号。这两步仍开放。
