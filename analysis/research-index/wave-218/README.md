# A303656 independent audit · Wave 218

[Scope and dependency graph](scope.json) · [Source map](source-map.json) · [Receipts](receipt-index.json)

## #2050 and the actual ordinate at depth eight

The pinned #2050 replay and an independently implemented binary square map, reciprocal polynomial, and Hensel lift agree. The theorem applies to a **genuine positive-sextic support** with the original signed \(G\)-word, an actual dyadic ordinate, \(P(t)\) square, the earlier denominator restriction \(v_2(D)\ge4\), and odd part of \(D\) congruent to 1 modulo 4.

Write \(d=v_2(D)\) and factor the monic support into its outer factor \(A\) and integral factor \(B\). The binary census leaves seven primitive residue masks \((5,17,20,65,68,80,85)\), all from \(-U^2\bmod4\). The constant coefficient of \(A\) has strictly least valuation, so the coefficient content of \(DA\) has valuation zero and its reduction is constant. The integral factor has degree \(2\deg U\). Comparing degrees modulo 4 using monicity of \(B\) gives \(DA\equiv\rho\equiv-1\bmod4\). Thus the reciprocal outer factor
\[
L(Z)=Z^n+\sum_{i<n}c_iZ^i
\]
has odd degree \(n\), \(L\equiv Z^n\bmod4\), and \(c_0=D/\rho\) with valuation \(d\) and normalized unit \(3\bmod4\).

The literal reciprocal \(F(Z)=Z^{34}H(1/Z)\) has \(F(0)\equiv112\bmod128\) and \(F'(0)\) odd. For a rational outer root with square ordinate, its normalized unit must be \(3\bmod4\). At depths 1 and 3, the ordinate has odd valuation; at depth 2 the other odd unit fails modulo 4; at depth 4 that unit gives valuation 5; at depth 5 it fails modulo 8; and all depths at least 6 fail. The exact residue tests were rerun. If \(L\) split completely, the odd number of normalized units \(3\bmod4\) together with the constant-term sign would give unit \(1\bmod4\), contrary to \(c_0\). Hence \(n=3\) or 5.

If \(w=v_2(c_1)\) is 2, 3 or 4 and \(d\ge w+4\), the first Newton edge gives a rational root \(r\). The remaining monic \(Q=L/(Z-r)\) is \(Z^{n-1}\bmod4\) with constant valuation \(w\), and every remaining root has depth at most 2 by the lower coefficient bounds. Their ordinate norm has valuation \(w\). In its normalized unit the product of \(F(z)/z\) over \(Q\) is \(1\bmod4\), since \(F(0)/z\) has depth at least 2 and the remaining polynomial's odd constant occurs to the even power \(n-1\). Odd \(w\) fails. For even \(w\), the square norm forces unit \(1\bmod4\) for \(Q(0)\), so \(c_0=-rQ(0)\) forces the forbidden unit \(1\bmod4\) at \(r\).

At the rational outer sextic place \(1/b\), \(b/16\equiv-1\bmod8\). In the initial exclusions the prefactor relating \(P(1/b)\) to \(L(b)\) needs only its even valuation and unit \(1\bmod4\). With the separated-root test and the depth-three rational veto, comparison of the terms of \(L(b)\) excludes \(d=4,5,6,7\). For the sharper scalar, independent Newton lifting gives the first six residues \((7,0,1,0,0,6)\bmod8\) of \(K=F/(Z-b)\). Its first five reciprocal-root power sums are even by Newton identities. Expanding \(\operatorname{Res}(L,K)\) modulo 8 leaves only terms linear in \(c_i\), all of which vanish, so the resultant is \(-1\bmod8\). The outer square norm and positive sextic evaluation then give \(\rho\equiv-1\bmod8\). This is where the prefactor is certified square.

**Independent depth-eight exclusion.** #2050 forces
\[
v_2(c_0)=8,\qquad v_2(c_1)=5,\qquad v_2(c_2)=2.
\]
For either \(n=3\) or \(n=5\), \(2^{-8}L(8Y)\) is integral and reduces to \(Y^2+Y+1\). Both simple roots lift in the unramified quadratic extension of \(\mathbb Q_2\), and their nonrational residues show that this is their root field. For \(z=8Y\) at either root, \(v_2(F(z))=3\) because the linear term has valuation 3 and the constant has valuation 4. That is an odd valuation in the unramified field. An actual ordinate would require a square there. Hence \(d=8\) is impossible and **\(v_2(D)\ge9\)** follows under the same hypotheses. This uses the individual local ordinate rather than the aggregate norm, which doubles the valuation on this quadratic component.

The independent checker reproduces the genuine outer-ordinate control with constant profile \((6,1)\) (valuation, normalized odd unit); that unit fails the required \(3\bmod4\). It also replays \(L=Z^3+4Z^2+32Z-256\), which has the positive sextic evaluation and the required depth-eight shape. The cubic already has a failing depth-two rational ordinate, and a new direct lift in \(\mathbb Z_2[\omega]\), \(\omega^2+\omega+1=0\), also finds ordinate valuation 3 at its deep roots. Neither fixture supplies a genuine septic.

## Scope and replay

The sparse H91 moving-exponent result was not admitted on a verbal description. The proposed scope is at most 231 terms per coordinate with norm grouping and a separate proof dependency on #1926. The exact new proof and checker were not available from the pinned materials inspected. #1926 is a prior monomial-cover obstruction and does not by itself certify that new claim.

The historical #367, #356, #693 and #765–774 scopes, the 22 certified physical five-row \(D=1\) targets, and protected H91 9/47/e73 are unchanged. Original \(C,T\) remain UNKNOWN. #1529 retains the actual-integer asymptotic upper caps of 224.202027299178 ppm overall and 226.886965867679 ppm per fixed mod-216 slice. #1629 retains the effective overall upper cap of 224.202377299180 ppm for \(X\ge2^{2^{328}}\). These upper bounds use the verified transfer from the weighted zero event to the true integer exception event. They leave the full Boolean lower-tail problem open.

Run `python3 -B check.py --full` to verify the seal and reproduce the pinned and independent dyadic receipts.
