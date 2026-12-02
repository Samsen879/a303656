**Any finite inert-prime cover of the frozen H91 orbit must use a Pell–Wieferich prime with a specific odd carry.** Ordinary inert primes can always be passed in increasing prime order. The other potential source of exceptional behavior, primes dividing the frozen step \(S\), is absent: I checked every one of the 74 primes \(p\equiv3\bmod4\) dividing \(S\), and none ever divides \(W\) on the orbit.

This gives a constructive line for finite prime constraints and identifies what a global covering proof still needs. It does not produce an integer passing all inert primes. The SHA-pinned replay passed the nine positive identities, all 47 negative checks, and the exact \(e=73\) gate. No tenth witness was found.

### Ascending-prime construction

Write \(V(t)=W(Z_{E+St})\). For an inert Gaussian prime \(p\equiv3\bmod4\), let
\[
d_p=\operatorname{ord}_{p}(\gamma^S),\qquad
h_p=v_p(Z_{S d_p}).
\]
All prime factors of \(d_p\) are smaller than \(p\). Indeed, for \(p\nmid250\) the order divides \(p-(250/p)\), and \(p+1\) is even. Thus the base address \(r=t\bmod d_p\) has already been decided when the construction reaches the \(p\)-adic coordinate of \(t\).

On an active address \(r\), put \(a=v_p(V(r))\). The exact possibilities on \(t=r+d_pj\) are

| Base carry | Valuation on the branch |
|---|---|
| \(a<h_p\) | Constant, equal to \(a\) |
| \(a\ge h_p\) | \(h_p+v_p(j-\xi)\) for a unique \(\xi\in\mathbb Z_p\) |

For the proof, a difference \(j-j'=p^b u\) with \(p\nmid u\) changes \(Z\) first at precision \(p^{h_p+b}\), with leading coefficient a unit times \(uX\). The derivative of \(W\) is \(8Z(50Z^2+9)\). At a root of \(W\), the possible exceptional primes for this product or for \(X\) are \(3,5,11,23\). The inert ones divide \(S\) and are inactive by the exhaustive check below. Hence the divided difference has unit slope. This proves the constant case and gives the unique center in the second case by successive lifting.

In the flexible case, one or two digits of the new \(p\)-adic coordinate suffice to choose a **finite even valuation**. If \(h_p\) is even, choose \(j\not\equiv\xi\bmod p\); if it is odd, choose \(j\equiv\xi\bmod p\) and \(j\not\equiv\xi\bmod p^2\). Neither choice changes a smaller-prime condition. A nonroot address already has valuation zero.

Consequently a branch can block this construction only if
\[
\boxed{v_p(V(r))\text{ is odd and }v_p(V(r))<h_p.}
\]
For \(p\nmid S\), \(h_p\) equals \(v_p(Z_{\,p-(250/p)})\), since the two exponents are multiples of the same order modulo \(p\), with quotient a \(p\)-adic unit. Thus a blocking prime off \(S\) must satisfy the genuine Pell–Wieferich condition \(\gamma^{\,p-(250/p)}\equiv1\bmod p^2\).

### What this settles about a cover

- **Every finite panel containing only primes without blocking branches has an entire arithmetic progression of actual passing indices.** Choose the digits in ascending prime order, then apply CRT to the finitely many digits used.
- **For a finite panel with blocking primes, all primes above its largest blocking prime can be removed from the covering decision.** If the prefix through that prime has a passing index, fix its finite residue constraints and extend through the remaining primes by the same construction.
- **The all-prime gap is precise.** In \(\widehat{\mathbb Z}\), permit the value \(V=0\) at an individual \(p\)-adic center as well as finite even valuation. Each accepted set is closed. If their intersection is empty, compactness gives a finite universal cover, and that cover must contain a blocking prime as above. A nonempty intersection gives simultaneous profinite feasibility. It need not contain an ordinary integer \(t\). For a finite panel, any accepted centers can be perturbed to sufficiently high finite even valuations while preserving all the other finitely many digits, so the finite covering statement applies to actual nonnegative indices.

This reduction uses the full necessary-and-sufficient inert-valuation criterion and places no restriction on the complexity of possible integer coordinates. The unresolved step is either to control the blocking primes and the remaining infinite-prime tail at a literal index, or to construct exact coordinates directly.

### Arithmetic controls and offline replay

The complete factorization check found 98 distinct prime divisors of \(S\). Its 74 inert primes account for just 75 actual period addresses, all with \(W\) a unit. At the ordinary prime \(1439\), the same frozen base address \(t\equiv205\bmod719\) has valuation one at \(t=205\) and valuation two at \(t=1010400\). This verifies the digit repair in the original \(W\). It is a local control.

### Replay
Run `python3 -I -B replay.py h91_crossphase.py` with the SHA-pinned [protected fixture](https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py). Root replay passed the protected 9/47/e=73, all inert step divisors, and the literal 1439 repair. The conclusion is for finite or profinite constraints, not a tenth witness.