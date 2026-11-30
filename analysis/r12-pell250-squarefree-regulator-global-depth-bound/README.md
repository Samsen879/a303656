# A squarefree regulator bound across Pell-250 depths

Continues #741. The proof excludes every admissible frozen exponent at depths 1–50, not just a finite exponent scan, and gives a squarefree-core restriction at all larger depths. It excludes the discriminant mechanism, not arbitrary representations of t+9.

**在原冻结 Pell-250 轨道上，所有 \(1\le h\le50\) 的整数判别式 \(\Delta\) 都不是平方。** 更一般地，设 \(d\) 是 \(2\cdot79^h-1\) 的平方自由部分。任一平方命中都必须满足
\[
\boxed{\quad
d>\frac{m}{C_h(\log m)^3},
\qquad
C_h=
\begin{cases}
1.1\cdot10^{16},&h\text{ 偶},\\
1.6\cdot10^{17},&h\text{ 奇}.
\end{cases}
\quad}
\]
这给出跨任意深度的排除：偶深度的 \(d\le10^{93}\) 和奇深度的 \(d\le10^{92}\) 全部出局。关键新增是一个精确的辅助 Pell 最小单位定理，它把原来依赖 \(q=79^h\) 的高度压回 \(d\)。整个证明只使用原 \(m=R+Mk\)，保留原九正、47 负及 \(e=73\)。尚无第十个整数坐标。

## 1. 辅助 Pell 方程精确恢复深度

写
\[
2\cdot79^h-1=ds^2,\qquad
e=\begin{cases}2,&h\text{ 偶},\\158,&h\text{ 奇},\end{cases}
\qquad x=79^{\lfloor h/2\rfloor}.
\]
于是 \(ex^2-ds^2=1\)。这里 \(79\nmid d,\ d\equiv1\bmod4,\ d\ge13\)。令 \(\eta>1\) 为 \(\mathbb Q(\sqrt{ed})\) 最大整环的最小范数一单位。则
\[
\boxed{\eta=4\cdot79^h-1+2xs\sqrt{ed}.}
\]

证明如下。所有正解对应 \(\alpha=x'\sqrt e+y'\sqrt d>1\)，其中 \(\alpha^{-1}=x'\sqrt e-y'\sqrt d\)。乘 \(\eta^{\pm1}\) 保持整系数形式，因为最大整环就是 \(\mathbb Z[\sqrt{ed}]\)。把任一 \(\alpha\) 归一到 \(1<\alpha_0<\eta\)。其平方是范数一整单位，所以 \(\alpha_0^2=\eta\)。每个正解均为 \(\alpha_0^n\)，\(n\) 为正奇数。设其 \(\sqrt e\) 系数为 \(x_n\)。则
\[
\frac{x_n}{x_1}
=\alpha_0^{1-n}\frac{\eta^n+1}{\eta+1}\in\mathbb Z.
\]
因此若 \(x_n\) 是纯 \(79\) 幂，\(x_1\) 也是纯 \(79\) 幂，允许 \(x_1=1\)。

在含 \(\sqrt e,\sqrt d\) 的域中，将 79 进赋值归一为 \(v(79)=1\)。由 \(\eta+1=2x_1\sqrt e\,\alpha_0\) 得 \(v(\eta+1)\ge1/2\) 于奇深度。偶深度若 \(x_1=1\)，则 \(d=1\)，与 \(2\cdot79^h-1\equiv-1\bmod79\) 矛盾，所以偶深度同样有 \(v(\eta+1)\ge1\)。二项式提升适用，因为该赋值大于 \(1/78\)。对奇数 \(n\) 得
\[
v_{79}(x_n)=v_{79}(x_1)+v_{79}(n).
\]
若 \(x_n\) 是纯 79 幂，就有 \(x_n\le nx_1\)。但令 \(v=\log\alpha_0\)，则 \(\cosh(2v)=2ex_1^2-1\ge3\)，故对 \(n=2j+1\ge3\)，
\[
x_n/x_1=\cosh(nv)/\cosh(v)>\cosh(2jv)\ge3^j\ge n.
\]
所以 \(n=1\)，定理得证。

