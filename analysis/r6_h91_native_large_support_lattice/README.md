# H91: lattice congruence reduction of a giant literal support modulus

### A smaller support modulus for giant orders

For \(a\ne0\), \(g\mid b\), set
\[
D=\gcd\!\left(B,\frac{aE-b}{g}\right),\qquad
M(a,b)=\operatorname{Norm}_{\mathbb Z[T]/(F)}\!\bigl(D_a(T)-T_b\bigr).
\]
For **every** \(d\mid D\), the prime support of \(H_d\) is exactly the support of
\[
\gcd\bigl(M(a,b),\,T_{gd}-2,\,F(T_E)\bigr)
\]
after stripping 2 and 5. Indeed, a prime of \(H_d\) has \(T_{aE}\equiv T_b\), so its physical root of \(F\) annihilates \(D_a(T)-T_b\). The period and origin terms give the converse. One such norm can therefore serve several orders without computing their primitive trace polynomials.

For a specified \(d\mid B\), pigeonholing multiples of \(E\) modulo \(gd\) gives \(0<|a|\le\lceil\sqrt{gd}\rceil\) and \(|b|\le\lceil\sqrt{gd}\rceil\). The norm is nonzero. The two \(5\)-adic roots \(\theta\) of \(F\) have \(v_5(\theta-2)=1,4\), from \(F(2+5u)/25=u^2+72u+2000\). The reciprocal-root identity and binomial lifting give \(v_5(D_a(\theta)-2)=1+2v_5(a),4+2v_5(a)\). Both values cannot equal the same rational \(T_b-2\).

The resulting bound is
\[
\log_2 M(a,b)<2\max(8|a|,54|b|)+4.
\]
For the full literal \(B\), the verified congruence vector has a 402-bit \(a\) and a 396-bit \(b\). Its norm would have fewer than \(2^{406}\) bits, while the primitive trace norm has more than \(2^{772}\) bits. The latter bound follows because every real root of \(\Psi_B\) is more than \(128\) from either root of \(F\). The smaller norm is still far beyond materialization. The result gives a support reduction for the full modulus and leaves the final gcd unevaluated.

At \(d=61\), the frozen relation \(a=5,b=g\) gives \(M(5,g)\equiv424\pmod{487}\). At the comparison origin the valid relation is \(a=1,b=2g\), and its norm is zero modulo 487. This checks the dependence of the new support gate on the real origin.


## Exact replay and nonvanishing

Python lattice_check.py derives the 402-/396-bit congruence vector from the actual frozen source by Gaussian integer lattice reduction on weighted coordinates, not a supplied residue. It checks both bit thresholds and the exact gcd setting. At a 5-adic root θ of F, write z+z^{-1}=θ. Then (z−1)^2=z(θ−2), and because the 5-adic valuation of z−1 is ≥1/2, ordinary binomial lifting gives the stated 2v5(a) shift in the Dickson trace. This proves the norm is nonzero for every allowed nonzero a; the lattice certificates do not claim the remaining gcd was computed or that H_B is trivial.

For the lower bit comparison, every root of the primitive trace polynomial lies in [-2,2], whereas F has roots -178±40√(-11); their separation is >128. Multiplication over the φ(B)/2 roots in both embeddings gives `log2 Norm Ψ_B > 7φ(B)`, with the exact lower threshold independently verified in the replay.
