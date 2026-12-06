# Per-residue activation and compilation of an original point certificate

This refines `FINITE_PALETTE_THEOREM.md`. All notation P,L,hp,h2,M,R,C is as there.
It is a structural theorem, not an assertion that any actual original counterexample
certificate has been found.

## 1. Exact residue-dependent robust shift

Put

\[
 M^*=4RM=2^{h_2+2}\prod_{p\in P}p^{h_p+1}.
\]

Define `Good*(r)` to mean:

* `v2(r)<=h2` and its signed odd part is1 mod4;
* for every p in P, `vp(r)<=hp` and `vp(r)` is even.

All valuations here are finite, so zero is not `Good*`. This predicate depends
only on r modulo M*. For every residue b modulo M*, set

\[
 \sigma_P(b)=\min\{3^c+5^d:c,d\ge0,\ \operatorname{Good}^*(b-3^c-5^d)\},
\tag{1}
\]

with an empty minimum equal to infinity. Then

\[
 \sigma_P(b)<\infty
 \quad\Longleftrightarrow\quad
 (b\bmod M)\notin\mathcal C_P,
\qquad
 \sigma_P(b)\le H_P\text{ whenever finite}.
\tag{2}
\]

The forward direction follows because a robust-safe row contradicts full cover.
The reverse direction is the explicit smoothing lemma applied to the ordinary
representative n=b; the resulting row has actual nonnegative exponents, satisfies
Good*, and is at most HP. Its residual may be signed at this intermediate stage.

### It is an exact finite optimization

The base5 period modulo M* is exactly `4LR`. Let

\[
 \gamma^*=v_3(M^*),\qquad
 C^*=\gamma^*+\operatorname{ord}_{M^*/3^{\gamma^*}}(3).
\]

The minimum (1), when finite, is attained among

\[
 0\le c<C^*,\qquad0\le d<4LR.
\tag{3}
\]

Reducing either exponent into its genuine eventual period preserves Good* and
weakly reduces the actual positive integer `3^c+5^d`. This proves equality of
the finite minimum with the unrestricted minimum; it is not a numerical guess.
Any verified periods may replace exact orders if a larger search rectangle is
acceptable. The formulas are finite, not necessarily computationally practical.

## 2. The sharp certificate dichotomy supplied by this method

Suppose an accepted original #3449-style certificate proves that every active
label of a particular n fails, using Q4 certificates or certified inert primes
from the collected finite set P. Then precisely one of the following applies:

1. `n modM` belongs to CP. The full exponent set is covered. Compile an actual
   all-exponent AP certificate for `n modM`; every ordinary m>1 with
   `m=n modM` is an original counterexample.
2. `n modM` does not belong to CP. Then necessarily
   \[
   \boxed{n<\sigma_P(n\bmod M^*)\le H_P.}
   \tag{4}
   \]

Indeed, if `n>=sigma`, the exact minimizing shift is an active original row of
the same n and is safe at every allowed failure channel, contradicting the
accepted certificate. This is a constraint on the **resources and activation of
each full point certificate**, stronger than merely saying that bounded palettes
cannot stay bounded along a counterexample sequence unless they give an AP.

The statement does not require that every finite CP is empty. If they are all
empty, then any unbounded sequence of genuine original counterexamples forces
at least two odd-valuation inert primes beyond every fixed P at some active
residual, once n passes the associated threshold. Such prime escape is not a
contradiction and does not solve the original problem.

## 3. Concrete AP compiler contract

Input: one accepted complete original point certificate, its exact n, and all
certified primes explicitly used by any row. Include Q4 as its own channel.
Never include only the first prime from a row if the source format's proof uses
another prime; the compiled P must include every prime relied on by the source.

1. Independently verify the original certificate through the #3449 kernel.
2. Rebuild P from the accepted proof data, check inertness and prime certificates,
   compute a verified common exponent L with each hp even, and reconstruct M.
3. Use exact modular arithmetic on every phase `0<=c<C,0<=d<L`, retaining c=0,
   d=0, the nonunit 3-tail and all colliding original labels. Check predicate b
   for `n-3^c-5^d`.
4. If all phases are b-blocked, output `ORIGINAL_AP_COUNTEREXAMPLE` with a
   complete finite phase proof and modulus M.
5. Otherwise reconstruct an explicit not-low-blocked phase, smooth the same n,
   and either exhibit the active row contradicting the input certificate, or
   return `ACTIVATION_GAP` with its actual shift and literal inequality shift>n.
   An exact sigma computation can replace the first smooth witness and gives
   the strongest gate (4) within this bounded-valuation method.

The compiler does not need to trust giant powers: local depths are certified by
modular exponentiation modulo `p^{hp+1}` and `2^{h2+1}`; the activation inequality
does require exact positive integers or a separately proved comparison.

### AP verifier

The AP verifier must independently check:

* all prime certificates and p=3 mod4;
* positive L, exact hp, hp even, exact h2 and reconstructed M;
* verified period for3 on the coprime factor and every initial3 exponent below
  gamma; `5^L=1 modM` suffices for the second period;
* all phase pairs, not merely selected rows or a rectangle copied from another
  modulus;
* each assigned low odd valuation, or binary depth<=h2-2 with oddpart3;
* no zero residue is marked bad and the actual AP residue lies in `[0,M-1]`.

The original bound n>=HP is not an AP verifier assumption. A completed all-phase
cover is sound for every n>1 in that AP. The bound was only used to infer that a
full point certificate must compile or violate its own activation constraints.

There is no known positive test instance of `ORIGINAL_AP_COUNTEREXAMPLE`; supplying
one would already disprove A303656. Test the accept path on an explicitly typed
restricted-menu AP, then require rejection when that proof is mislabeled original.

## 4. A complete unbounded local certificate with small activation

For P={3,7}, the robust modulus M*=296352 is small enough to verify all residues.
The independently checked finite list of20 distinct original shifts has maximum
3126 and is covered by21 labels because shift28 has two. Therefore

\[
 \forall n\ge3126,\quad\exists(c,d)\in D(n):
 \operatorname{Good}^*(n-3^c-5^d).
\tag{5}
\]

The finite residue table establishes (5) for every unbounded n by periodicity
and actual activation. It is **not** the assertion that the same residual is a
sum of two squares. It is also not a new finite A303656 height computation.

Because producer enumeration processed all original shifts in numerical order
up to3126, the last31 residue classes have no robust-safe row at a smaller shift.
Thus the maximum robust sigma for this specified predicate is3126. This is not
a claim that3126 is the optimal cutoff for the unrestricted P-safe predicate,
which can allow larger even valuations.

The two source files are `robust_small_certificate.json` and
`verify_robust_certificate.py`; the latter checks each residue using literal
sets modulo32,27,343 and preserves both labels of28.
