# Recovering Pell-250 coordinates and bounding fixed-depth discriminant hits

Continues #737. This is a sufficient discriminant test for ten positive offsets, not a necessary test for an arbitrary sum-of-two-squares representation. The unrestricted-depth problem remains open. Executable controls and an independent direct small-matrix enumeration accompany the proof.

在原冻结 Pell-250 轨道上，**只要 \(\Delta\) 是整数平方，就能直接恢复 \(t+9\) 的整数两平方坐标**，无需因数分解，也无需先找到原负号矩阵的坐标。我另外证明了两条范围明确的障碍：

- 任意固定代数系数的有理式 \(F(q,X)\)，在 \(q=79^h,\ X=\lambda^m\) 上至多有限次给出 \(\sqrt\Delta\)。
- 对每个固定的 \(h\ge1\)，即使允许平方根完全不受公式约束，原轨道也只有有限多个 \(m\) 能使 \(\Delta\) 成平方，且可用实对数下界有效地界定 \(m\)。该界依赖 \(h\)。

仍未找到冻结轨道上的第十个正项，也未排除 \(h\) 无界时出现整数平方。

## 1. 整数平方如何给出实际坐标

沿用冻结指数 \(m=R+Mk\)，令
\[
\beta=39480499+2496966\sqrt{250},\qquad \lambda=\beta^4,\qquad
X=\lambda^m.
\]
写 \(\beta^{2m}=Y+Z\sqrt{250}\)，则
\[
U=Z/3,\quad A=1+30U^2=\frac{X+X^{-1}+298}{300},\quad
B=5A-4,\quad t+9=9AB.
\]
在所考查的深度令 \(q=79^h,\ a=A/q^2\in\mathbb Z_{>0},\ T=5a,\ N=2q-1\)。设
\[
\Delta=NT^2+(N-5)T-1,\qquad E=(q-1)T-1.
\]
直接展开得到
\[
\boxed{E^2+\Delta=5aB}.
\]
冻结轨道上 \(A\equiv1\bmod5\)，故右侧的 5 赋值恰为一。若 \(\Delta=L^2\)，在 \(E\pm iL\) 中恰有一个被 \(\pi=-1+2i\) 整除。取该符号，就得到实际坐标
\[
\boxed{\quad t+9=\left|\,3q\,\frac{E\pm iL}{-1+2i}\,\right|^2.\quad}
\]
也就是说，整数判别式一旦命中，即可直接交付第十个坐标。对原九正、47 负的继承只用同一个 \(m=R+Mk\)。下方重放另核 \(v_{4259}(2t+73)=1\)。

原负号矩阵还能单独精确判定。记
\[
G=\begin{pmatrix}q&10-2q\\ 2q-2&q+4\end{pmatrix}.
\]
若 \(w=Gz\)、\(|z|^2=a\)、\(|w|^2=B\)，把坐标视为高斯整数，则
\[
E\pm iL=\pi\bar z\bar w.
\]
验证时置 \(x_1=x+3y,\ y_1=3x-y,\ d=q-2\)，其中 \(z=x+iy\)。由矩阵得
\[
w_1+w_2=dy_1+4x_1,\qquad w_2-w_1=dx_1.
\]
两条范数等式再给出 \(x_1(dy_1+2x_1)=E\)，恰是 \(\pi\bar z\bar w\) 的实部。

反过来，取上述可被 \(\pi\) 整除的 \(\gamma=E\pm iL\)，计算一次高斯 gcd \(g=\gcd(a,\gamma)\)。冻结轨道上 \(a\) 为奇数，\(\gcd(a,5B)=1\)，且 \(E\equiv-1\bmod a\)。因此每个 \(p\mid a\) 在高斯环中只有一个方向能整除 \(\gamma\)，其指数恰为 \(v_p(a)\)。于是 \(|g|^2=a\)。对四个高斯单位 \(u\)，检查
\[
\bar z=ug,\qquad \bar w=\gamma/(\pi ug),\qquad w=Gz.
\]
这四次检查对原矩阵条件必要且充分。

## 2. 高阶项分组给出的全族障碍

**有理式障碍。** 对每个实数 \(q\ge16\)，把 \(X\) 暂作变量，
\[
\mathscr D_q(X)=F_q\!\left(\frac{X+X^{-1}+298}{60q^2}\right),
\qquad F_q(s)=Ns^2+(N-5)s-1.
\]
\(F_q\) 的两根一负一正，且 \(F_q(5/q^2)<50/q^3+10/q-1<0\)。两根所要求的 \(X+X^{-1}\) 分别小于 \(-2\) 和大于 \(2\)。因此 \(\mathscr D_q\) 有四个不同的简单零点。任意非恒定有理代换 \(X=f(v)\) 若使它成为平方，这四个零点的所有原像都须有偶重数。每个零点至少贡献 \(\deg(f)/2\) 的分歧，总量至少 \(2\deg(f)\)，与 Riemann–Hurwitz 的 \(2\deg(f)-2\) 矛盾。即使允许复系数，这个障碍仍成立。

