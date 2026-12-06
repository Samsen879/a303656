# Exact balanced-root reconstruction after native initial-window rounding

Follows [#818](https://github.com/Samsen879/a303656/pull/818) and [#821](https://github.com/Samsen879/a303656/pull/821). This is a necessary-and-sufficient completion test only after the possible original direction is known; its necessary native rounding input has not been evaluated. The listed direct estimates do not imply that no more refined approach can work.

I did not obtain a verdict for the original narrow window. The direct logarithmic-form bound and the least-remainder square-norm bound both fall short at the original exponent. I did obtain a stricter **exact conditional test**: once the rounded direction is known, a real interval test selects at most one cofactor, and **one modular square root** leaves at most four signed reconstructions. The reconstructions enforce the actual quotient, both norm coordinates, and all six marks.

### Why the two direct bounds fall short

A hit requires \(0<\alpha-s<g^{-13/50}\), with \(s>g^{7/20}\) after orienting the direction positively. Apply the direct three-factor Matveev bound to
\[
\alpha/s-1
=3^K5^{-C/2}\frac{3^U-1}{12P\sqrt2\,s}-1.
\]
The required upper bound is \(g^{-61/100}\). The third logarithmic parameter is at least \(\bigl|\log((3^U-1)/(12P\sqrt2\,s))\bigr|>0.34\log g\), and the coefficient parameter is at least \(K\). Even before the large explicit constants, the lower bound from this application has an exponent proportional to \((1+\log K)\log g\). It is too small for the needed comparison. [Matveev’s explicit bound](https://www.mathnet.ru/links/5646f8921f46364ead641a660a874d86/im314_eng.pdf)

For the square-norm approach, put \(A_0=3^K(3^U-1)\). An integer \(s<\alpha\) gives
\[
\alpha-s=\frac{A_0^2-4G5^C s^2}{4G5^C(\alpha+s)}.
\]
The numerator is positive and congruent to \(A_0^2\bmod5^C\). Even granting the largest possible least positive remainder, the lower bound obtained **from that remainder alone** is below \(1/(4G\alpha)<g^{-9/25}/(2G)\), again below the required scale. This comparison leaves open methods that use additional information about the quotient of the square norm.

### Exact test after rounding

Take the sole possible positive direction \(s=\lfloor\alpha\rfloor\), provided it passes the previous rounding and parity tests. Define
\[
A=1+s^2,\quad C_s=(T-A)/2,\quad E_s=C_s^2-A\delta,\quad
N_*=\left\lfloor\frac{g^2\delta}{16T^2}\right\rfloor,\quad R=AN_*.
\]
For \(a=X+k\), use the rotated coordinates \(u=a+sV,\ v=V-sa\). The **actual** factor equation gives
\[
E_s=u^2-p^2-2pv,\qquad u^2+v^2\le R.
\]

**First select the cofactor using only the real window.** For \(|p|>\sqrt R\), the image of the disk under \(u^2-2pv\) is exactly \([-2|p|\sqrt R,\,2|p|\sqrt R]\). Its endpoints occur at \(u=0,\ v=\pm\sqrt R\). Hence \(r=|p|/g\) must pass
\[
\boxed{(E_s+r^2g^2)^2\le4r^2g^2 R.}
\]
Here \(\sqrt R/g<0.13\), so the six candidate intervals for \(-E_s/g^2\) lie in the disjoint intervals \(r^2\pm0.26r\). This can reject the direction outright or select a cofactor. If it selects one different from the inert direction table, the window is empty.

**Then take one balanced square root.** The original dyadic mark and the zero marks at \(103,131,151\) force
\[
\mu=4\cdot103\cdot131\cdot151\mid u,v.
\]
Thus \(w=u/\mu\) satisfies
\[
w^2\equiv E_s\mu^{-2}\pmod g,\qquad |\mu w|\le\sqrt R.
\]
The radicand is a square unit modulo \(5\), since \(E_s\equiv C_s^2\) and \(C_s\equiv(3-s^2)/2\not\equiv0\bmod5\). Lift one simple root and take its least absolute representative \(w_0\). The size bound allows only \(u=\pm\mu w_0\). If \((\mu w_0)^2>R\), the window is empty even though the real disk test may have passed.

For the one selected magnitude, test \(p=\pm rg\) and those two signs of \(u\) using
\[
v=\frac{u^2-E_s-p^2}{2p},\qquad
k=\frac{u+sp-C_s}{A},\qquad V=\frac{v+su}{A}.
\]
Require these to be integers, \(\mu\mid v\), \(5\nmid V\), and \(0<u^2+v^2\le R\). Recover \(q=p+2V,\ Y=p+V-ks,\ X=u-sV-k\). Finally test \(N=(X+k)^2+V^2\) against the six normalized marks \((16,2,0,73,0,0)\) modulo \((64,27,103,127,131,151)\).

These checks are sufficient as well as necessary after rounding. The formulas imply \(D(k,s)=pq\) and \(A(X^2+Y^2)=A\delta+u^2+v^2\), and the displacement \((1,s)\) gives the second early norm difference \(T\). Thus a passing tuple gives the actual target \(n=H+GN\). The original rounded direction remains the unevaluated input to this test.

### Standalone replay

The finite control uses smaller actual \(3,5\) labels. It exhibits both a true quotient and a strict failure of the square-root test despite a passing real disk test. It uses no original marks or original-height claim.

```python
from fractions import Fraction as Q
from itertools import product

def balanced_root5(E, g):
    roots = [x for x in range(1, 5) if (x*x-E)%5 == 0]
    if not roots:
        return None
    x,m = roots[0],5
    while m < g:
        m = min(m*m,g)
        x = (x-(x*x-E)*pow(2*x,-1,m))%m
        assert (x*x-E)%m == 0
    return min(x,g-x)

def test(s,d,T,g,Nmax,rs,mu,marks):
    A = 1+s*s
    assert s%2==0 and T%2==1
    C = (T-A)//2
    E,R = C*C-A*d,A*Nmax
    assert 4*R<g*g and all(r*r*g*g>R for r in rs)
    lens = [r for r in rs if (E+r*r*g*g)**2<=4*r*r*g*g*R]
    w = balanced_root5(E*pow(mu,-2,g)%g,g)
    hits = []
    if w is None or (mu*w)**2>R:
        return lens,w,hits
    for r,sp,su in product(lens,(-1,1),(-1,1)):
        p,u = sp*r*g,su*mu*w
        v,rem = divmod(u*u-E-p*p,2*p)
        if rem or v%mu or not 0<u*u+v*v<=R:
            continue
        k,e1 = divmod(u+s*p-C,A)
        V,e2 = divmod(v+s*u,A)
        if e1 or e2 or V%5==0:
            continue
        q,Y,X = p+2*V,p+V-k*s,u-s*V-k
        N = (X+k)**2+V*V
        assert d+k*T+k*(k-1)*A==p*q
        assert X*X+Y*Y==d+N and A*N==u*u+v*v
        assert (X+1)**2+(Y+s)**2-X*X-Y*Y==T
        if all(N%m==a for m,a in marks):
            hits.append((p,q,k,X,Y,V,N))
    return lens,w,hits

H,h1,h2 = 3**7+5**7,3**3+5**5,3**2+5**2
d,T = (H-h1)//2,(h1-h2)//2
g = 125
Nmax = g*g*d//(16*T*T)
good = test(4,d,T,g,Nmax,(2,12),1,())
bad = test(4,d,T,g,1,(2,12),1,())
assert Nmax==15 and good==([2],9,[(250,254,14,-13,196,2,5)])
assert H+2*good[2][0][-1]==80322
assert bad==([2],9,[])

rs = (2,12,14,22,46,104)
assert Q(511,4000)<Q(13,100)
assert all(a*a+Q(26,100)*a<b*b-Q(26,100)*b
           for a,b in zip(rs,rs[1:]))
print(good,bad)
```

Verified output:
```text
([2], 9, [(250, 254, 14, -13, 196, 2, 5)]) ([2], 9, [])
```