这个结论还给出一个精确反查。\(d\bmod8\) 已决定 \(h\) 的奇偶，分别为 \(1\) 或 \(5\)。求相应最大整环的最小范数一单位 \(u+v\sqrt{ed}\) 后，只需测试 \((u+1)/4\) 是否为所需奇偶深度的 79 幂。反向由 \(u^2-edv^2=1\) 得 \((2\cdot79^h-1)/d=(v/(2x))^2\)。因此**每个 \(d\) 至多对应一个深度**，且反查无需分解 \(2\cdot79^h-1\)。

## 2. 同一条实数界覆盖全部深度

沿用 \(q=79^h,\ X=\lambda^m,\ A=(X+X^{-1}+298)/300,\ T=5A/q^2\)，令
\[
N=2q-1,\quad
H=NT+q-3,\quad
D=(q-2)^2+4,\quad
\Delta=NT^2+(N-5)T-1.
\]
假设 \(q^2\mid A\) 且 \(\Delta=L^2\)，取 \(L\ge0\)。则
\[
\xi=H+L\sqrt N,\qquad \xi\bar\xi=D.
\]
在 \(\mathbb Q(\sqrt d)\) 最大整环中，**任取**一个范数一单位 \(\epsilon>1\)，记 \(r=\log\epsilon\)。以最近整数幂归一 \(\xi=\theta\epsilon^j\)，使 \(\lvert\log(\theta/\sqrt D)\rvert\le r/2\)。因此 \(\theta\) 仍为代数整数，两嵌入皆不超过 \(\sqrt D e^{r/2}\)。

取 \(c=N/(30q^2)\)。由
\[
\xi+\bar\xi=c(X+X^{-1})+298c+2(q-3)
\]
以及 \(X>150q^2,\ \xi\ge cX/2,\ \bar\xi=D/\xi\)，直接得到
\[
0<\left|\frac{\theta\epsilon^j}{c\lambda^m}-1\right|
<\frac{120q^2}{\lambda^m},\qquad 0\le j\le161m.
\]
误差非零，因为 \(5\nmid d\)，故 \(\mathbb Q(\sqrt d)\) 与 \(\mathbb Q(\sqrt{10})\) 的交是 \(\mathbb Q\)，而 \(\lambda^m\) 非有理数。

