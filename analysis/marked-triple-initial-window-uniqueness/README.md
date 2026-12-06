# No two deep cofactors coexist in the native initial height window

Combines original marked quotient equations with [#796](https://github.com/Samsen879/a303656/pull/796) and [#798](https://github.com/Samsen879/a303656/pull/798). The claim covers this marked chart, the named factor scale and its six remaining magnitudes only. It does not identify a survivor or prove that either initial window contains a target.

**The original marked chart has at most two distinct targets in the initial height window**
\[
H<n\le H+\frac{3350(H-h_1)}{\lambda}.
\]
Throughout this entire window, at most **one** of the six cofactors can occur, and it must use one common absolute direction \(|s|\). In the smaller window
\[
H<n\le H+\frac{Gg^2}{16\lambda^2},
\]
there is **at most one distinct target**, even allowing both signs of the deep factor and both \(5\)-adic root phases.

This is a joint height obstruction, independent of the fractional part of the enormous native direction. It excludes at least five cofactors from the first window without identifying the possible survivor. Existence in either window and exclusion over the full \(H<n\le2H\) remain open.

### A common real interval for all six cofactors

Retain the native chart \(D(k,s)=pq\), with \(g=5^\nu,\ b=\sqrt\delta,\ \lambda=T/b,\ |p|/g\in\{2,12,14,22,46,104\}\). Write
\[
N=(n-H)/G,\quad a=X+k,\quad A=1+s^2,\quad C_s=(T-A)/2,
\quad u=a+sV,\quad v=V-sa .
\]
The **actual** quotient relation gives \(Ak+C_s=u+sp\). Completing the square in \(D\), and using \(q=p+2V\), gives
\[
C_s^2-A\delta=u^2-p^2-2pv,\qquad u^2+v^2=AN.
\]
In particular the \(N\)-term on the right is one-sided. This matters for the width of the common direction interval.

Put \(\sigma=|s|\). The verified height strip gives \(0.35\lambda<\sigma<0.51\lambda\). Consequently \(C_s/\sqrt A>0.97b\), using \(\lambda>10^4\) and \(\lambda^2<b/100\). The exact relation
\[
\frac{\lambda}{2}-\sigma
=\frac{\sigma}{b}\left(\frac{T}{2\sigma}-\frac{C_s}{\sqrt A}\right)
+\frac{\sigma}{b}\frac{C_s^2/A-b^2}{C_s/\sqrt A+b}
\]
has first term between \(0\) and \(3/\lambda+\lambda^2/b\). In the second term, \(u^2/A\) contributes between \(0\) and \(N\), while \(|v|\le\sqrt{AN}\). Thus, for every \(N\le B b^2/\lambda\), all six cofactors' directions lie in **one common interval** of width less than
\[
\frac{0.51 B+6.04\sqrt{B/\lambda}+1.51^2/(0.35\lambda)}{1.97}
+\frac3\lambda+\frac{\lambda^2}{b}.
\tag{1}
\]

### Native spacing and target uniqueness

At each of \(103,131,151\), the original zero read forces \(a=V=0\). The same quotient identity then gives
\[
(T-1-s^2)^2-4\delta(1+s^2)+4p^2\equiv0\pmod\ell .
\]
Combine these three conditions with \(s\) even. The resulting direction sets are symmetric in sign, so they apply to \(\sigma\). The replay below gives **104 labeled residues** modulo \(4\,074\,886\). The minimum cyclic spacing in their union, including between directions for the same cofactor, is **870**. It is attained by \((\sigma\bmod4\,074\,886,r)=(65098,104),(65968,14)\). For \(B=3350\), (1) is less than \(870\). Thus only one \((|s|,|p|)\) can occur anywhere in the window. For \(r=2,12\) alone, their cross-spacing is \(20\,944\), which also rules out coexistence of those two cofactors in the larger initial window with \(B=80000\).

Reflect signs so that \(s>0\). At fixed \(s\), there are at most two possible \(k\)'s: \(D\bmod5\) has at most two roots, both simple, and each lifts to just one class modulo \(g\). The real \(k\)-interval is narrower than \(g\). A single \(k\) cannot serve both signs of \(p\) in the first window. The identity \(u=Ak+C_s-sp\) would make the two \(u\)'s differ by \(2s|p|\), whereas \(|u|\le\sqrt{AN}\), \(\sqrt N<g\), and \(\sqrt A/s<2\). Hence the window contains at most two targets.

In the smaller window \(\sqrt{AN}<g/4\). If two different \(k\)'s occur, their difference is a \(5\)-adic unit. Subtracting their two product equations gives
\[
g\mid T-A+A(k_1+k_2)=u_1+u_2+s(p_1+p_2).
\]
Therefore \(g\mid u_1+u_2\), which forces \(u_1+u_2=0\). If \(p_1=p_2\), the same difference equation gives \(V_1-V_2=s(k_1-k_2)\), so the two \(Y\)'s and the two \(X\)'s agree. If \(p_1=-p_2\), it gives \(D_1=D_2\), hence \(V_2=-V_1\). Then \(v_2=-v_1\), since \(v=AV-su\). In this case \((Y-sX)_2=-(Y-sX)_1\) by \(Y-sX=p+v\). Both points have \(X+sY=C_s\), so their norms and targets agree. This proves the smaller-window uniqueness across both orientations. The other physical reads remain required throughout.

### Standalone native replay

The closest pairs below are exact controls for the three inert direction projections and parity. They do not assert full marked quotient solutions.

```python
from fractions import Fraction as Q
from itertools import product
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M for c,d in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

ls = (2,103,131,151)
M = prod(ls)
rows = {}
for r in (2,12,14,22,46,104):
    choices = [[0]]
    for l in ls[1:]:
        d,t = dif(l)
        p = r*pow(5,nu,l)%l
        choices.append([s for s in range(l)
          if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0])
    rows[r] = sorted(
        sum(x*(M//l)*pow(M//l,-1,l) for x,l in zip(xs,ls))%M
        for xs in product(*choices)
    )

pts = sorted((s,r) for r,R in rows.items() for s in R)
gaps = [((pts[(i+1)%len(pts)][0]-s)%M,(s,r),pts[(i+1)%len(pts)])
        for i,(s,r) in enumerate(pts)]
assert len(pts)==104 and min(gaps)==(870,(65098,104),(65968,14))
cross = min((min((a-b)%M,(b-a)%M),a,b)
            for a,b in product(rows[2],rows[12]))
assert cross == (20944,1929010,1908066)

d,t = dif(5)
assert (d,t)==(0,4) and dif(2)[1]==1
for s in range(5):
    A = 1+s*s
    roots = [k for k in range(5) if (d+t*k+k*(k-1)*A)%5==0]
    assert len(roots)<=2 and all((t+(2*k-1)*A)%5 for k in roots)

# Compressed checks for the native scales used in (1).
assert C>100000 and C-U>100 and 0<K+U<=C and 1000*K>=999*C
assert 2*(U+W)<K and 100000*3**100<5**100
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
# Thus 69g < b < 69.5g and g**.36 < lambda < g**.37.
assert nu>100 and Q(695,10)**2*Q(3350,10**9)<1
assert Q(51,100)**2+Q(1,10**8)<Q(511,1000)**2
assert Q(1000,1022)-Q(511,200000)>Q(97,100)
for B,S,gap in ((3350,Q(58,100),870),(80000,Q(3),20944)):
    assert S*S>Q(B,10000)
    width=(Q(51,100)*B+Q(604,100)*S+Q(151,100)**2/Q(3500))/Q(197,100)
    assert width+Q(3,10000)+Q(1,100)<gap

print(M,[len(R) for R in rows.values()],min(gaps),cross)
```

Verified output:
```text
4074886 [32, 8, 8, 16, 8, 32] (870, (65098, 104), (65968, 14)) (20944, 1929010, 1908066)
```
