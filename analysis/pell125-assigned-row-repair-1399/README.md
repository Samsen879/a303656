# An exact replacement for the failed assigned Pell gate

**\(1399\) replaces 359 on the excluded \(320\bmod159310\) class.** There is an infinite progression of integral Pell exponents on which \(v_{1399}(2t+65)=1\), all other 46 assigned negative rows pass, and the \(e=73\) residue remains exactly \(17108403=4017\cdot4259\bmod4259^2\).

Write \(Y_n+W_n\sqrt5=(9+4\sqrt5)^n\), \(Z_n=W_n/5\), and \(t_n=500Z_n^4+180Z_n^2\). Let \(R\) be the old passing index and \(L_0\) the lcm of 10 and the depth-two orders for the retained primes other than 179. The two constraints
\[
n\equiv R\pmod{L_0},\qquad n\equiv320\pmod{159310}
\]
join to a single class \(A\bmod L\), since the gcd is 10. This preserves the exact old residuals at the other retained odd primes. At 179, the required mini-panel class already fixes \(t+32\equiv10561=59\cdot179\bmod179^2\). This passes the assigned valuation-one gate. Keeping the old numerical residue \(20048\bmod179^2\) there would be incompatible with the prescribed class before testing any replacement.

For a candidate \(p\), with orders \(h=\operatorname{ord}_p(\beta)\) and \(H=\operatorname{ord}_{p^2}(\beta)\), I checked only the reachable classes \(n\equiv A\bmod\gcd(L,h)\) at depth one and \(n\equiv A\bmod\gcd(L,H)\) at depth two. The root test comes from
\[
(2t+65)/5=200(Z^2)^2+72Z^2+13,
\]
whose discriminant is \(-16\cdot326\). This screens primes before any orbit check.

At the Gaussian-inert prime 1399 the orders are \(h=233\) and \(H=325967=1399\cdot233\), both coprime to \(L\). The two tame roots are \(n\equiv37,196\bmod233\). On the first root class,
\[
(2t_{37+233j}+65)/1399\equiv257+729j\pmod{1399}.
\]
Indeed, \(\beta^{233}\equiv(1,1270292)\bmod1399^2\), so the depth-two change is linear in \(j\). Thus \(n\equiv37\bmod325967\) gives residue \(359543=257\cdot1399\), while \(n\equiv3532\bmod325967\) is the unique discarded lift on that branch. Both classes join to \(A\bmod L\), which gives a depth-two failure control with the same 46 retained rows. At the old prime 359, both still give \(2t+65\equiv186\bmod359\).

The passing progression is explicitly
\[
n\equiv A+L\big((37-A)L^{-1}\bmod325967\big)\pmod{325967L}.
\]
Its exponents are multiples of 10, so the known eight integer norm identities still apply. This certifies the replacement negative row and gives no additional positive offset.

Run `python3 verify.py`. This checks all retained rows on both depth-two controls and exactly distinguishes passing at 1399 from failing there with the same phase at 359. The eight positive identities are those in #573, not extended here.
