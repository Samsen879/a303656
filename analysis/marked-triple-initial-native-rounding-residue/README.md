# Reduce marked initial-height exclusion to one native floor-surd residue

Follows [#816](https://github.com/Samsen879/a303656/pull/816). These one-sided rounding and disjoint residue conditions are necessary, not sufficient for actual marks and quotient. No native residue has been evaluated at full exponent, so no window was pronounced empty. All finite rounding/spacing controls were independently reproduced.

I reduced the native rounding question to **one specified residue of an integer square-root quotient**. For the narrower initial-height window, any valid direction must be the even integer immediately below an explicit quadratic irrational, within \(5^{-13\nu/50}\) of it. The residue test either certifies an empty window or identifies the only possible cofactor. A coarser version separates the cofactors in the wider \(3350\)-window.

I verified the error bounds and the native residue table. The required square-root residue at the full native exponent remains unevaluated, so there is no empty-window verdict or integer witness yet.

### One-sided rounding in the uniqueness window

Keep the original parameters and put
\[
\theta=\lambda/2,\qquad
A_0=3^K(3^U-1),\qquad
\alpha=\frac{A_0}{2\sqrt G\,5^{C/2}}.
\]
For every actual chart solution with \(0<n-H\le Gg^2/(16\lambda^2)\), I obtain
\[
\boxed{0<\alpha-|s|<g^{-13/50}} .
\]

To see this, write \(\delta G=5^C(1+x)\). The actual powers give \(0<x<(3/5)^C<g^{-63/100}\). Also \(GT=A_0-5^U(5^W-1)\), so
\[
0<\alpha-\theta
=\theta(\sqrt{1+x}-1)+\frac{5^U(5^W-1)}{2\sqrt G\,5^{C/2}}
<\tfrac14g^{-13/50}+g^{-1/2}.
\]
The numerator \(A_0\) retains the \(3^K\) subtraction. The proof uses the actual difference of powers.

For the direction comparison, set \(\sigma=|s|\), \(A=1+s^2\), \(C_s=(T-A)/2\), and \(N=(n-H)/G\). The actual quotient and anchor coordinates give
\[
C_s^2-A\delta=u^2-p^2-2pv,\qquad u^2+v^2=AN .
\]
With \(b=\sqrt\delta\), the preceding height strip gives \(C_s/\sqrt A>0.97b\) and \(0.35\lambda<\sigma<0.51\lambda\). In
\[
\theta-\sigma
=\frac{\sigma}{b}\left(\frac{T}{2\sigma}-\frac{C_s}{\sqrt A}\right)
+\frac{\sigma}{b}\frac{C_s^2/A-b^2}{C_s/\sqrt A+b},
\]
the first term is at least \(\sigma^2/(2b)\) and at most \(3/\lambda+\lambda^2/b\). In the second, \(\sqrt N/b<1/(276\lambda)\). Substituting \(|p|<1.51b\) and \(0\le u^2/A\le N\) bounds that term between \(-4/\lambda\) and \(1/\lambda\). Thus
\[
0.06125\,\lambda^2/b-4/\lambda
<\theta-\sigma<\lambda^2/b+4/\lambda.
\]
The lower bound is positive because \(\lambda^3/b>1000\). Adding the bound for \(\alpha-\theta\), and using \(69g<b<69.5g,\ g^{9/25}<\lambda<g^{37/100}\), proves the boxed inequality.

### The exact residue to certify

Let \(M=4\,074\,886\), and let \(R_r\) be the native direction residues for cofactor \(r\) obtained from parity and the three inert zero reads. The six \(R_r\) are disjoint and contain 104 residues in total.

For the narrower window set \(h=\lfloor13\nu/50\rfloor,\ L=5^h\). Define the integer
\[
J_L=\left\lfloor L\alpha\right\rfloor
=\operatorname{isqrt}\!\left(
 \left\lfloor\frac{A_0^2}{4G\,5^{C-2h}}\right\rfloor
 \right).
\]
A necessary condition for a marked target is exactly the following **rounding-and-projection test**:
\[
J_L\bmod LM\ \in\ \bigcup_r L R_r.
\]
Failure certifies the window empty. Success identifies one cofactor and pins the direction to \(|s|=J_L/L\). It still leaves the true quotient, all physical reads, and exact two-coordinate height to check on the pinned candidates.

For the wider window \(0<n-H\le3350(H-h_1)/\lambda\), use \(J_{16}=\lfloor16\alpha\rfloor\) instead. Define the rational constants
\[
R_0=\frac{1.51^2/3500+3.02(0.58)}{1.97},\qquad
L_0=\frac{0.51(3350)+3.02(0.58)}{1.97}+0.0103.
\]
The real height identity puts the direction in
\[
\left[J_{16}/16-L_0-0.01,\ (J_{16}+1)/16+R_0\right].
\]
Its width is less than \(870\), the minimum cyclic spacing in the native table. So \(J_{16}\bmod16M\) also certifies either emptiness or a single possible cofactor and direction class.

The power expressions for both residues are short. Direct expansion still has native-size cost. For example, \(J_L>g^{31/50}/10\), so explicitly storing \(J_L\) alone takes more than \(10^{22}\) bits. I found no compressed evaluation of its required residue.

### Standalone replay

This recomputes the original residue table and checks the error constants. The last tests use small irrational rounding inputs on opposite sides of a genuine native residue. They test the decision rule and do not evaluate the native digit.

```python
from fractions import Fraction as Q
from itertools import product
from math import prod, isqrt

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
ls = (2,103,131,151)
M = prod(ls)

tab = {}
for r in (2,12,14,22,46,104):
    vals = [[0]]
    for l in ls[1:]:
        m = G*l
        H,h1,h2 = [(pow(3,c,m)+pow(5,d,m))%m for c,d in
                   ((C,C),(K+U,U),(K,U+W))]
        d,t = (H-h1)%m,(h1-h2)%m
        assert d%G == t%G == 0
        d,t = d//G,t//G
        p = r*pow(5,nu,l)%l
        vals.append([s for s in range(l)
            if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0])
    for xs in product(*vals):
        s = sum(x*(M//l)*pow(M//l,-1,l)
                for x,l in zip(xs,ls))%M
        assert s not in tab
        tab[s] = r

S = sorted(tab)
assert len(S)==104
assert min((S[(i+1)%len(S)]-s)%M for i,s in enumerate(S))==870

# Native-scale inequalities and short error constants.
assert nu>10000 and C>100000 and 1000*K>=999*C and C-U>100
assert K+U<C and 2*U<K and 4*(U+W)<C
assert 3**200<5**137
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
assert (Q(151,100)**2/Q(35,100)+Q(302,100)/276)/Q(197,100)<4
assert (Q(51,100)/(16*69**2)+Q(302,100)/276)/Q(197,100)<1
assert Q(35,100)**2*1000/2>4
assert Q(1,4)+Q(1,69)+Q(1,5**24)+Q(4,5**10)<1

rad = Q(58,100)
right = (Q(151,100)**2/3500+Q(302,100)*rad)/Q(197,100)
left = (Q(51,100)*3350+Q(302,100)*rad)/Q(197,100)+Q(103,10000)
assert rad**2>Q(3350,10000)
assert left+right+Q(1,100)+Q(1,16)<870

def floor_surd(num,den,scale):
    return isqrt(num*scale**2//den)

def narrow(j,L):
    a,b = divmod(j%(L*M),L)
    return tab.get(a) if b==0 else None

def wide(j):
    a = Q(j%(16*M),16)
    lo,hi = a-left-Q(1,100),a+Q(1,16)+right
    return [r for s,r in tab.items()
            if -((s-lo)//M)<=(hi-s)//M]

s,L = 65098,125
for sign in (1,-1):
    num = (2*L*s+sign)**2+1
    den = 4*L**2
    j = floor_surd(num,den,L)
    assert j==L*s-(sign==-1)
    assert narrow(j,L)==(104 if sign==1 else None)
    assert wide(floor_surd(num,den,16))==[104]
    print(sign,j-L*s,narrow(j,L),wide(floor_surd(num,den,16)))
assert wide(16*5000)==[] and narrow(5000*L,L) is None
print(M,len(tab),"PASS")
```

Verified output:
```text
1 0 104 [104]
-1 -1 None [104]
4074886 104 PASS
```
