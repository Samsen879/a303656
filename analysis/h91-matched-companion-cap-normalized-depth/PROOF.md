# H91: matched exponents and exact normalization of held lift digits

Use the original clock \(n=A+Bu\), \(A=E+St_0\), \(B=ST_0\), denominator \(Q=1621C^2\), and unit \(\gamma\) from [#3348](https://github.com/Samsen879/a303656/pull/3348). Let \(\beta=\gamma^2\). For two **assigned** reached residues \(y_i=\bar\beta^{n_i}\), let \(m_-,m_+\) be order multiples for \(y_1/y_2,y_1y_2\). Their two relations immediately imply
\[
\bar\beta^K=1,\qquad K=\gcd(m_-(n_1-n_2),m_+(n_1+n_2)).
\]
For distinct representatives \(K\mid m_-m_+|u_1-u_2|\gcd(B,2A)\): after stripping the two order multiples the gcd of sum and difference divides \(|u_1-u_2|\gcd(B,2A+B(u_1+u_2))\). The last gcd equals \(\gcd(B,2A)\), which is 600836544 in the original data.

**Normalize a matched cap without factoring the support.** Let \(M\) be a primitive support integer whose \(p\)-valuation at a matched prime is \(s\), the minimum of its two spectral depths. At a good Pell prime put \(N_p=p-(10/p)\); the depths are \(v_p(\alpha_i^{N_p}-1)\) for the assigned Hensel roots. Product and quotient preserve the minimum since the two original units are recovered up to squaring, a unit operation at odd \(p\). The exact primitive reciprocal factor of a companion of order \(m>2\) gives that valuation, by the factorization of \(w^{N_p}-1\) and the distinct root residues; a companion of order one uses its unit minus one. At a nonsplit prime Frobenius sends the simple lifted roots to their inverses.

Extract the full part \(T\) of \(K\) supported on \(M\) via \(T_0'=\gcd(K,M)\) and \(T'\leftarrow\gcd(K,(T')^2)\) until fixed. Then
\[
r=B Z_{\gamma^{2K}}\bmod M^2T,\quad g=\gcd(MT,r),\quad J=\gcd(M,r/g).
\]
Here \(Z\) means the signed coefficient of \(\sqrt{250}\). The depth of \(Z_{\gamma^{2K}}\) at a matched prime is \(v_p(\gamma^{N_p}-1)+v_p(K)\): apply the unit lift identity to \((\gamma^{2K})^{N_p}\) using \(p\nmid 2N_p\), and use norm one in the disk of 1. The exponent of \(MT\) is \(s+v_p(K)\); reading at \(M^2T\) preserves all digits needed by the final gcd. Thus
\[
v_p(J)=\min(s,\max(v_p(\gamma^{N_p}-1)+v_p(B)-s,0)).
\]
This extends [#3378](https://github.com/Samsen879/a303656/pull/3378) to matched caps that contain extra held-prime powers. For good primes outside \(BQ\), any intrinsic odd mark requires \(p\mid J\). For primes dividing \(B\) the valuation identity still holds, but its intrinsic interpretation requires the separate original-origin condition. Merely surviving the gcd is not an exact reachability certificate.

**Original controls.** At nonsplit 10531, the inverse representatives \(1191,2404\) give companion orders \((2633,1)\), cap \(1582002620352\), and the first two actual native \(W/p\) digits 2731 and 2369. Independent exact reduction of the prime reciprocal \(\Psi_{2633}\) in \(X^2+356X+49284=0\) gives a 20,515-bit norm with coprime reduced coefficients. Only one distinct trace can be a root modulo a given prime. The raw cap gcd is \(10531\cdot147449\); the latter prime never reads those original roots (both native \(W\) values are \(63914\bmod147449\)), and \(J=1\) on the whole primitive norm. Swapping the selected inverse label for a same-residue label fails the cap, an explicit orientation check.

At 25799, original representatives \(103,5596\) give a cap with no factor of 25799 and normalized quotient one. Held representatives \(78800094,220514001\) give a cap divisible by 25799: the unnormalized quotient reports 25799, whereas the normalized quotient correctly returns one because the original step still has depth one. Other assigned companion orders and the integer norm remain open.

Replay: use the hash-pinned `h91_first_joint_odd_veto.py` from [#3208](https://github.com/Samsen879/a303656/pull/3208) and run `python3 -I -B verify.py "$PINNED_NATIVE_SOURCE" | cmp EXPECTED.txt -`.
