# CORE-X13 · Simultaneous split contraction and norm lifting

Inputs: [#3843](https://github.com/Samsen879/a303656/pull/3843) at `55983b89ddfc12ccc7797ae605e174f4a2ad99de` and public wave4/integration. Write N(z)=z z̄ and S(n)={3^c+5^d≤n : c,d≥0}. A zero residual gives a witness immediately. Below all tested residuals are positive.

## An infinite simultaneous obstruction on both hard progressions

For **every** integer Q>1 with all prime factors 1 mod 4 and gcd(Q,30)=1, and each r in {21,45}, there are arbitrarily large n≡r mod 60 with an actual witness at shift 4 and a physical submenu of distinct shifts of size Ω_Q((log n)^2) on which **every** divisor p^k|Q contracts to a positive nonnorm. More precisely, let L be any common multiple of 2 and of the orders of both 3 and 5 modulo 49Q. For the constructed targets retain c≥3, c≡3 mod L and d≥L, d≡0 mod L, with both powers ≤n/4. Then every residual R in this submenu has Q|R and v_7(R)=1. In particular R/Q is in [n/(2Q),n/Q) and is coprime to 30.

Proof. The shifts in these classes equal 28 modulo 49Q. Take n=4+N(z). Impose N(z)≡31 mod 49, N(z)≡24 mod Q and N(z)≡r−4 mod 60. The first congruence is soluble because every nonzero element of F_7 is a norm from F_49 and a nonzero coordinate lets us lift by one digit using an invertible derivative. For the second, choose a square root i of −1 modulo Q by lifting at each split prime and applying CRT. Then set x+iy=24 and x−iy=1 modulo Q, with i here the chosen residue, and solve for x,y. For the third use x,y congruent to 4,1 or 4,5 respectively. Coordinate CRT gives a full lattice coset and arbitrarily large targets. The residual is 7 modulo 49. Coprimality to 30 follows from odd n, c≥1, and 3^c mod 5 in {2,3}, since c is odd and d≥1. Dividing by Q preserves these properties.

For the distinctness bound take C=floor(log_3(n/4)), and also impose d≥h, where h is least positive with 4·5^(h−1)>C. If d<d' give the same shift, then 5^d divides 3^c−3^c'. The order of 3 modulo 5^d is 4·5^(d−1), by the binomial lift from 3^4=1+16·5. As |c−c'|≤C, equality is impossible unless c=c', which would imply d=d'. For equal d the c labels are already injective. There are Ω_L(log n) c labels and Ω_L(log n) d labels, since h=O(log log n). Q and L are fixed for this asymptotic. One may take an increasing sequence of Q and choose n separately for each. The theorem neither controls other shifts divisible by Q nor asserts that the full #3843 family or any complete multiprime selection fails.

## Exact coupling and an obstruction to finite-offset nonlinear lifts

For any same-target set of allowed pairs (s,Q), Q>1 split-supported, Q|(n−s) and n−s>0, a successful contracted test exists iff some retained s has v_q(n−s) even for **every** inert prime q≤n−s. Every such valuation survives every division at that s. Thus the exact pointwise coupling needed is an uncovered shift in the union of the inert odd-valuation sets on the retained menu. Split divisibility by itself provides no bound on that union. For an adaptive rule to close induction the required conclusion must hold on the menu the rule actually produces, for every target in its claimed domain.

Consider a smaller witness m=N(z)+t and a parent n=Qm+s with Q=N(π)>1. For a parent shift u, the required norm is QN(z)+B−u, where B=Qt+s. If B is itself an allowed shift, multiplication by π supplies that witness. For any fixed finite set U of integer shifts omitting B, and any coordinate congruence cell z≡z₀ mod M, there is a subcell on which **all** QN(z)+B−u, u∈U, are positive nonnorms for sufficiently large |z|. This rules out a lift into U valid on the whole cell, even with arbitrary nonlinear coordinate maps and a choice depending on the full input coordinates. The same conclusion applies to any finite menu assigned locally on that cell.

For each u choose a distinct inert prime q not dividing MQ(B−u). There are infinitely many inert primes by the Euclidean argument applied to four times a product of listed primes minus one. Impose N(z)≡(u−B+q)/Q mod q². The right side is a unit. The field norm from F_(q²) onto F_q is surjective by cyclicity of the multiplicative group, and adding q to a suitable coordinate adjusts the next digit with invertible derivative. Coordinate CRT gives the subcell and forces valuation exactly one on each output candidate. The smaller witness remains valid throughout when t is a physical shift. This argument gives no obstruction when U grows with z without any cell on which its choices are bounded.

## Nonlinear coordinate identity and remaining frontier

For any input w=πz=x+iy and gain D=B−u, a displacement a+ib solves the lift exactly when
```
2ax + 2by = D − a² − b².
```
For a nonzero displacement with g=gcd(a,b), the input locus is an integer affine line precisely when 2g divides the right-hand side. For instance b=1 and a=j give the polynomial parametrization y=(D−j²−1)/2−jx, with j²≡D−1 mod 2, and output (x+j,y+1). This proves a family of nonlinear identities without a split-prime choice at the coordinate step. Covering all inputs by displacements and physically allowed gains remains the open step. The finite-offset subcell obstruction applies even if the displacement is unbounded.

## Deterministic checks

```python
from math import isqrt

# Q=13*17, both hard progressions, one common n per progression.
Q = 13*17
L = 336
assert all(pow(g, L, 49*Q) == 1 for g in (3, 5))
for r in (21, 45):
    # Find coordinates in three small local controls, then use coordinate CRT.
    mods = (49, 13, 17, 60)
    residues = (31, 24, 24, r-4)
    pairs = [next((x,y) for x in range(m) for y in range(m)
                  if (x*x+y*y-v)%m == 0) for m,v in zip(mods,residues)]
    M = 49*Q*60
    x,y = [sum(pair[i]*(M//m)*pow(M//m,-1,m)
               for pair,m in zip(pairs,mods)) % M for i in (0,1)]
    assert (4+x*x+y*y)%60 == r
    # Check the actual first submenu shift by reducing before making large n.
    s = 3**3+5**L
    x += M*isqrt(4*s+M*M)
    n = 4+x*x+y*y
    assert s <= n//4 and (n-s)%49 == 7
    assert all((n-s)%p == 0 and ((n-s)//p)%49 == 7*pow(p,-1,49)%49
               for p in (13,17,Q))
```

The two controls test exactly one retained shift per progression. The proof supplies the rest of each stated submenu. A303656 remains open.
