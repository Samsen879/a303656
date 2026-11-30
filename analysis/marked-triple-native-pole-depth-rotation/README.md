# Actual native integer pole families and a common Gaussian rotation

Continues the fractional-quotient route in [#827](https://github.com/Samsen879/a303656/pull/827). The arbitrarily high native integer targets are genuine, with all six original marks, but give no witness in H<n≤2H. The new strict ordinary-height obstruction applies to the long-direction component of the same chart and all pole depths. The small literal rotation control is not native.

**The six original marks rule out every long-direction pole solution, at every pole depth.** An integer target anywhere in \(H<n\le2H\) in the fractional-quotient chart must satisfy
\[
\frac7{20}\lambda<|s|<\frac{51}{100}\lambda,\qquad
13\cdot5^m\le 1+s^2,
\]
where \(m=\nu-v_5(D)>0\) is the pole depth. The second inequality excludes the deepest pole range.

I also obtained exact positive results above ordinary height. For **each** of the six native cofactors and **each** depth \(1\le m\le\nu\), CRT and the cancellation condition give arbitrarily large **integer targets** with all six original marks. A single explicit Gaussian rotation clears the denominators of all three coordinate pairs simultaneously. These are true integer targets. The remaining short-direction pole branches at ordinary height are unresolved.

### A native obstruction valid at every depth

Keep \(p=\pm rg,\ b=\sqrt\delta,\ \lambda=T/b\) and the exact rational \(q=D/p\). The real height proof uses only the three norm identities and \(ks=p+V-Y\) until its final divisibility step. In particular \(H<n\le2H\) gives
\[
|X|,|Y|<1.42b,\qquad |V|<1.001b,\qquad |p|<1.51b .
\]
From \(T=2X+2sY+1+s^2\) one gets \(|s|>0.35\lambda\). Then \(|k|<12b/\lambda\), so \(Y^2-V^2=b^2+2kX+k^2\) forces \(|Y|>0.99b\). For \(0.51\lambda\le |s|\le1.9b\), the opposite signs of \(T/(2s)\) and \(-s/2\) instead give
\[
|Y|\le\max\!\left(\frac{T}{2|s|},\frac{|s|}{2}\right)
+\frac{|X|+1/2}{|s|}<0.99b.
\]
For \(|s|\ge1.9b\), the previous bound
\[
\left|k-\tfrac12\right|
\le \frac{|p|+|V|}{|s|}+\frac{T+1+2|X|}{2s^2}<\tfrac32
\]
leaves \(k=0,1\).

Here the **103 mark replaces integer quotient divisibility**. The rational coordinates lie in \(\mathbb Z[1/5]\), so the zero norm read at the inert prime \(103\) forces \(V\equiv0\bmod103\). Hence \(D=pq\equiv p^2\bmod103\). But the two values of \(D\) for \(k=0,1\) are \(94,20\bmod103\), while the six \(p^2\) residues are
\[
68,\ 79,\ 36,\ 91,\ 25,\ 17.
\]
This excludes the long directions for all six cofactors without assuming \(q\) integral.

For an integer target with a pole, the exact cancellation criterion requires \(m=v_5(1+s^2)\). As \(s\) is even, the residual factor \((1+s^2)/5^m\) is \(1\bmod4\), is coprime to \(5\), and has no prime factor \(3\bmod4\). The only possibility below \(13\) is \(1\). The equation \(s^2+1=5^m\) with \(m>0\) has only \(|s|=2,m=1\). For even \(m\) this follows by factoring a difference of squares. For odd \(m=2t+1\), the negative Pell equation has
\[
|s|+5^t\sqrt5=(2+\sqrt5)^j .
\]
To see the unit assertion, reduce any positive unit into \([1,2+\sqrt5)\) by powers of \(2+\sqrt5\). A unit strictly inside that interval would have \(\sqrt5\)-coefficient \(1\), and the norm equation forces its rational coefficient to be \(2\), a contradiction. The \(\sqrt5\)-coefficient of \((2+\sqrt5)^j\) has valuation \(v_5(j)\): in its binomial expansion the first term is \(j2^{j-1}\), and each later term has strictly higher valuation since \(5^h>2h+1\) for \(h\ge1\). For \(j>1\) the coefficient is larger than \(j\), so it cannot equal \(5^{v_5(j)}\). Thus \(j=1\). The native short strip has \(|s|>3500\), giving the claimed factor \(13\).

### Exact native pole families and one common rotation

Fix any \(r\) in the six-cofactor list and any \(1\le m\le\nu\). Use the finite physical classes in the replay, which make the quotient integral away from \(5\) and enforce the six marks. Choose \(s\) in its class with \(v_5(A)=m\), where \(A=1+s^2\). This is possible by lifting a simple root of \(-1\bmod5\) and choosing a nonroot extension at the next digit. Then impose
\[
D(k,s)\equiv
5^{\nu-m}\,4rsC_s(A/5^m)^{-1}\pmod{5^\nu},
\qquad C_s=(T-A)/2.
\]
Since \(D_k\equiv T\equiv4\bmod5\) on this \(s\) class, \(k\) lifts uniquely from its initial root. The right side has valuation \(\nu-m\), so the quotient has exactly the requested pole. The same congruence enforces \(AY-2sC_s\equiv0\bmod5^m\), giving an integer target. CRT preserves the physical reads on that same target. Increasing \(k\) through the resulting class makes \(n\) tend to infinity. This construction gives no guarantee of a point below \(2H\).

There is a simultaneous coordinate reconstruction. Put \(\omega=1+is\), and let \(\pi\in\{2+i,2-i\}\) be the factor of \(5\) dividing \(\omega\). Then \(v_\pi(\omega)=m,\ v_{\bar\pi}(\omega)=0\). The early point \(Z_1=C_s+i\omega Y\) has valuation \(-m\) at \(\bar\pi\). Its integral norm gives valuation at least \(m\) at \(\pi\). The other two points differ from \(Z_1\) by \(\omega\) and \(k\omega-ip\), both divisible by \(\pi^m\). Consequently multiplication by
\[
\frac{\bar\pi^m}{\pi^m}
\]
makes all three points Gaussian integers and preserves their norms. It sends \(\omega\) to an integral primitive displacement of the same norm \(A\). Multiplying the resulting points by \(6P(1+i)\) supplies the square coordinates for the unnormalized remainders.

### Standalone replay

The replay checks the native 103 obstruction and the finite input classes for the high pole families. The small control checks the common Gaussian rotation on actual \(3,5\) labels with an integer target at ordinary height. Its quotient is \(832/5\).

```python
from fractions import Fraction as Q
from math import prod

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

rs = (2,12,14,22,46,104)
assert dif(103)==(94,29) and dif(5)==(0,4)
p2 = [(r*pow(5,nu,103))**2%103 for r in rs]
assert p2==[68,79,36,91,25,17]
assert set(p2).isdisjoint({94,20})

# (s,k) at the dyadic, ternary and four reserve rows.
rows = (
    ((2,0),(0,9),(26,55),(0,65),(35,119),(15,75)),
    ((4,2),(0,16),(9,13),(3,68),(51,61),(30,122)),
    ((2,0),(0,4),(48,26),(3,84),(56,116),(19,35)),
    ((2,0),(0,22),(29,39),(5,32),(24,41),(26,55)),
    ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
    ((4,6),(0,6),(2,89),(3,23),(9,96),(17,58)),
)
extra = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}
for r,row in zip(rs,rows):
    for m,l,N,(s,k) in zip((64,27,*pr),(2,3,*pr),(16,2,0,73,0,0),row):
        e = 1
        while r%(l*e)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        d,T = dif(M)
        p = r*pow(5,nu,M)%M
        A = 1+s*s
        D,rem = divmod((d+k*T+k*(k-1)*A)%M,e)
        assert rem==0
        q = D*pow(p//e,-1,R)%R
        if l==2:
            assert (q-p)%2==(T-A)%2==0
            V,c = (q-p)//2,(T-A)//2
        else:
            V,c = (q-p)*pow(2,-1,m),(T-A)*pow(2,-1,m)
        assert ((c-s*(p+V)+A*k)**2+V*V)%m==N
    if r in extra:
        l,k = extra[r]
        d,T = dif(l)
        assert (d+k*T+k*(k-1))%l==0  # s=0

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,T = (H-h1)//2,(h1-h2)//2
s,k,p = 2,58,250
A = 1+s*s
D = d+k*T+k*(k-1)*A
q = Q(D,p)
V = (q-p)/2
Y = p+V-k*s
X = (T-A)//2-s*Y
assert q==Q(832,5) and H<20142<2*H

# For omega=1+2i, pi=2-i. Rotate by (3+4i)/5.
def rot(x,y):
    return (3*x-4*y)/5,(4*x+3*y)/5

pairs = [rot(X+k,V),rot(X,Y),rot(X+1,Y+s)]
assert pairs==[(47,-7),(-95,27),(-96,29)]
assert all(20142-h==2*(a*a+b*b)
           for h,(a,b) in zip((H,h1,h2),pairs))
print(p2,[(int(a),int(b)) for a,b in pairs])
```

Verified output:
```text
[68, 79, 36, 91, 25, 17] [(47, -7), (-95, 27), (-96, 29)]
```
