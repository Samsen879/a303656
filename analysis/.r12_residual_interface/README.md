# Certified residual-ray interface with explicit unknowns

**Both mandatory-square residuals at $k=14809874775616$ remain unknown.** The corrected rays pass at the modulus primes, and the fixed $12$-bit Pell-compatible panel found no new divisor. I also checked the first eligible split and inert primes beyond the panel in each row. All four missed.

### Literal prefilter

Write $m=R+Mk$, $Z=2yw$, and $H=y^2+250w^2$. For $N_C=1+C(Z/3)^2$, $C=30,150$, a divisor $q\nmid30$ requires a Pell state $(y,w)\bmod q$ satisfying
$
 Z^2=-9/C,\qquad H^2=1+250Z^2,\qquad
 y^2=(H+1)/2,\qquad w=Z/(2y).
$
This gives at most eight states. The norm-one group modulo $q$ is cyclic of order $n_q=q-(10/q)$. Since the actual state is an $m$-th power, retain only candidates with $P^{n_q/\gcd(n_q,m)}=1$. Then compare the retained states to the single literal state $\beta^m\bmod q$.

| Row | Candidates through 4096, split / inert | First eligible split prime and $N_C\bmod q$ | First eligible inert prime and $N_C\bmod q$ |
|---|---:|---:|---:|
| $A$ | 7 / 8 | $4349,\ 1669$ | $4363,\ 1004$ |
| $B$ | 21 / 15 | $4133,\ 3488$ | $4283,\ 1070$ |

The panel excludes the known removal prime $79$ from the $A$ count. The removed primes have exact valuation two. The residual units at the removed primes are $A/79^2\equiv49\bmod79$ and $B/10374487^2\equiv9574514\bmod10374487$. The real ray residues remain $829\bmod1110$ and $37\bmod42$, respectively.

There is no local ray obstruction at primes dividing $2D$. With $N=H^2-4DT^2$, set $J=0$ and solve $S(H-DS)=T^2$. At odd primes dividing $D$, the derivative is $H$, a unit modulo the prime. At $2$, $S=0\bmod2$ is a simple starting root since $T$ is even and $H$ odd. Removing the mandatory square divides the coordinates by a unit at these places, preserving the corrected ray. At the removed prime itself the residual is a unit, hence a local norm from the unramified quadratic field. These local checks leave the existence of an integral lift open. [Unramified unit norms](https://openmaths.org/courses/LG-GAL/representations-of-weil-groups.html)

### Exact interface and refusal rule

For an exact $H,N$, supply rows $(g,[(b_i,r_i)])$. A row certifies $g^2\mid N$, pairwise coprime blocks with product $Q=N/g^2$, and $r_i^2\equiv-D\bmod b_i$. **Within that row, the test is necessary and sufficient.** Try independent signs on the blocks, join them by CRT, and reduce the corresponding norm-$Q$ ideal lattice in the maximal order. It has a generator exactly when the shortest element has norm $Q$. Test the generator up to sign **after multiplying by $g$**. `CONIC` returns exact $S,J$, with the conic identity and coordinate gcd checked.

For a global `NO`:

- A certified odd valuation at an inert prime suffices.
- Otherwise the code requires a verified prime-power inventory of $N$ and completed coverage. For each split $p^e$, the exponent in $g$ can range from $0$ to $\lfloor e/2\rfloor$. At an inert prime it is forced to $e/2$. A row covers its $g$ completely when every remaining prime power is a separate block and all signs were tested.

Incomplete square coverage, unresolved internal block orientations, or an exhausted budget return `UNKNOWN`. The literal run uses modular data throughout. Neither full cofactor nor a certified root packet for it was available. I checked the interface against 981 direct enumerations across both maximal orders.


Run `python -B replay.py` and `python -B verify.py`. The root replay verifies the literal modular controls. The second script checks both outcomes against 1,635 independent bounded direct enumerations and refuses insufficient coverage or budget. 'Inert' in the NO rule is for the conic order of discriminant involving -D.
