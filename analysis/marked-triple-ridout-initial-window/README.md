# Restricted rational approximation and native initial-window exclusion

Follows [#818](https://github.com/Samsen879/a303656/pull/818). Eventual exclusion for a growing family is ineffective as to the exact native exponent. The elementary three-chart disjunction is effective but does not name which chart is empty; it is not a verdict for the original C₀. The streaming lower bound is for the specified state representation only.

**The native rounding obstruction is a restricted rational approximation to \(\sqrt2\).** Ridout’s theorem proves eventual empty initial-height windows in a genuine growing \(3,5\) family. Separately, an elementary argument certifies that **at least one of three explicit charts, including the original, has an empty narrow window**. Neither result identifies the original chart’s outcome. I did not evaluate its floor-surd residue or find an integer witness.

### Restricted approximation and eventual empty windows

Keep \(P,G,U,W\) fixed. Vary the even exponent \(C\) with \(K=C-U(P+1)/2\) and \(g=5^{C/2-16}\). Write
\[
Z=3^U-1,\qquad
\alpha_C=\frac{3^K Z}{12P\sqrt2\,5^{C/2}}.
\]
The previous true-height argument requires \(0<\alpha_C-|s|<g^{-13/50}\) in the narrow window \(0<n-H\le Gg^2/(16\lambda^2)\). Set
\[
a_0=3^K Z,\qquad b_0=12P\,5^{C/2}|s|,\qquad a/b=a_0/b_0
\]
with \(a/b\) reduced. The approximation is
\[
\bigl|a/b-\sqrt2\bigr|=\sqrt2\,\frac{\alpha_C-|s|}{|s|}.
\]
With \(|\ell|_\ell=\ell^{-1}\), cancellation of \(\gcd(a_0,b_0)\) costs no loss in the following weighted bound:
\[
b^{2+\eta}\bigl|a/b-\sqrt2\bigr|
\prod_{\ell=3,5}|ab|_\ell
\le 12PZ\,b_0^\eta\,(\alpha_C-|s|).
\]
Indeed the removed \(3,5\)-part squared is at most the square of the full gcd. Before reduction, the numerator contributes at least \(3^K\) and the denominator at least \(5^{C/2}\). Using \(|s|<\alpha_C\) gives the displayed bound.

At the original exponent, \(\eta=1/10\) makes the right side at most \(5^{U+17}g^{-123/1000}<1\). Thus an original hit would be a genuine exception in Ridout’s finite set of restricted approximants. The theorem supplies no effective height cutoff locating this exponent relative to that set. [Ridout’s rational approximation theorem](https://www.cambridge.org/core/journals/mathematika/article/abs/rational-approximations-to-algebraic-numbers/9B22B10EFDE4FFC405FCAAFB12C67D3C) · [Baker and Coates on the effective cutoff problem](https://doi.org/10.1017/S0305004100051082)

The same calculation with smaller \(\eta>0\) shows that, for any fixed \(\epsilon>0\), eventually \(\operatorname{dist}(\alpha_C,\mathbb Z)>g^{-\epsilon}\). The finitely many reduced approximants cannot recur at unbounded \(C\), since their errors would tend to zero. This also gives a larger eventual empty window:
\[
0<n-H\le \frac{H-h_1}{\lambda}\,g^{-\epsilon}.
\]
The exact quotient and anchor identity from the height argument give
\[
|\alpha_C-|s||=O\!\left(
g^{-\epsilon}+g^{-(9/25+\epsilon)/2}+g^{-13/50}
\right)
\]
in that window, contrary to the restricted approximation bound with a smaller positive exponent. This assertion concerns the growing chart family with \(|p|\le104g\) and the original marks imposed. The progression below preserves chart integrality and the low \(2\)- and \(5\)-adic data used in the height proof.

### An effective three-chart disjunction

Let \(C_0=20186395111860173428050\), \(\nu_0=C_0/2-16\), and set
\[
J=18013247494515000,\qquad
d=J\left\lfloor\frac{19\nu_0}{100J}\right\rfloor
 =1917690328266066900000 .
\]
Take \(C_i=C_0+2id\) for \(i=0,1,2\). These are actual exponent changes with the same \(K=C-U(P+1)/2\). Their normalized \(\delta,T\) are integral and retain \(v_5(\delta)=4,\ T\equiv4\bmod5,\ T\) odd. The six physical marks can still be required at each chart. The argument does not require their projected direction menus to be identical.

If all three narrow windows had a hit, write \(\alpha_{C_i}=s_i+e_i\) with \(s_i=|s|>0\) and \(0<e_i<5^{-13\nu_i/50}\). The exact recurrence is \(\alpha_{C_{i+1}}=(9/5)^d\alpha_{C_i}\). Therefore
\[
5^d s_{i+1}-9^d s_i=9^d e_i-5^d e_{i+1}.
\]
The right side has absolute value \(<1\) because \(100d\le19\nu_0\) and \(9^{19}<5^{26}\). Both integer differences must vanish. Composing them forces \(5^{2d}\mid s_0\), but \(0<s_0<5^{37\nu_0/100}<5^{2d}\). Thus at least one of the three windows is empty, even before applying the physical marks to the surviving directions. This is an effective disjunction, not a verdict for \(C_0\).

### A precise barrier to modular streaming

A recurrence that stores only \(\lfloor x\rfloor\bmod R\) and the **exact fractional part** of \(x\) cannot uniformly compute
\[
\left\lfloor L(9/5)^d x\right\rfloor\bmod LM,\qquad M=4\,074\,886,
\]
unless \(5^dM\mid R\). To prove this, compare \(x\) and \(x+R\), which have identical stored state. If their scaled difference is nonintegral, varying the fractional part yields two consecutive possible floor differences, which cannot both vanish modulo \(LM\). If it is integral, agreement requires \(LM\mid LR(9/5)^d\), equivalent to \(5^dM\mid R\). Conversely that divisibility suffices.

So this particular exact streaming method needs at least \(d\log_2 5+\log_2 M\) bits of residue capacity. The bound concerns the stated state representation and uniform correctness. A specialized algorithm using the fixed algebraic input remains possible.

### Standalone replay

```python
from fractions import Fraction as Q
from math import lcm, prod

pr = (103,127,131,151)
P = prod(pr)
G = 72*P*P
C0,U,W = 20186395111860173428050,696150,156026934144900
offset = U*((P+1)//2)
nu = C0//2-16
J = lcm(8,6,4*5**4,*[p*(p-1) for p in pr])
d = J*((19*nu)//(100*J))

assert 200*d>37*nu and 100*d<=19*nu and 9**19<5**26
assert 12*P<5**14 and 123*nu>1000*(U+17)
assert 1000*(C0-offset)>=999*C0 and 4*(U+W)<C0
assert 2*(U+W)<C0-offset and C0-offset+U<C0
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G

def dif(C,m):
    K,M = C-offset,m*G
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    u,v = (H-h1)%M,(h1-h2)%M
    assert u%G==v%G==0
    return u//G,v//G

Cs = [C0+2*i*d for i in range(3)]
for C in Cs:
    assert dif(C,2)[1]==1
    assert dif(C,3125)[0]==1875 and dif(C,5)[1]==4
print(J,d,Cs)

M,L,n = 2*103*131*151,125,3
def digit(x):
    y = L*Q(9,5)**n*x
    return (y.numerator//y.denominator)%(L*M)

x = Q(7,13)
R = 5**(n-1)*M
assert digit(x)!=digit(x+R)
assert digit(x)==digit(x+5*R)
print(digit(x),digit(x+R),digit(x+5*R))
```

Verified output:
```text
18013247494515000 1917690328266066900000 [20186395111860173428050, 24021775768392307228050, 27857156424924441028050]
392 407488992 392
```
