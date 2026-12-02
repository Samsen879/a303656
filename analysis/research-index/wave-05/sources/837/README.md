# Exclude the top 1,186,591 pole depths in the original ordinary-height chart

Follows [#831](https://github.com/Samsen879/a303656/pull/831). This is effective only for the top pole-depth tail of the specific original chart; it neither decides any other depth nor proves existence of a native ordinary-height target. If gamma is purely real or imaginary, the coordinate Re(omega)=1 forces its only nonzero integer component to be ±1, so B=1, contrary to B≥13. For the explicit logarithmic-form constants see also [Baker and Wüstholz's book, Chapter 1](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf).

**I can rule out the deepest 1,186,591 pole depths in the original ordinary-height strip, for all six cofactors.** Any marked integer target in the pole chart with \(H<n\le2H\) must have
\[
m\le 7\,372\,321\,460\,575\,019\,494\,959.
\]
The real strip alone allows depths up to \(7\,372\,321\,460\,575\,020\,681\,550\). The new bound links the Gaussian factor from the pole rotation to the real size of the displacement. It gives an effective exclusion at the original exponent, with no giant-integer expansion. The shallower depths remain open, and I found no new ordinary-height witness.

### Gaussian bound at the original scale

Write \(A=1+s^2\), \(\omega=1+is\). Integer-target cancellation requires \(m=v_5(A)\). Choose \(\pi\in\{2+i,2-i\}\) dividing \(\omega\), and write
\[
\omega=\pi^m\gamma,\qquad B=N(\gamma)=A/5^m.
\]
The simultaneous denominator-clearing rotation sends \(\omega\) to \(\bar\pi^m\gamma\). Thus \(B\) is the residual norm in both descriptions.

Set \(\rho=\pi/\bar\pi\) and \(\eta=\gamma/\bar\gamma\). The condition \(\Re\omega=1\) gives the exact small quantity
\[
\left|-\rho^m\eta-1\right|=\frac{2}{\sqrt A}.
\]
Using principal complex logs, choose an odd integer \(j\) so that
\[
\Lambda=m\log\rho+\log\eta+j\log(-1)
\]
has imaginary part in \([-\pi,\pi]\). Then \(|j|\le m+2\), the form is nonzero, and \(|\Lambda|\le\pi/\sqrt A\).

Apply the explicit Baker–Wüstholz bound with three logs over \(\mathbb Q(i)\). Its constant is \(18\cdot24\cdot81\cdot64^5\log12<94\cdot10^{12}\). The modified heights of \(\rho,-1\) are respectively below \(0.81,1.6\). For \(\eta\), the polynomial
\[
Bz^2-(\gamma^2+\bar\gamma^2)z+B
\]
gives \(h(\eta)\le\tfrac12\log B\), since both roots have modulus one. Its principal argument contributes at most \(\pi/2\) to the modified height. The earlier elementary bound \(B\ge13\) excludes \(\gamma\) being purely real or purely imaginary, so the three logarithms are of numbers different from \(1\). [Baker–Wüstholz, *Logarithmic forms and group varieties*](https://doi.org/10.1515/crll.1993.442.19)

At the original \(\nu\), \(\log(m+2)<51\). Put
\[
S=(94\cdot10^{12})(0.81)(1.6)(51)=6213024000000000.
\]
If \(m\ge\nu/2\) and \(B\le25\), the modified height of \(\eta\) is at most \(\log5\); the two bounds on \(\Lambda\) would give \(m<2S+2<\nu/2\). Hence \(B>25\) in this range, and the modified height is at most \(\tfrac12\log B\). Comparing the two bounds now gives
\[
m-2<S\log_5 B,\qquad (S+1)m<S\log_5 A+2.
\]

The six marks still apply to the actual rational quotient and the resulting integer target. In particular, the native \(103\) read rules out the long-direction \(k=0,1\) cases, giving \(|s|<0.51\lambda\) for every cofactor. Thus \(A<1+(0.51\lambda)^2\). The rational log bounds in the replay certify the two floors
\[
\begin{aligned}
\left\lfloor\log_5(1+(0.51\lambda)^2)\right\rfloor
 &=7372321460575020681550,\\
\left\lfloor
\frac{S\log_5(1+(0.51\lambda)^2)+2}{S+1}
\right\rfloor
 &=7372321460575019494959.
\end{aligned}
\]
The second floor is above \(\nu/2\), so it also covers the depths below \(\nu/2\).

### Standalone replay

This checks both floors with rational series bounds, verifies the native \(103\) obstruction, and replays the common Gaussian rotation on the smaller actual \(3,5\) control. The rotation control is an integer target for its own labels.

```python
from fractions import Fraction as Q
from math import prod

def small_log(x, n=80):
    # 1 <= x <= 2. The geometric tail is an upper bound.
    t = (x-1)/(x+1)
    z = 2*sum((t**(2*j+1)/(2*j+1) for j in range(n)), Q(0))
    err = 2*t**(2*n+1)/((2*n+1)*(1-t*t))
    return z,z+err

l2,h2 = small_log(Q(2))
def log_bounds(n):
    k = n.bit_length()-1
    l,h = small_log(Q(n,1<<k))
    return k*l2+l,k*h2+h

pr = (103,127,131,151)
P = prod(pr)
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

assert dif(103)==(94,29)
assert {94,20}.isdisjoint(
    {(r*pow(5,nu,103))**2%103 for r in (2,12,14,22,46,104)}
)

l3,h3 = log_bounds(3)
l5,h5 = log_bounds(5)
lg,hg = log_bounds(G)
l51,h51 = log_bounds(51)
l100,h100 = log_bounds(100)
assert Q(8,5)<l5 and h5<Q(162,100)
assert log_bounds(nu+2)[1]<51 and Q(22,7)<Q(16,5)
assert 18*24*81*64**5*log_bounds(12)[1]<94*10**12
S = 94*10**12*Q(81,100)*Q(8,5)*51
assert S==6213024000000000 and 2*S+2<nu//2

# Error from replacing the native log lambda by
# (K+U) log 3 - (C log 5 + log G)/2.
assert C>300 and U>150 and K-2*(U+W)>150
assert C>K+U and 2*U<K and nu>10000
assert 3**150>10**60 and 5**300>10**60*3**300
# The established lambda > g**(9/25) gives lambda > 10**40.
# These bounds give error < 10^-50 in the following log numerator.
err = Q(1,10**50)
lo = 2*(K+U)*l3-C*h5-hg+2*(l51-h100)-err
hi = 2*(K+U)*h3-C*l5-lg+2*(h51-l100)+err
a,b = lo/h5,hi/l5
floor = lambda x:x.numerator//x.denominator
assert floor(a)==floor(b)
raw = floor(b)
fa,fb = (S*a+2)/(S+1),(S*b+2)/(S+1)
assert floor(fa)==floor(fb)
cut = floor(fb)
assert cut>nu//2
print(raw,cut,raw-cut)

# Actual smaller labels. omega=1+2i and pi=2-i.
H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
X,Y,V = Q(-177,5),Q(461,5),Q(-209,5)
def rot(a,b):
    return (3*a-4*b)/5,(4*a+3*b)/5

pairs = [rot(X+58,V),rot(X,Y),rot(X+1,Y+2)]
assert pairs==[(47,-7),(-95,27),(-96,29)]
assert rot(1,2)==(-1,2)
assert H<20142<=2*H
assert all(20142-h==2*(x*x+y*y)
           for h,(x,y) in zip((H,h1,h2),pairs))
print([(int(x),int(y)) for x,y in pairs])
```

Verified output:
```text
7372321460575020681550 7372321460575019494959 1186591
[(47, -7), (-95, 27), (-96, 29)]
```
