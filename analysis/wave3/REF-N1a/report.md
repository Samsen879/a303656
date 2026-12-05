# REF-N1a independent review: ACCEPT
Read [N1a at the exact submitted head](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md). No change to the claim is required. The referee reconstructed the characteristic check, the cyclotomic-number bijection and the precise first-level transport independently. See the accompanying card for each verdict.

**Scope.** For periods \(h_3,h_5\) divisible by \(M\), fix \(a\bmod(h_3/M)\) and \(b\bmod(h_5/M)\) and vary their last digits independently. The two traces are each bijective to a true coset of order \(M\), hence a joint product bijection holds on that specified block. This is not a bound on an arbitrary lift-section, the entire higher-order quotient, or the projection asking whether some higher lift works. It is not valid for an opposite-coset zero target, which can make a full line. The line budget in §5.3 applies to a single common plane only.

**Replay** (independently rerun before archive):
```python
from itertools import product
def hit(A, B, p, u=1, v=1, z=2):
    return {(a,b) for a,b in product(A,B)
            if (u*pow(9,a,p)+v*pow(25,b,p)-z)%p==0}
S=hit(range(9),range(9),19)
assert S=={(0,0),(2,8),(5,5),(7,2),(8,4)}
assert len({(a%3,b%3) for a,b in S})==4
assert len(hit([0,7,8],[0,4,2],19))==3
assert len(hit([2,5,8],[2,5,8],19))==2
assert hit(range(3),range(3),7,v=5,z=0)=={(0,1),(1,0),(2,2)}
```

**Boundary.** No global covering theorem follows. All local targets must be fixed across lower fibres and one common pair must avoid them all. Time observations, not net research time: R1+R2 9 min 33 s; report and card untimed. Original cutoff and scope unchanged.