甚至离开函数恒等式，固定有理式 \(F(q,X)\) 也不能在无穷多个原生点给出平方根。若能，清分母后会得到非零多项式 \(P(79^h,\lambda^m)\) 的无穷多个零点。深度有界时，四个简单零点已排除任何有定义的恒等专门化。对 \(h,m\) 都无界的子序列，取 \(h/m\) 的极限。若它是 \(0,\infty\)，或相应权重只有一个最大单项式，该单项式支配其余项。剩下的情形中，把同权最高项整体提出，余下
\[
F_0(79^{uh}\lambda^{vm})=O(e^{-cm}),
\qquad u>0,\quad v<0,\quad c>0,
\]
其中 \(F_0\) 是常数项非零的固定多项式。它的自变量只能指数逼近某个固定正代数根。Matveev 的实乘积下界对非零误差给出 \(m^{-C}\) 级下界。精确相等至多一次，因为 \(79\) 与 \(\lambda\) 乘法独立，对二次共轭取范数即可验证。这排除了固定公式的无穷命中。 [Matveev 原文](https://www.mathnet.ru/eng/im314)、[实乘积形式，定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

**固定深度的任意平方根。** 完成平方后有另一条精确恒等式
\[
H^2-N\Delta=D,\qquad H=NT+q-3,\qquad D=(q-2)^2+4.
\]
固定 \(h\) 时，若 \(\Delta=L^2\)，取 \(L\ge0\)。在 \(\mathbb Z[\sqrt N]\) 取一个范数一单位 \(\epsilon>1\)，可由连分数求得。将 \(H+L\sqrt N=\theta\epsilon^j\) 归一到 \(\sqrt D\le\theta<\epsilon\sqrt D\)。由于共轭为 \(D/\theta\)，两个整数系数都有显式界，只需有限多个 \(\theta\)。对每个 \(\theta\)，两序列的精确比较是
\[
\theta\epsilon^j+\bar\theta\epsilon^{-j}
=c(X+X^{-1})+298c+2(q-3),\qquad c=\frac{N}{30q^2}.
\]
这给出 \(j=O_h(m)\) 和
\[
0<\left|\frac{\theta\epsilon^j}{c\lambda^m}-1\right|=O_h(\lambda^{-m}).
\]
非零性来自两字段不同：\(N\equiv-1\bmod79\) 故 \(N\) 非平方，而 \(5\nmid N\) 故 \(\mathbb Q(\sqrt N)\ne\mathbb Q(\sqrt{10})\)。同一个实乘积下界给出固定 \(h\) 的有效有限性。这里没有计算各深度的具体上界，也没有得到对无界 \(h\) 足够强的统一界。

## 3. 邻平方的精确边界和对照

当 \(q\ge16,\ T\ge N/2\) 时，\(\sqrt\Delta\) 与 \(H/\sqrt N\) 的距离
\[
\frac{D}{N(H/\sqrt N+\sqrt\Delta)}
\]
严格小于一。若 \(N\) 非平方，唯一须测试的整数是 \(L_*=\operatorname{isqrt}(H^2\mathbin{//}N)\)。这覆盖原负号矩阵的所有冻结命中：由 \(V=-5y,\ W=2y-x\) 得
\[
V^2-NW^2=-1,\qquad T=V^2+4VW+5W^2>(\sqrt N-2)^2\ge N/2
\]
，其中最后一步对原生 \(q\ge79\) 成立。

这个邻区间可以任意窄，仍不能判定矩阵条件。离轨对照取 \(q=161\)，设 \(C_0=163+2\sqrt{321}\) 和
\[
\Xi_j=(1763+98\sqrt{321})(215+12\sqrt{321})^{2140j}.
\]
其范数恒为 \(D\)。单位幂模 \(200N\) 为一，故每个 \(j\ge0\) 的实部都产生整数 \(a\equiv1\bmod40\)，并精确命中邻平方。若原矩阵成立，展开 \(C_0(V+W\sqrt N)^2\) 得其实部等于 \(H\)、范数为 \(D\)，所以 \(\Xi_j/C_0\) 或 \(\Xi_j/\bar C_0\) 必为整系数。两者在 \(j=0\) 的实分子模 \(D\) 分别为 \(22173,21580\)，且乘单位保持非整性。**这整个离轨族有标量范数，原矩阵却始终失败。**

原生反控则是已知的 \(h=330\) 块。下方从固定 \(R,M\) 独立恢复一个 \(v_{79}(A)=660\) 的实际 \(k\)。在该深度，\(6449\mid N\)，原冻结指数恒给出 \(a\equiv6026\bmod6449\)。因为 \(25a+1\equiv2324\) 非平方且 \(-1\) 是平方，\(\Delta\equiv-(25a+1)\) 非平方。此处 \(T>N/2\)，所以严格邻平方区间也确实适用。反控的结论限于判别式与原矩阵，实际 \(t+9\) 的一般范数状态仍开放。

## 标准库重放

保存为 `replay.py`，运行 `python replay.py`。实际输出三行，分别确认 \(q=201\) 的矩阵正控、\(q=161\) 的离轨区别，以及原生深度 330 和 \(e=73\)。

```python
from math import isqrt
from hashlib import sha256

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(z, w, d=-1):
    x, y = z
    u, v = w
    return x*u+d*y*v, x*v+y*u

def power(z, e, d, mod=None):
    def step(a, b):
        out = mul(a, b, d)
        return out if mod is None else tuple(v % mod for v in out)
    a = (1, 0)
    while e:
        if e & 1:
            a = step(a, z)
        z = step(z, z)
        e //= 2
    return a

def norm(z):
    return sum(t*t for t in z)

def conj(z):
    return z[0], -z[1]

def divide(z, w, rounded=False):
    n = norm(w)
    a, b = mul(z, conj(w))
    if rounded:
        return (2*a+n)//(2*n), (2*b+n)//(2*n)
    if a % n == b % n == 0:
        return a//n, b//n

def ggcd(z, w):
    while norm(w):
        a, b = mul(w, divide(z, w, rounded=True))
        z, w = w, (z[0]-a, z[1]-b)
    return z

def recover(q, a):
    T, N, B = 5*a, 2*q-1, 5*q*q*a-4
    E = (q-1)*T-1
    delta = N*T*T+(N-5)*T-1
    L = isqrt(delta)
    assert E*E + delta == 5*a*B
    if L*L != delta:
        return None, set()
    pi = (-1, 2)
    gamma, = [(E, l) for l in (L, -L) if divide((E, l), pi) is not None]
    total = divide(gamma, pi)
    pair = tuple(3*q*t for t in total)
    assert norm(pair) == 9*q*q*a*B
    g = ggcd((a, 0), gamma)
    assert norm(g) == a
    pairs = set()
    for u in ((1,0), (0,1), (-1,0), (0,-1)):
        gz = mul(u, g)
        z, w = conj(gz), conj(divide(total, gz))
        x, y = z
        if w == (q*x+(10-2*q)*y, (2*q-2)*x+(q+4)*y):
            assert norm(z) == a and norm(w) == B
            pairs.add((z,w))
    return pair, pairs

pair, pairs = recover(201, 97)
assert pair == (-9353133, -24568632)
assert ((-9,-4), (-241,-4420)) in pairs and len(pairs) == 2
print("q=201: exact matrix and scalar coordinates")

q, N, D, seed, eps = 161, 321, 25285, (1763,98), (215,12)
assert eps[0]**2-N*eps[1]**2 == 1
assert seed[0]**2-N*seed[1]**2 == D == (q+2)**2-4*N
assert power(eps,2140,N,200*N) == (1,0)
assert [((q+2)*1763+j*2*N*98)%D for j in (-1,1)] == [22173,21580]
for j in (0,1):
    H,L = mul(seed,power(eps,2140*j,N),N)
    T,r = divmod(H-(q-3),N)
    assert r == 0 and T % 200 == 5
    assert L == isqrt(H*H//N) and H*H-N*L*L == D
    pair,pairs = recover(q,T//5)
    assert pair is not None and not pairs
print("q=161: exact scalar coordinates, no prescribed matrix pair")

beta = (39480499,2496966)
def pell(e,n):
    return power(beta,e,250,n)

assert beta[0]**2-250*beta[1]**2 == 1
assert pell(2*R,120)[1]%6 == 0 and pell(2*M,120) == (1,0)
p,h,ell = 79,330,6449
q = p**h
assert all(ell % j for j in range(2,isqrt(ell)+1))
assert (2*q-1)%ell == 0 and pell(2*M,ell) == (1,0)
y,z = pell(2*R,ell)
a = ((1+30*(z*pow(3,-1,ell))**2)*pow(q,-2,ell))%ell
assert (y,z,a) == (1183,3675,6026)
assert pow((25*a+1)%ell,(ell-1)//2,ell) == ell-1
# T > 2^R/(60*q*q) > q > (2*q-1)/2.
assert R > 21*h+8

n = p*q*q
inv75 = pow(75,-1,n)
def A79(point):
    return (point[0]**2+74)*inv75 % n
def advance(point,step,digit):
    return tuple(x%n for x in mul(point,power(step,digit,250,n),250))

point,step = pell(2*R,n),pell(2*M,n)
assert A79(point)%p == 0 and tuple(x%p for x in step) == (1,0)
assert (A79(advance(point,step,1))-A79(point))%(p*p) == 13*p
k,place = 0,1
for depth in range(1,2*h+1):
    num,rem = divmod(A79(point),p*place)
    assert rem == 0
    target = 54 if depth == 2*h else 0
    digit = (target-num)*pow(13,-1,p)%p
    k += place*digit
    point = advance(point,step,digit)
    step = power(step,p,250,n)
    place *= p
assert A79(pell(2*(R+M*k),n)) == 54*q*q
assert sha256(str(k).encode()).hexdigest() == (
    "8c3f9d70e90d1402adb998c675c0b5f4499e7703a108357a99433d937e891768"
)

e,n = 1209556,4259**2
assert R%e == 40 and M%e == 0 and pell(e,n) == (1,0)
z = pell(80,n)[1]
assert (2*(500*z**4+180*z*z)+73)%n == 4259*4017
print("native h=330: adjacent interval valid, Delta nonsquare; e=73 valuation one")
```
