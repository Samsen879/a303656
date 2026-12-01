# Canonical prime-power rejection basis for native D=13 exact limbs

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The finite result is a safe arithmetic screen on the specified interval, not a new witness, global exclusion, or runtime claim. Run `python3 -I -B replay.py`; it generates exact finite stock guards and tests the sole-witness minimality restricted to bounded divisibility tests.

The canonical prime-power basis reproduces **1,776 → 1,163** on the existing interval. It finds **18 effective moduli**, each with a candidate it alone rejects. In particular, **42 candidates have 25 as their sole witness**. The replay uses the same interval and cutoff $127$.

### Canonical rejection basis

For a candidate limb $Z=Tj$, first check $T\mid Q$. If this fails, the whole stride is impossible. Otherwise set $R=Q/T$. For a cutoff $H$, generate
$
\mathcal B_H(R)=\{p^{v_p(R)+1}\mid p\text{ prime},\ p^{v_p(R)+1}\le H\}.
$
Every member certifies rejection when it divides $j$. Conversely, if any modulus $q\le H$ divides $j$ but fails to divide $R$, some member of $\mathcal B_H(R)$ divides $q$. This covers composite witnesses and primes dividing the stride as well as unit primes. The basis is the set of divisibility-minimal nondivisors of $R$ up to $H$.

The checker computes the needed valuations from $\gcd(R,\operatorname{lcm}(1,\ldots,H))$. It obtains this gcd from $Q\bmod(T\operatorname{lcm}(1,\ldots,H))$, so it needs neither a factorization of $Q$ nor the full quotient $Q/T$.

The generated basis includes the native residual powers. For instance, 16 occurs on both limbs and 13 occurs on the $X$-limb. The existing dyadic, 13, and 29/53 projection conditions make those extra guards ineffective on this cohort. The 18 effective guards are shared by both limbs. A composite witness that rejects a candidate with sole witness $\beta$ must be a multiple of $\beta$, so it cannot serve two candidates with distinct sole witnesses. Thus **18 is minimal on this cohort among bounded tests of the form $q\mid j,\ q\nmid R$**.

### Standalone replay

This regenerates the squared 29 and 53 projections, all four signed high-limb brackets, the canonical basis, and the sole-witness counts. It needs Python 3.10+ and no project files.


Dependencies: #2339, #2432, #2440, #2444.