对这三个实代数因子用 Matveev，合成域次数至多四。可取三个高度参数 \(2r,\ 2\log\lambda,\ r+20\log q\)。最后一个由 \(4\,\mathrm h(\theta/c)\le r+12\log q+4\log30\) 得到。定理的系数小于 \(6\cdot10^{12}\)，且 \(1+\log(161m)<(26/25)\log m\) 于全部冻结指数。与上界比较得
\[
\boxed{\quad \frac m{\log m}<3\cdot10^{13}\,r(r+20\log q).\quad}
\]
这条界也可直接使用任意已认证的小单位，无需求最小调节子。 [Matveev 原文](https://www.mathnet.ru/eng/im314)、[实乘积版本，定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

现在取最小范数一单位。对实二次域判别式 \(f\)，类数公式给出其对数至多 \(\sqrt f\,L(1,\chi_f)\le\sqrt f(\log f+2)\)。最后一步由首周期的调和和与其后分部求和得到，尾的绝对值至多一。故 \(r\le2\sqrt d\log d\)。而第 1 节的**最小性**给出 \(\log q<\log\eta\)，可对 \(\eta\) 用同一条类数公式。判别式在偶、奇深度分别为 \(8d,632d\)，于是
\[
\log q<
\begin{cases}
9\sqrt d\log d,&h\text{ 偶},\\
126\sqrt d\log d,&h\text{ 奇}.
\end{cases}
\]
代入即得 \(m<C_h d(\log d)^2\log m\)。对 \(d<m\) 使用 \(\log d<\log m\)，对 \(d\ge m\) 则所报下界自动成立。 [实二次类数公式，式 (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

低深度另有更紧的直接估计。对 \(h\ge2\)，\(d<2q\) 给出 \(r<\sqrt{2q}(5h+3)\) 以及 \(r+20\log q<\sqrt{2q}(6h+3)\)。因此
\[
\frac m{\log m}<6\cdot10^{13}79^h(5h+3)(6h+3).
\]
右侧在 \(h=50\) 时仍小于 \(R/272<R/\log R\)，而 \(m/\log m\) 递增。\(h=1\) 由平方自由核界覆盖。大深度中，若只知道某个认证的 \(s_0^2\mid 2q-1\)，也可用 \(d\le(2q-1)/s_0^2\) 作排除，无须分解剩余部分。

**结论边界。** 这些是对 \(\Delta\) 成平方的排除，因而也排除相应原负号矩阵。一般的 \(t+9\) 两平方表示仍可能绕过 \(\Delta\)。当 \(\Delta\) 真成平方时，上一轮的 \(3q(E\pm iL)/(-1+2i)\) 仍可直接恢复整数坐标。

## 内联复验

标准库脚本核验两个实际冻结指数、两种最小单位、指数 79 的精确提升、所有显式裕量及原 \(e=73\) 证书。实际打印的 \((h,d,k)\) 为 \((1,157,3207)\) 和 \((2,12481,9146904)\)。

```python
from fractions import Fraction
from math import isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p = 79
beta = (39480499, 2496966)

def mul(a, b, D):
    x, y = a
    u, v = b
    return x*u+D*y*v, x*v+y*u

def power(a, n, D, mod=None):
    def step(x, y):
        xy = mul(x, y, D)
        return xy if mod is None else tuple(t % mod for t in xy)
    b = (1, 0)
    while n:
        if n & 1:
            b = step(b, a)
        a = step(a, a)
        n //= 2
    return b

def pell_unit(D):
    a0 = isqrt(D)
    m, den, a = 0, 1, a0
    x0, x, y0, y = 0, 1, 1, 0
    while True:
        x0, x, y0, y = x, a*x+x0, y, a*y+y0
        if x*x-D*y*y == 1:
            return x, y
        m = den*a-m
        den = (D-m*m)//den
        a = (a0+m)//den

def A(k, n):
    y, _ = power(beta, 2*(R+M*k), 250, n)
    return (y*y+74)*pow(75, -1, n) % n

for h, d, factors in ((1, 157, (157,)), (2, 12481, (7,1783))):
    q = p**h
    e = 158 if h % 2 else 2
    x = p**(h//2)
    assert e*x*x-1 == d == prod(factors)
    assert len(set(factors)) == len(factors)
    assert all(all(f%i for i in range(2,isqrt(f)+1)) for f in factors)
    eps = (4*q-1, 2*x)
    assert pell_unit(e*d) == eps
    a, b = power(eps, (p-1)//2, e*d)
    xn = x*a+d*b
    v = h//2+1
    assert xn % p**v == 0 and xn % p**(v+1) != 0 and xn > p**v

    k = 0
    for j in range(2*h):
        n = p**(j+2)
        wanted = 54*q*q if j == 2*h-1 else 0
        digit, = [b for b in range(p) if A(k+b*p**j,n) == wanted]
        k += digit*p**j
    assert A(k,p*q*q) == 54*q*q
    print("native h,d,k:", h,d,k, "auxiliary fundamental unit:", eps)

assert 2**387 < R < 2**388 and 388*7 < 2720
assert Fraction(7,5)*30**6*81*Fraction(7,4)*16*Fraction(12,5) < 6*10**12
assert 4*6*10**12*Fraction(26,25)+1 < 3*10**13
assert 8*9 < 13**2 and 632*9 < 13**4
assert 3**2*8 < 9**2 and 5**2*632 < 126**2
assert 3*10**13*2*(2+20*126) < 16*10**16
assert 3*10**13*2*(2+20*9) < 11*10**15
assert 16*10**16*10**92*272**3 < R
assert 11*10**15*10**93*272**3 < R
assert 2*79**2 > 100**2
assert 6*10**13*79**50*(5*50+3)*(6*50+3)*272 < R

g,n = 1209556,4259**2
assert R%g == 40 and M%g == 0 and power(beta,g,250,n) == (1,0)
z = power(beta,80,250,n)[1]
assert (2*(500*z**4+180*z*z)+73)%n == 4259*4017
print("uniform margins and frozen e=73 verified")
```
