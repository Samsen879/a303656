# A five-row denominator obstruction on the complete Kummer fibre

**Five local 2-descent rows rule out integer lifts on the full rational square-class fiber of the $Z=24,\ D=105107165$ control.** They force $v_5(x(T))\equiv v_{29}(x(T))\pmod2$ for every rational half-translate $T$ with $x(T)\ne0$. The seed requires opposite parities for an integer lift. This proof uses neither a height bound nor a Mordell–Weil computation.

### Independence of the half-translate

Write $C=AD,\ E=BD$ and $f(x)=x(x-C)(x-E)$. For a root $e_i$, define $\delta_i(T)$ as the square class of $x(T)-e_i$, with $\delta_i(O)=1$ and $\delta_i((e_i,0))=f'(e_i)$.

These maps are homomorphisms. For a nonvertical chord or tangent, evaluating $f(X)-L(X)^2$ at $e_i$ gives the square-product identity for the three intersections. If the line passes through $(e_i,0)$, differentiate there instead. The root is simple and the other two factors multiply to $f'(e_i)$, which gives exactly the exceptional value above. Vertical chords pair equal square classes.

The joint kernel is $2E_D(\mathbb Q)$. For the reverse inclusion in this assertion, take square roots $a_i^2=x-e_i$ with product $-y$, allowing a zero at a torsion point. Put $s_1=\sum a_i$ and $s_2=\sum_{i<j}a_i a_j$. Subtract the square of the line $-y-s_1(X-x)$ from $f(X)$. The result is $(X-x)(X-x-s_2)^2$, so the tangent point above $x+s_2$ doubles to $(x,y)$. Thus every rational point on the designated fiber is $P+2T$.

Two choices of $T$ differ by rational two-torsion. The exceptional first-coordinate classes are $1,AB,AD,BD$, so at primes dividing squarefree $D$ and coprime to $AB$, changing the half-translate toggles either every parity or none. **Parity differences are intrinsic.**

For this seed, $h-s=5$ and $h+s=29\cdot101\cdot7177$, so the denominator orientations at 5 and 29 are opposite. The transport law says they can become equal only when
$
v_5(\delta_0(T))+v_{29}(\delta_0(T))=1\pmod2.
$
There is no missing chord case. If $2T=O$, the lift returns the seed and both reciprocals have denominators. Nonzero torsion cannot equal $2T$ or $P+2T$, since its valuation triple at 5 is nonzero whereas both of those points have trivial local classes there. For the remaining $T$, $x(2T)-AD$ is a square, while $x(P)-AD<0$. The chord through $P,2T$ is therefore nonvertical and uses two distinct points.

### Five-row certificate

Use the four local bits $(\nu_0,\chi_0,\nu_1,\chi_1)$, where $\nu_i$ is the valuation parity of $\delta_i$ and $\chi_i$ is the nonsquare bit of its unit part. The following rows vanish for every rational $T$.

| Prime | Vanishing row | Induced binary mask on the ordered basis in the replay |
|---:|---|---:|
| 3 | $\nu_0+\nu_1$ | 8 |
| 113 | $\nu_1+\chi_1$ | 10880 |
| 5 | $\chi_0+\nu_1$ | 24762 |
| 101 | $\nu_1+\chi_1$ | 2566 |
| 7177 | $\nu_0+\chi_0+\nu_1$ | 18356 |

At 3, $v_3(E)=2$ and $C\equiv1$. The isolated root $C$ forces $\nu_1=0$. If $v_3(x)=1$, the unit part of $x(x-E)$ is a square and $x-C\equiv-1$, a contradiction. Odd valuation above 2 is also impossible. Negative valuations of $x$ are even because the cubic leading term dominates.

At 113, $E\equiv0$, $C\equiv-D$, and $D$ is a square unit. If $x\equiv0$, then $x-C\equiv D$. Otherwise $x(x-E)$ is a square unit. Negative valuations give three equal local classes whose product is a square. Thus $\delta_1$ is locally trivial.

At each of $5,101,7177$, the only possible local triples are the identity and the three torsion triples. If $v_p(x)\le0$, the three classes coincide and have square product. Otherwise $x$ must approach exactly one root to depth at least two, since valuation three of $f(x)$ is odd. The other two differences have the classes of the corresponding torsion differences, and their product determines the third. The replay checks the three masks on those torsion triples.

The global support basis is also elementary. Away from $DAB$, a root difference can have odd valuation only if another root shares its residue, which is impossible. At primes dividing $A$ the only linked coordinates are $0,1$, and at primes dividing $B$ they are $0,2$. At $p\mid D$ use the two generators $(p,p,1)$ and $(p,1,p)$. The real sign is either all positive or $(+,-,-)$. On this basis, XOR of the five masks is **1920**, exactly $v_5(\delta_0)+v_{29}(\delta_0)$. It vanishes, contradicting the required value 1.


### Standalone replay


Run `python3 -B replay.py`. The obstructed Z=24 control is outside the Pell conic, and the actual frozen norm questions remain open.
