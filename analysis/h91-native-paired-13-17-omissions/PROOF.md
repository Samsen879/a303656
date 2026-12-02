# Exact paired signed stock omission exclusion in the H91 literal blocks

Extends the single shifted signed-support calculation. The GMP replay is for the original literal norm gcds, not a census on formal stock.

**The paired omissions at 13 and 17 are impossible in both literal blocks, in every ninth slice.** This holds for either assignment of the two primes and either choice of opposite signs, through the original common depth.

Specifically, for $(q,r)=(13,17)$ or $(17,13)$ and $s=\pm1$, the two displacements
$
U_1=(xy^2)^{18}/G^s,\qquad U_2=(x^2/y)^{18}/G^{-s}
$
cannot simultaneously have residue orders dividing $q$ and $r$, respectively. The formal paired assignments exist and can have full order $d$ for all three selected slice words. They also evade the earlier completed affine and uniform-displacement tests.

### Common cubic certificate

The two order conditions would give $U_1^q=U_2^r=1$ through the original common cap. Multiplying gives
$
W^{18}/G^k=1,\qquad
W=x^{q+2r}y^{2q-r},\qquad k=s(q-r).
$
The opposite signs keep the Pell exponent at $\lvert k\rvert=4$. With the signed half-power $H$ from the previous certificate, $\rho=W/H^k$ has $\rho^9=1$ at the cap. Its cube is 1 for $s=+1$ and primitive cubic for $s=-1$, by the actual $O$-orientation.

Put $Z=\operatorname{tr}(W^3)$ and $C=D_{6912}(38)$. The two signs select the factors $Z-C$ and $Z^2+CZ+C^2-3$ of $D_3(Z)-D_3(C)$. At the original assigned trace, the spectral comparison supplies $f(Z)=Z^2-PZ+Q$. The norm of each factor’s resultant with $f$ has gcd **1** with the literal signed period. All eight checks passed. Their widths are **145,068 bits** for the linear factor and **290,135 bits** for the quadratic factor. The certificate uses the assigned trace in the forward implication and keeps the original depth.

### Mixed signs on a single word

At the genuine native signed prime $8566145281$, the existing matched units give paired omission orders 29 and 37 at depth one. Auxiliary powers $x^{49},y^{40}$ and $x^{16},y^7$ realize the linear and quadratic controls for opposite unit offsets. Separately, the 919th power of the native sector-7 word gives **mixed signs on one word**, with opposite displacement orders 37 and 29 at the same prime. These are native controls with different raw folds from the literal full blocks.

For a formal full-stock single-word split, put $2(uA+\epsilon B)=+1$ on a stock product $P_0$ and $-1$ on its complement $Q_0$. Any nonzero monomial relation in $W^{18},G$ requires $P_0\mid a+b$ and $Q_0\mid b-a$. Its minimum coefficient height is exactly $\min(P_0,Q_0)$: if both sums are nonzero their absolute values sum to at least $P_0+Q_0$, and if one is zero the other is an even multiple of its odd modulus. The replay constructs a split with both products above $2^{364}$. This bounds that certificate model. **The literal single-word mixed case and $H_B$ remain open.**



Replay: `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-paired-check`; then `python3 -I -B native.py --emit | /tmp/a303656-h91-paired-check`. The known native control and formal height illustration in the text are independent of the compact literal gcd driver. No all-top H_B claim.
