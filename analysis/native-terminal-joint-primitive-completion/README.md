# Pay a literal high–high conductor band by joint primitive completion

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `python3 -I -B replay.py`; the standard-library root replay completed with exit code 0.

Joint completion at both prime coordinates pays the **52,494-column high–high singleton band** at the original anchor. The directed upper bound on its true discrepancy is **$2.113204309140394\cdot10^{-9}J_0$**. The earlier $3.3759\cdot10^{-5}J_0$ figure was a lower bound on the charge from the two previous envelopes. The new proof uses primitive frequencies at both primes and keeps the exact finite remainders. [Pinned #2418 sources](https://github.com/Samsen879/a303656/tree/147a9b88e92c170be877ff265f33582a32a116a2)

The same argument pays every outstanding singleton and the outstanding two-prime cofactors of product at most $2^{32}$ in the specified large-prime-order terminal class. The combined partial charge is $5.161000196922576855\cdot10^{-6}J_0$. The larger cofactor remainder stays open, and neither scaler nor the dyadic baseline was changed.

### Complete the common exponent on the full conductor

Let $d=pk$ with $k$ a squarefree panel cofactor. For either native axis, let $n$ be its order modulo $d$, $L$ its literal prefix length, and $r=L\bmod n$. Write $P_i$ for the periodic axis law and $\delta_i$ for the finite-minus-periodic axis law. At each primitive frequency modulo $d$, **every** local additive character is nonzero.

The complete exponent sum on the multiplicative orbit, twisted by any character of that orbit, has modulus at most $\sqrt d$. To see this, extend the orbit character to the full unit group and average its extensions over the annihilator of the orbit. Each resulting complete sum factors into local Gauss sums of moduli at most $\sqrt q$ for $q\mid d$. The character average implements the shared exponent exactly, including when local orders overlap.

The finite-minus-periodic difference removes the constant exponent frequency. Put $r'=\min(r,n-r)$. If $r'=0$, the difference vanishes. Otherwise the normalized sum of the nonzero interval Fourier coefficients is at most $1+\log(2r')$. This follows by pairing frequencies $j,n-j$, bounding their geometric sum by $\min(r',n/(2j))$, and splitting at $\lfloor n/(2r')\rfloor$. Consequently, on primitive frequencies,
$
|\widehat P_i|\le\frac{\sqrt d}{n_i},\qquad
|\widehat\delta_3|\le\frac{45\sqrt d}{U},\qquad
|\widehat\delta_5|\le\frac{42\sqrt d}{V}.
$
Here $U,V$ are the phase lengths at the onset or the pinned lower lengths for the uniform version. The bounds extend to longer prefixes because $(1+\log(2L))/L$ decreases. The exact axis energies remain
$
D_i=\|\delta_i\|_2^2=\frac{r_i(n_i-r_i)}{n_iL_i^2}.
$

For the bilinear term, Parseval and Cauchy–Schwarz on the **same** primitive frequency set give
$
\|\widehat\delta_3\widehat\delta_5\|_{2,d}^2
\le \|\widehat\delta_3\|_\infty\|\widehat\delta_5\|_\infty
     \sqrt{D_3D_5},
$
where the squared Fourier norm contains the $1/d$ normalization. Adding the two terms with one periodic factor yields
$
\boxed{
p\|\Pi_{\rm prim}\Delta_{pk}\|_2^2
\le p^2 k\left[
\sqrt{\frac{45\cdot42}{UV}}\,(D_3D_5)^{1/4}
+\frac{\sqrt{D_5}}{n_3}+\frac{\sqrt{D_3}}{n_5}
\right]^2 .}
$
The factor $\sqrt{pk}$ from joint completion replaces the earlier cost of taking an absolute value for every cofactor exponent class.

### Directed charges

At the original anchor $p=1152921504606843299$ in phase $(0,4)$ at $X=2^{2^{62}}$, the exact lengths are $U=1440276711961887148$, $V=109237978373232374$. On the specified band, $n_3=h\,a(q)$ and $n_5=h\,b(q)$, where $h=(p-1)/2$. Both periods exceed their prefix lengths. Hence the replay uses $D_3=1/U-1/n_3$ and $D_5=1/V-1/n_5$ on every band row.

For the uniform extension, keep $p\le Z=2^{60}$ in the class where both anchor orders contain a prime factor at least $W=2^{48}$. Those factors are absent from the panel orders. On the still-unpaid rows,
$
n_3\ge W(2^{16}+1),\qquad n_5\ge W(61440+1).
$
Using these bounds, $D_3\le1/U_*, D_5\le1/V_*$, and the true anchor normalization $\rho_\infty(p)\ge1/p$, the charge of a cofactor $k$ relative to $J_0$ is bounded by a common constant times $\prod_{q\mid k}q^2/(q-1)^2$. The $pk$ row is charged once, at its exact primitive conductor.

| Disjoint charge or diagnostic sub-band | Rows | Upper charge in $10^{-24}J_0$ ticks |
|---|---:|---:|
| Original high–high band, exact anchor and remainders | 52,494 | 2113204309140394 |
| All outstanding singleton rows, uniform class | 502,000 | 24401435809777028 |
| Outstanding distinct-prime pairs with product $\le2^{32}$ | 2,274,915 | 110588325840801657 |

The first row is a diagnostic inside the second and is counted only once. Adding the last two rows to the previous partial charge $5026010435271998170$ gives $5161000196922576855$ ticks. The estimates concern the positive comparison after dropping the two old survival masks. They keep the same literal exponent multiset at $X$, both translated endpoints $X-\sigma,2X-\sigma$, and the physical denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.


Joint shared-exponent completion pays the 52,494-column high–high band and the stated disjoint singleton and small-product pair classes. A previous obstruction was only to a different envelope. No full-window cap. Dependencies: #2418, #2421, #2429 and #2436.
