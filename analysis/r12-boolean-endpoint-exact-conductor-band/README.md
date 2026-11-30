# Separate the full low-conductor Boolean endpoint band

Exact Fourier doubling orbits and an O(Y log^2 Y/G) band bound on original Selberg endpoint. Two true opposite-sign windows replayed; high conductors and leading Boolean bound remain open.

**整个近 \(\sqrt X\) 的导子带可以从真实端点余项中剥离。** 对原硬截止 Selberg 平方，任取 \(R\) 和任意一组精确导子 \(q\le Y\)，其中未被 \(\Pi_R\) 读到的端点贡献之和，逐原生标签对绝对值至多 \(O(Y\log^2(2Y)/G)\)。在 #553 的实际切片归一化下，取 \(Y=X/(\log X)^{2+\varepsilon}\) 已是 \(o(1)\)。单个 \(q\asymp\sqrt X\) 仍能在真实窗上产生两种符号，且各有 \(\gg 1/G\) 的无限原生例。整体 Boolean 主系数的缺口仍在更高导子。

## 1. 精确导子与倍增轨道

沿用 #553 的有序 \(3/5\) 标签对。在 \(X=432Z\)、目标 \(n\equiv4\bmod216\) 上，每对标签的活跃进程是 \(n=a+432k\)，\(a\in\{4,220\}\)，真实窗口为 \(Z\le k<2Z\)。四指数均为奇数，两个 \(3\) 幂指数至少为 \(3\)，两轴分别不同，两个标签数值不同，且 \(s\equiv t\bmod16\)。 [#553 的标签、进程和归一化](https://github.com/Samsen879/a303656/pull/553/files)

对 \(7\le p\le K,\ p\equiv3\bmod4\)，取任意深度 \(r_p\ge1\)。令 \(B_p(k)\) 指示两个余量至少一个的 \(p\)-赋值属于 \(1,3,\ldots,2r_p-1\)，\(\rho_p\) 为其周期均值。记
\[
g_p=\frac{\rho_p}{1-\rho_p},\qquad
A_p=\frac{\rho_p-B_p}{1-\rho_p},\qquad
W=\frac1G\sum_{d\le K}A_d,\qquad G=\sum_{d\le K}g(d).
\]
两和仅取上述素数支撑的平方自由除子，\(A_d=\prod_{p\mid d}A_p\)。固定一对标签和所有筛参数，置 \(P=\prod p^{2r_p}\)、\(F=W^2-1/G\)。端点为 \(E(z)=\sum_{z\le k<2z}F(k)\)。

