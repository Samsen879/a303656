# CORE-X85 — Actual private-witness thresholds

Source pin: wave4/integration at b8d8c8c2fcbd70804e44a1f5ca260da33ae9abad. The target and complementary parity convention come from [#3910](https://github.com/Samsen879/a303656/pull/3910). The X83 setup is used as supplied in the task. This is a partial result.

Let Q be odd, N=24Q², and R_j=N−9^j−5 on the positive horizontal primitive block 1≤j≤m. All these rows belong to the complementary parity class (c,d)=(2j,1). In that entire parity class shifts are 6 modulo 8, so equality with N is impossible.

## Exact threshold at a fixed target

Let p≡3 (mod 4) divide R_j to exact order e>0. Here p≠3. Put t=ord_p(9), s=v_p(9^t−1), and T=t p^max(e−s,0). Since p^e is coprime to 9, the indices with valuation at least e are exactly j+kT. This follows from v_p(9^(th)−1)=s+v_p(h) for h≥1, by the binomial expansion or the usual lifting-the-exponent identity.

If e<s, every such index has exact valuation e. If e≥s, exactly one residue class of k modulo p must be deleted. Indeed modulo p^(e+1) the change in 9^(j+kT) from 9^j is k times a fixed unit times p^e. The deleted class is nonzero since the anchor has exact valuation e. The statement applies to all indices in the block, including those with k<0.

Write L=j−1 and H=m−j. If e is odd and p is private as an odd witness, e<s implies T>max(L,H). For e≥s it implies T>min(L,H) and 2T>max(L,H), since neither k=1 and k=−1 nor two steps on one side can both be deleted. These are necessary conditions. The exact test for privacy checks the valuation at all in-block multiples of t, since an index outside the valuation-at-least-e class may still have a smaller odd valuation. At N=24·511²=6266904, p=7 gives valuations 1,2,1 at j=1,4,7. Thus in the block 1≤j≤6 it is private as an odd witness although its order is 3.

Now screen every inert prime dividing any 9^h−1 for 1≤h<m. Denote their squarefree product by P. For each p|P one can choose Q mod p so 24Q² misses every shift, since 9 has order at most (p−1)/2 while 24 times the squares including zero takes (p+1)/2 values. Prime 3 never divides these residuals. If u is the smallest odd integer at least m, every remaining inert prime has t≥u and p≥2u+1. Also R_j/2≡1 mod 4. A nonnorm therefore has at least two distinct inert primes to odd valuation, and R_j≥2(2u+1)(2u+5). In particular any positive row below this quadratic threshold is a norm after screening. The bound uses two exact odd witnesses and the size of the individual normalized residual.

## Private witnesses can coexist on a growing block

For every m≥1 there is a progression of odd Q on which the whole prescribed block is positive, every screened prime is absent, and every row has its own inert witness of exact valuation one. There is a positive seed with log N=O(m³). The construction does not require that the prescribed block be the complete physical block.

Choose y=P if P>1 and y=5 otherwise. For each j set F_j=((9^j+5)/2)y²−48. It is positive and 3 mod 4, so has an inert prime p_j with odd valuation. It is coprime to 3 (j≥1 and 3 does not divide y). No other odd prime dividing y divides F_j. Consequently p_j is outside P. The p_j are pairwise distinct: a common prime would divide the difference of the two F values, hence 9^|i−j|−1. And Q≡2/y mod p_j gives p_j|R_j, since 24·4−(9^j+5)y²=−2F_j. This is a nonzero Q digit and a nonzero target digit. The derivative 48Q is nonzero modulo p_j, so among the lifts modulo p_j² exactly one is bad. None of these p_j can divide a different residual in the block, because it lies outside P.

For a small seed first impose only the mod-p_j conditions, the screens at p|P, and oddness, obtaining Q≡Q_0 mod M=2P product(p_j), with 0≤Q_0<M. In Q_0+kM each designated prime rules out one k class modulo p_j. Since p_j≥2m+1, each rules out at most one of k=1,…,m+1, leaving a seed with M≤Q<(m+2)M at which all valuations are one. Since M≥2(2m+1)^m, this seed gives positive residuals. Fixing that seed modulo M product(p_j) preserves all the screens and exact valuations, and every nonnegative lift preserves positivity. Finally log P≤sum_{h<m} log(9^h−1)=O(m²) and p_j≤F_j≤(9^m+5)y²/2, giving log N=O(m³) for the seed.

This rules out an unconditional contradiction from screening shared primes and assigning each row a private witness on a prescribed growable block. It does not decide whether the quadratic threshold can be reached after screening at the actual moving edge, nor whether the rest of the complementary parity class can be covered. No divisibility of N by the product of witness primes is used.

## Exact controls

At m=4 the screen is P=7 and y=7. The seed Q=9179588489 gives exact valuation one at 59, 71, 211, 2203 for j=1,2,3,4 respectively. At this same N, the complementary row j=7 is a norm, so the seed fails as a full-menu counterexample. Both controls can be checked with Python's standard library.

```python
from math import isqrt

def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

q = 9179588489
n = 24*q*q
witnesses = (59, 71, 211, 2203)
assert pow(9, 3, 7) == 1
for j, p in enumerate(witnesses, 1):
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
    assert (24*4 - (9**j+5)*49) % p == 0
    assert all(pow(9, h, p) != 1 for h in range(1, 4))
    assert valuation(n-9**j-5, p) == 1
    assert all((n-9**i-5) % p for i in range(1, 5) if i != j)
    assert (n-9**j-5) % 7
assert n == 10824516433**2 + 43648437771**2 + 3**14 + 5
assert all(6266904-9**j-5 > 0 for j in range(1, 8))
assert [valuation(6266904-9**j-5, 7) for j in range(1, 8)] == [1, 0, 0, 2, 0, 0, 1]
for m in range(1, 100):
    u = m if m % 2 else m+1
    assert 2*(2*u+1)*(2*u+5) >= 2*(2*m+1)*(2*m+5)
print("X85 exact controls passed.")
```
