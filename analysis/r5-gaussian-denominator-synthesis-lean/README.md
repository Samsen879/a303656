Lean 4.28.0 now checks an **exact constructive converse for prescribed off-norm denominators**. For a primitive Gaussian orientation \(z=u+iv\) of odd norm \(N=u^2+v^2>0\), take positive coprime \(D,E\) with \(\gcd(DE,2N)=1\). The pair is realizable as
\[
\operatorname{den}(a)=\operatorname{den}(t)=D,\qquad
\operatorname{den}(d)=\operatorname{den}(s)=E
\]
with both oriented Gaussian outputs integral and with positive integral axis products coprime to \(N\), **exactly when** \(-1\) has roots modulo \(D^2\) and \(E^2\). The construction makes \(as\) even and \(dt\) odd. The necessary root test applies to arbitrary rational axes, using \(P_-\) alone and the actual reduced denominators of \(Na,Nd\).

### Construction

Given roots \(r_D,r_E\) at those exact moduli, choose positive CRT lifts
\[
\begin{aligned}
K&\equiv Nr_E\pmod{E^2}, & K&\equiv 2vE^2\pmod{2N},\\
L&\equiv 2Nr_D\pmod{D^2}, & L&\equiv 2uD^2+N\pmod{2N}.
\end{aligned}
\]
Set \((a,s,d,t)=(2E/D,\ KD/E,\ D/E,\ LE/D)\). Then \(as=2K,\ dt=L,\ ad=2\). The square-root congruences make \(2N^2P_-\) integral. The signed congruences make \(DE\,W\) integral, hence \((DE)^2P_-\) integral. Those two scales are coprime, so \(P_-\) is integral. The difference \(P_+-P_-=2iz^2ad\) gives the second output. This keeps both products coprime to the norm throughout.

At \(z=3-2i\), Lean checks the family \(D=5^h,\ E=17^k\) for **every independent \(h,k\ge1\)**, and checks that both denominators can exceed any prescribed bound. The roots lift from \(2\bmod5\) and \(4\bmod17\). The case \((D,E)=(5,17)\) gives \((K,L)=(6852,7)\), products \(13704,7\), and
\[
P_-=63338-142486i,\qquad P_+=63386-142466i.
\]
At those same coefficients, flipping to \(z=3+2i\) gives the real coordinate \(9561098/169\) for \(P_-\). Lean also excludes \((D,E)=(3,5)\) by the missing root modulo \(3\).

These are algebraic fixtures in the original \(D=13\) orientation. The construction chooses the products and imposes no fixed physical head or exponent-height constraints. The literal \(D=13\) source is unchanged.


### Independent replay

Obtain `D13.lean`, `Descent.lean`, `GaussianExtract.lean`, and `GaussianCoupled.lean` from pinned PRs #2271, #2300, #2310, and #2319 respectively. Verify `sha256sum -c DEPENDENCIES_SHA256SUMS`, then run `LEAN=/path/to/lean sh replay-synthesis.sh`. Independent clean Lean 4.28.0 replay passed all exact fixtures, five rational depth controls, and rejected the false orientation mutation. This family freely chooses both products and therefore does not produce a fixed original A303656 witness.
