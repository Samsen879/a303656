# A minimal local–global failure in the four-weight selector model

For four distinct actual weights \(S_i=3^{c_i}+5^{d_i}\le n\) with nonnegative exponents, consider the penalty model
\[
x^2+y^2+\sum_{i=1}^4(P+S_i)z_i^2=n+P,\qquad \sum_{i=1}^4 z_i=1,\quad P\in\mathbb Z_{\ge0}.
\]
A one-hot solution gives a true representation using one selected weight. Even with every local place soluble, an integral solution need not exist. The smallest original target \(n>1\) for this exact four-distinct-weight model is 17. Specifically choose \(S=(2,6,10,14)\), coming from \(\{0,2\}\times\{0,1\}\) in the exponent plane. For this menu at \(n=17\), every odd \(P\ge1\) gives local solubility at all places with no integral point; every even \(P\ge0\) fails at 2.

## Global and local statements

The one-hot residuals are \(15,11,7,3\), all \(3\bmod4\). With exactly two nonzero selector coordinates summing to 1, one absolute value is at least 2 and the contribution is at least \(4(P+2)+(P+6)=5P+14\). With at least three nonzero coordinates the contribution is at least \(3P+18\). Both exceed \(17+P\) for \(P\ge1\). Eliminating one selector coordinate gives a positive definite polynomial in five variables.

At each odd \(p\), choose a one-hot residual from \(15,11,7,3\) that is nonzero modulo \(p\), which is possible because their gcd is 1. The two sets of squares and the appropriate translate intersect over \(\mathbb F_p\), giving \(x^2+y^2\) with at least one nonzero coordinate, then Hensel gives a \(\mathbb Z_p\) point. At the real place a one-hot residual 15 is positive. At 2 and odd \(P\), choose the non-one-hot selector \((1,1,-1,0)\). Its residual is \(-2P-1\equiv1\bmod4\); subtract \(0\) or \(4\) so that it is \(1\bmod8\), and take the odd square root. At \(P=1\), this is \(x=2,y=\sqrt{-7}\). For even \(P\equiv0,2\bmod4\), the selector contribution is respectively \(2,0\bmod4\) since the number of odd selectors is odd. In both cases the required two-square residual is \(3\bmod4\).

For \(2\le n<17\), any four distinct selector residuals are between 0 and 14 and have the same parity, since every actual label is even. Exactly \(\{3,6,7,11,12,14\}\) in this range are not two squares, three of either parity. Thus a one-hot integral point exists for any such choice of four labels. This does not claim minimality for other auxiliary forms. The original target 17 already has \(17=3^2+0^2+3^1+5^1\), outside the restricted chosen menu.

```python
from itertools import product
from math import isqrt

for n in range(2,18):
    weights = {3**c+5**d for c,d in product(range(3),range(2))
               if 3**c+5**d <= n}
    norms={a*a+b*b for a,b in product(range(isqrt(n)+1),repeat=2)}
    bad={w for w in weights if n-w not in norms}
    assert len(bad)<4 if n<17 else bad=={2,6,10,14}
for P in range(8):
    if P%2:
        x=2 if P%4==1 else 0
        assert (-2*P-1-x*x)%8==1
    else:
        bad={(17+P-sum((s+P)*a*a for s,a in zip((2,6,10,14),z)))%4
             for z in product(range(4),repeat=4) if sum(z)%4==1}
        assert bad=={3}
print("PASS minimal four-weight selector and dyadic classification")
```