写 \(F_q,E_q\) 为精确导子 \(q\mid P\) 的部分，\(q>1\)。对 \((j,q)=1\)，记 \(e(x)=\exp(2\pi i x)\)。以下恒等式在真实端点 \(z=Z\) 成立：
\[
\widehat H_q(j)=\frac{\widehat F_q(j)}{e(j/q)-1},
\qquad
\widehat E_q(j)=\widehat H_q(2^{-1}j)-\widehat H_q(j),
\qquad
E-\Pi_R E=\sum_{\substack{q\mid P\\q\nmid R}}E_q.
\tag{1}
\]
这里 \(H_q\) 是 \(F_q\) 的周期前缀，\(E_q(z)=H_q(2z)-H_q(z)\)。倍增保留精确导子。在每条频率轨道 \(j,2j,\ldots,2^{d-1}j\bmod q\) 上，沿轨道取离散 Fourier 基，倍增差分的特征值为 \(e(\ell/d)-1\)，其中 \(0\le\ell<d\)。所以每条轨道的系数和精确为零。对起点轨道也有 \(\sum_{\nu=0}^{d'-1}E_q(2^\nu z)=0\)，其中 \(d'\) 是该起点的轨道长度。频率恒等式可以按任意固定的真实标签权线性汇总，保留共同指数相位。

## 2. 完整导子带的统一界

对每对标签、任意 \(K,r_p,Z,R\)，以及任意集合 \(\mathcal C\subseteq\{q:q\mid P,\ q\nmid R,\ 1<q\le Y\}\)，有
\[
\boxed{\quad
\sum_{q\in\mathcal C}|E_q(Z)|
\ll \frac{Y\log^2(2Y)}{G}.
\quad}
\tag{2}
\]
常数与所读模数、筛深度和标签无关。

**证明。** 对 \(q=\prod p^{b_p}\)，精确导子投影在 \(p\mid q\) 处是 \(P_{p^{b_p}}-P_{p^{b_p-1}}\)，在其余位置取均值。每个 \(B_p\) 有一个带符号的同余类展开，每个模 \(p^j\) 至多两项。具体做法是将每个奇赋值层写成两个同余类之差。两根在 \(v=v_p(t-s)\) 前共用各层，若 \(v<2r_p\) 为奇数则整个共同 \(p^v\) 类被禁，若 \(v<2r_p\) 为偶数则之后分成两条根。

投影差分消去 \(j<b_p\) 的全部项。对 \(j\ge b_p\)，原模 \(p^j\) 的同余类投影为
\[
p^{b_p-j}\left(\mathbf1_{k\equiv u\bmod p^{b_p}}
       -p^{-1}\mathbf1_{k\equiv u\bmod p^{b_p-1}}\right).
\]
因此 \((P_{p^{b_p}}-P_{p^{b_p-1}})A_p\) 的同余类展开系数绝对和至多
\[
\frac{2(1+1/p)}{(1-1/p)(1-\rho_p)}.
\]
在 \(W^2\) 中，未读素数只能同时出现在左右除子中或同时缺席，共同除子权的总和至多 \(G\)。已读素数可以只在左、只在右或同时出现。由 \(A_p^2=g_p+(g_p-1)A_p\)，这三种归属的系数总预算至多 \(3\)。这些估计保持原硬截止 \(d,e\le K\)，只在取绝对上界时放宽归属计数。每个 CRT 同余类的真实窗口计数误差至多 \(1\)，结合 \(\rho_p\le2/(p+1)\) 得
\[
|E_q(Z)|\le\frac{u(q)}G,\qquad
u(p^b)=6\left(\frac{p+1}{p-1}\right)^2\quad(b\ge1)
\]
对 \(p\ge7,\ p\equiv3\bmod4\) 成立。令 \(u\) 在含其他素数的整数上为零，在允许支撑上乘法延伸。

为求和，\(u\) 的 Euler 级数与 \((\zeta(s)/L(s,\chi_4))^3\) 的商在实轴 \(s\downarrow1\) 有界。允许素数处的一阶项为 \(6p^{-s}+O(p^{-s-1})\)，其余误差绝对可和。取 \(s=1+1/\log Y\) 即得 \(\sum_{n\le Y}u(n)/n\ll\log^3(2Y)\)。再按 \(n\) 的素数幂分解 \(\log n\)，用 \(\sum_{p^b\le x}b\log p\ll x\)，得到
\[
\sum_{n\le Y}u(n)\log n\ll Y\sum_{m\le Y}\frac{u(m)}m.
\]
在 \(n>\sqrt Y\) 除以 \(\tfrac12\log Y\)，小 \(n\) 直接用调和权界，得到 (2)。

**真实原生平均。** 若 \(\log K\asymp\log X=L\)，令 \(M_X=L^2/(\log3\log5)\)。比较权 \(g_p^*=2/(p-1)\) 的分母为 \((1/\pi+o(1))\log K\)。逐行比较有 \(g_p^*-g_p=O(p^{-3})\) 当 \(p\nmid(s-t)\)，共根时至多 \(3/p\)。故 \(L/G\) 受常数乘 \(\prod_{p\mid(s-t),\,p\ge7,\ p\equiv3(4)}(1+3/p)\) 控制。#553 的共享指数除子尾给出该乘积在有序标签对上的有界平均。因此将 (2) 对真实标签求和，再乘 \(L/(2ZM_X^2)\)，得到
\[
O\!\left(\frac{Y\log^2(2Y)}{X}\right).
\]
整个 \(q\asymp\sqrt X\) 带的贡献因此是 \(O(X^{-1/2}\log^2 X)\)。这个界也允许按标签对选择不同的导子子集。 [#553 的共享指数除子尾](https://github.com/Samsen879/a303656/pull/553/files) [非负 Tauberian 输入，Nowak 引理 2](https://arxiv.org/pdf/math/0410010)

## 3. 近 \(\sqrt X\) 的原生异号族

固定 \(a=220,\ s=3^3+5^3=152,\ t=3^5+5^5=3368\)。对任意 \(p>4000,\ p\equiv3\bmod4\) 的素数，取 \(q=p^2,\ K=q,\ r_p=1\)。其他行保留完整硬截止，深度任意。令 \(u_s,u_t\) 为活跃进程的两根模 \(q\) 地址，\(N_m(Z)\) 为在 \([Z,2Z)\) 中对这两根模 \(m\) 的命中总数。原权给出
\[
E_q(Z)=
\underbrace{\frac{(1+g_p)}{G^2(1-\rho_p)}
\sum_{\substack{d\le K/p\\p\nmid d}}g(d)}_{C_p>0}
\bigl(N_q(Z)-N_p(Z)/p\bigr).
\tag{3}
\]
其中求和截在 \(K/p\)，来自同时保留 \(p\) 行与共同外层除子的精确支持。两根的固定差使分母比较一致，故 \(C_p\asymp1/G\)。

写 \(Z=\lfloor q/432\rfloor q+z\)，所以 \(X=q^2+O(q)\)。去掉完整周期后，只需读 \([z,2z)\)。两根地址分别形如 \((-17+bq)/108\) 和 \((787+b'q)/108\)，其中 \(1\le b,b'\le107\)。它们均在 \([q/216,(1-1/216)q]\)。取 \(z_-=\lfloor q/864\rfloor\)，无模 \(q\) 命中，且 \(N_p/p\) 的剩余部分至少为 \(2z_-/q-2/p>1/1000\)。取 \(z_+=\lfloor u_s/2\rfloor+1\)，有模 \(q\) 命中，而 \(N_p/p\) 的剩余部分至多为 \(2z_+/q+2/p<1-1/1000\)。故两窗分别有 \(E_q<-C_p/1000\) 与 \(E_q>C_p/1000\)。任何 \(q\nmid R\) 的读模都会保留这个分量。

下面的标准库复验独立用真实根进程核对楼层计数，输出 \(E_q/C_p\)。

```python
from fractions import Fraction as F
from math import isqrt

p = 4003
assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
q, a = p*p, 220
s, t = 3**3+5**3, 3**5+5**5
assert s % 16 == t % 16 == 8
roots = [((v-a)*pow(432,-1,q)) % q for v in (s,t)]
assert len({r % p for r in roots}) == 2

def count(lo, hi, r, m):
    return (hi-1-r)//m - (lo-1-r)//m

for z in (q//864, roots[0]//2+1):
    Z = (q//432)*q+z
    X = 432*Z
    assert t < X < a+432*Z <= a+432*(2*Z-1) <= 2*X
    np = sum(count(Z,2*Z,r,p) for r in roots)
    nq = sum(count(Z,2*Z,r,q) for r in roots)
    pp = qq = 0
    for v in (s,t):
        r = ((v-a)*pow(432,-1,p)) % p
        first = r+(Z-r+p-1)//p*p
        for k in range(first,Z+z,p):
            assert (a+432*k-v) % p == 0
            pp += 1
            qq += (a+432*k-v) % q == 0
    cycles = Z//q
    assert (np,nq) == (pp+2*p*cycles,qq+2*cycles)
    print(p,q,X,roots,pp,qq,F(p*nq-np,p))
```

```text
4003 16024009 256764626081568 [4302743, 2522305] 10 0 -10/4003
4003 16024009 256765547462400 [4302743, 2522305] 1075 2 6931/4003
```

这次剥离覆盖按**精确导子**计的整个范围，包括含素数幂的导子。改变总体 Boolean 主系数仍需对 \(q>X/(\log X)^{2+\varepsilon}\) 的实际有符号总和给出新估计。轨道零和与逐项窗口异号分别说明了该估计可以利用的恒等式，以及逐导子统一符号的局限。
