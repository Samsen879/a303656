# Original-scale marked integer triple from a shared Gaussian diagonal

This supplies actual integer coordinates for one common target and for an infinite integer family. It uses an alternative chart rather than asserting integrality of the old fixed Gram map in #736/#739. The original three powers-label values are unchanged, and the receiver and both early labels match the six physical reads replayed in #736. The compact formulas specify the giant integers without needing to write out their digits. At least one target is below the square of H, but ordinary O(H) height and the general conjecture are not established.

**构造出了保留原三个标签和六处物理标记的整数目标。** 新图让两个早标签共享一个高斯对角坐标，用原标签差的真因子 \(1591\) 闭合另一坐标。剩余整性由一次 5 进提升和 CRT 完成。所得一个目标满足
\[
H<n_0<10^{84}9^C<H^2,\qquad H=3^C+5^C.
\]
这里没有乘大标签或标签差。高度比原来的平方级构造低，但这个具体因子仍未达到普通高度 \(O(H)\)。

### 整数坐标的精确构造

保留原数据
\[
\begin{gathered}
C=20186395111860173428050,\quad U=696150,\quad
V=156026934144900,\\
P=103\cdot127\cdot131\cdot151,\quad R=(P+1)/2,\quad
S=6P,\quad G=2S^2,\\
h_i=3^{C-Uj_i}+5^{C-V\ell_i},\qquad
(j_1,\ell_1)=(R-1,R),\quad(j_2,\ell_2)=(R,R-1).
\end{gathered}
\]
定义
\[
\delta_i=\frac{H-h_i}{G},\qquad T=\delta_2-\delta_1 .
\]
模幂复验给出 \(\delta_i\in\mathbb Z\)、\(T\) 为奇数、\(q=1591\mid T\)。因此
\[
u_1=\frac{T/q-q}{2},\qquad u_2=\frac{T/q+q}{2}
\]
是整数，并且 \(u_2^2-u_1^2=T\)。

取
\[
r=445932687443,\qquad B=4r\,5^{C/2},\qquad A=u_1^2-\delta_1.
\]
只需选择整数 \(X\)，使
\[
Y=\frac{X^2-A-B^2}{2B}
\]
为整数并落入指定的物理类。这样三个**实际整数坐标**分别是
\[
\begin{aligned}
n-H   &=\bigl(S(X+Y)\bigr)^2+\bigl(S(X-Y)\bigr)^2,\\
n-h_i &=\bigl(S(u_i+Y+B)\bigr)^2+\bigl(S(u_i-Y-B)\bigr)^2
\qquad(i=1,2).
\end{aligned}
\]
直接相减，右边的差就是 \(G\delta_i=H-h_i\)。其中 \(S\) 只是坐标的公共整数因子，原标签始终是 \(H,h_1,h_2\)。

### 整性和六处标记

选 \(X\equiv4\bmod8\)。原数据给 \(A\equiv0\bmod64\)，且 \(B\equiv4\bmod8\)。于是 \(X^2-A-B^2\equiv0\bmod64\)，而 \(v_2(2B)=3\)，所以 \(Y\equiv0\bmod8\)。这给
\[
G(X^2+Y^2)\equiv128\pmod{512}.
\]

其余五处用下表。第三列是由 \(Y\) 公式得到的读数，复验逐行检查等式的分子同余。每行中 \(2B\) 都是单位。

| 模数 | \(X\) | \(Y\) | \(B\) |
|---:|---:|---:|---:|
| 27 | 1 | 1 | 16 |
| 103 | 0 | 0 | 38 |
| 127 | 0 | 33 | 6 |
| 131 | 0 | 0 | 57 |
| 151 | 0 | 0 | 50 |

这给出 \(n-H\equiv198\bmod243\) 及四个原模立方读数 \(0,127^2,0,0\)。两个早标签的下一位也完整复验，依次为
\[
(85,40),\quad(1,122),\quad(15,70),\quad(30,36).
\]

还有两条整性读数：
\[
A\equiv1\pmod5,\qquad
5198532848^2\equiv A\equiv165260222398\pmod r.
\]
所以取 \(X\equiv5198532848\bmod r\)，并取 \(X\bmod5^{C/2}\) 为从 \(1\bmod5\) 提升的 \(A\) 的平方根。后一提升可以精确指定为 \(x\leftarrow(x+A/x)/2\)，每次将已验证的精度加倍。不需要假定 \(r\) 为素数，显式平方根及互素性已足够。

