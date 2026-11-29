# Original index-1 tenth layer: finite nonlinear carry transport

For the eleven literal u+v=-1 parents of [#358](https://github.com/Samsen879/a303656/pull/358), there are now exactly 10*11^28 genuine roots per parent modulo 11^10. The rank-one ninth stratum is excluded by original row 29; the rank-zero stratum gives 88 simple and 22 double root cosets per parent, each with 11^27 roots. Exactly 1/363 of the actual ninth-layer roots extend. Scope: index 1, twist 1, gauge x_2=1, the pinned coefficients and these eleven parents. Later lifts and all other parents remain outside this result.

With p=11 and the original rank-27 graph, physical displacements in u and h have weights 1 and 2. The 420 weighted lower-set nodes of cutoff nine recover the residuals modulo p^10, and division by p^4 yields P_u(h) modulo p^6. For compatible low h0 the packet B(t)=P_u(h0+p*t)/p^2 modulo p^4 retains the constant P_u(h0)/p^2, derivative DP_u(h0)/p, the translated quadratic Hasse coefficient, and p times the translated cubic coefficient. Their sufficient input precisions are p^6,p^5,p^4,p^3. In particular the cubic term affects this layer and is not omitted.

In the remaining rank-zero transport, let t0=b+D(e+R*gamma) be an old affine coset, D the translation frame of B modulo p, M the derivative of the eighth carry in D-coordinates, and K a complement. Put a=t0+p*K*z and G=pi_M*B(a)/p^2 mod p, using the cokernel projection pi_M. On a root coset, solve the image part of B(a)/p^2 for delta using a fixed section of M, and use T=a+p*D*(delta+ker(M)*alpha). The tenth condition is the affine equation

    pi_M*B(T)/p^3 + (partial_z G)*chi = 0 mod p.

Indeed p^2*(D*beta+K*chi) changes the image part by M*beta and the projected part by partial_z G*chi. The reduced quadratic polar form vanishes in D, so another integer lift of the section only changes the carry by an image vector. The two remaining leading coordinates have weight one, and the two alpha coordinates weight two. A quadratic section lift and direct cubic coefficient accounting show weighted degree at most four, giving 30 exact coefficient nodes.

On all 220 old rank-one cosets the p^3 quotient of original row 29 is coefficientwise a nonzero constant on the surviving leading class, hence unaffected by later digits. Among the rank-zero survivors, the 88 simple cosets have rank-one partial_z G and zero residual projection after quotient; the 22 double cosets instead have zero partial_z G and an affine alpha carry of rank one, with constant in its image. The exchanged free digit factors leave p^27 roots per coset. Every original point with any lift has p^5 children, by the rank-27 original Jacobian.

The verifier reuses the genuine #358 rank-one ninth-layer witness as a negative whose original row 29 is zero in the Jacobian and carry 4. It prints complete 32-coordinate tenth-layer witnesses for both surviving types and verifies their original equations. The expected canonical ledger digest is 4d6e2d2b2dcee11015ef24dbf35d78f551c36fe53a37a5e7442643dad2dff433.

Set BASE to the [pinned original evaluator and helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero). Run `PYTHONPATH="$BASE" python3 -B index1_tenth.py "$BASE/frozen"`.