这些条件的模数两两互素。令 \(L=2B\cdot27P\)，取满足全部条件的唯一整数
\[
u_1\le X_*<u_1+L .
\]
这指定了一个实际整数 \(Y_*\) 以及上面的 \(n_0\)，无须展开巨幂的十进制。再令
\[
X_j=X_*+Lj,\qquad Y_j=Y_*+27P(2X_*j+Lj^2),\qquad j\ge0 .
\]
这给出同一组三个原标签、同一组六处标记的无穷整数目标。目标是 \(j\) 的整系数四次式，属于这个新图；它不要求固定旧切平面的 Gram 数据。

### 高度及普通高度的缺口

原指数给
\[
0<GT=3^{C-UR}(3^U-1)-5^U(5^V-1)<3^C.
\]
因此 \(|u_1|<3^C\)。记 \(J=27P\)，由 \(0\le X_*-u_1<2BJ\) 得
\[
\begin{aligned}
|X_*|&<(1+8rJ)3^C,\\
|Y_*|&<(2J+8rJ^2+2r+1)3^C .
\end{aligned}
\]
代入 \(n_0=H+G(X_*^2+Y_*^2)\) 即得开头的显式界。

这个图也给出下一步的精确尺寸条件。对满足同一批整性和物理门的因子 \(q\)，两个早标签的第一坐标中，最大绝对值恰为 \((|q|+|T/q|)/2\)。所以普通高度要求 \(q\) 和 \(T/q\) 都在 \(O(\sqrt H)\) 内。在固定其余 CRT 常数时，这个尺寸条件也足以让上面的选点法得到 \(O(H)\)。当前 \(q=1591\) 远小于所需平衡因子。另一个负控是 \(q=1\)：它在 131 处要求 \(B^2\equiv110\bmod131\)，而 \(110\) 非平方，连原标记都无法保持。

### 内联复验

```python
from math import gcd, prod

ps = (103, 127, 131, 151)
P = prod(ps)
S = 6*P
G = 2*S*S
R = (P+1)//2
C, U, V = 20186395111860173428050, 696150, 156026934144900
q, r = 1591, 445932687443
root_r = 5198532848

def gaps(i, m):
    j, l = ((R-1,R), (R,R-1))[i]
    return ((pow(3,C,m)-pow(3,C-U*j,m))%m,
            (pow(5,C,m)-pow(5,C-V*l,m))%m)

def delta(i, m):
    z = sum(gaps(i,G*m)) % (G*m)
    assert z % G == 0
    return z//G

def T(m):
    return (delta(1,m)-delta(0,m)) % m

def u1(q, m):
    z = T(2*q*m)
    assert z % q == 0 and (z//q-q) % 2 == 0
    return ((z//q-q)//2) % m

def A(m):
    return (u1(q,m)**2-delta(0,m)) % m

def B(m):
    return 4*r*pow(5,C//2,m) % m

assert C%2 == 0 and C-V*R == U
assert gcd(r,30*P) == 1 and T(2*q) == q
assert 2*(U+V) < C-U*R-1 and 3**100 > q*q*G
assert A(5) == 1 and A(64) == 0
assert root_r**2 % r == A(r) == 165260222398
assert G//8 % 4 == 1 and B(8) == 4
assert (pow(3,C,8)+pow(5,C,8)) % 8 == 2
assert (pow(3,C,9)+pow(5,C,9)) % 9 == 1

rows = ((27,1,1,16), (103,0,0,38), (127,0,33,6),
        (131,0,0,57), (151,0,0,50))
for m,x,y,b in rows:
    assert gcd(2*B(m),m) == 1 and B(m) == b
    assert (x*x-A(m)-b*b-2*b*y) % m == 0
    assert G*(x*x+y*y) % (243 if m==27 else m**3) == \
           {27:198,127:127**2}.get(m,0)

for p,want in zip(ps, ((85,40),(1,122),(15,70),(30,36))):
    _,x,y,b = next(row for row in rows if row[0]==p)
    for i,v in enumerate(want):
        u = u1(q,p)+i*q
        assert G*(u*u+(y+b)**2) % p**3 == v*p*p
        assert G*(u*u+(y+b)**2-x*x-y*y) % p**3 == \
               sum(gaps(i,p**3)) % p**3

# Replay the same doubling lift to a small precision.
xi,k = 1,1
while k < 128:
    k *= 2
    m = 5**k
    xi = (xi+A(m)*pow(xi,-1,m))*pow(2,-1,m) % m
    assert xi*xi % m == A(m)

assert (delta(0,131)-u1(1,131)**2) % 131 == 110
assert pow(110,65,131) == 130

J = 27*P
bound = 2+G*((1+8*r*J)**2+(2*J+8*r*J*J+2*r+1)**2)
assert bound < 10**84 and bound.bit_length() < C
print("PASS: exact factor, six physical markers, 5-adic lift, negative control, height cap")
```
