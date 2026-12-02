# A303656 independent audit, Wave 263

The conclusions concern four different fixed problems. The literal \(T=39929C\) multiplier obstruction has a larger verified coefficient range. There is a separate actual \(D=13\) five-row integer. The H91 result excludes whole \(k\)-classes by a joint phase test. The minimum-three result concerns the fixed seven-row \(D=1\) chart.

| Source | Pinned head | What the audit verifies |
|---|---|---|
| [#2212](https://github.com/Samsen879/a303656/pull/2212) | ead592d2072bb3229a4d76c96c7449b920ac2d9f | Second ECPP row and exact larger cap for the literal radicand |
| [#2217](https://github.com/Samsen879/a303656/pull/2217) | 1d86172c73d27378b2fe492e37253ed31b9d05ba | Actual ordinary-height \(D=13\) witness in the original \(3-2i\) orientation |
| [#2218](https://github.com/Samsen879/a303656/pull/2218) | 0dc2bf482d509a1d530b7ef550b21af1cf88364e | Shared-period H91 census and three nonfrozen controls |
| [#2220](https://github.com/Samsen879/a303656/pull/2220) | a334efa5cd09c527785d850ce4584b2924c91a12 | Minimum split cost three on the fixed #2208 \(D=1\) chart |

## #2212 · Literal \(T=39929C\)

For the exact \(T\) and squarefree \(r\) in the pinned source, the norm equation
\[
p^2-Tq^2=rr'e^2,\qquad 0<|r'|<r,\qquad 1\le |e|\le 695397421250440249059968521511
\]
forces \(|q|\ge2^{40334}\). Both signs and nonprimitive pairs are included.

For \(q\ne0\), let \(g=\gcd(|p|,|q|)\), \(a=|p|/g\), \(b=|q|/g\), \(z=a^2-Tb^2\), \(D=\gcd(r,|z|)\), and \(c=r/D\). Each prime in \(c\) divides \(g\) because it divides \(rr'e^2\) and does not divide \(z\). Hence \(|z|<D^2e^2\), \(bc\le |q|\), and \(\gcd(b,D)=1\). The exact bounds using \(2^{101}\) in place of \(|e|\) give \(a/b>r\) and the Legendre error below \(1/(2b^2)\) for \((a/b-R)/D\), where \(R^2\equiv T\bmod D\) is forced by \(a\equiv Rb\bmod D\). Squarefreeness of \(r\) excludes \(q=0\). Thus the 729 sector scan exhausts the primitive convergents allowed by the necessary inequalities.

Write \(|z|=DQ\) and \(g=ct\). Since \(c\) is squarefree and \(\gcd(Q,c)=1\), the equation \(ct^2Q=|r'|e^2\) forces odd valuation of \(r'\) at every prime in \(c\). Then \(r'=cw\) and \(Qt^2=|w|e^2\) with \(|w|<D\). This is the square-class obstruction on each remaining row.

The independently compiled GMP scan checked all 17,177,783 convergents. It found 24 low-norm entries, of which 21 meet the extra gcd and denominator conditions. At the cap, only \((676,20173)\) and \((715,19836)\) satisfy the strict norm-size condition. The first row's certified squarefree factor times a prime at least 457 exceeds \(r\). The second row has primitive norm \(-rQ\), with \(Q\) of 404 bits and a certified 312-bit prime \(P>r\) at valuation one. The independent replay worked down the eleven ECPP rows with a right-to-left multiplication chain and checked every division modulo the current modulus. At each step the cofactor multiple is affine and therefore nonzero after reduction at every prime divisor, the curve discriminant is a unit, and the certified next prime annihilates that point. Its size exceeds the Hasse bound at the smallest prime factor of a composite modulus. Trial division certifies the final prime.

At the cap plus one, row \((727,13476)\) enters the necessary scan. Its square class remains undecided. This is a bounded one-step multiplier obstruction for the literal radicand. The square status of \(C\) and global \(T\) remain undecided, and the distinct donor radicand is outside this result.

## #2217 · Actual \(D=13\) five-row integer

The witness uses \(d=3^{13}d_*/5641553\) and \(v_3(a)=22610\). The independent replay reconstructed \(d_*\) by Möbius cyclotomic products, used only the two literal factor cores as input, and formed the Gaussian products in the original \(3-2i\) orientation. Multiplying the two pairs produces both actual norm identities. The integer satisfies \(H<n\le2H\), \(\lfloor 10^4 n/H\rfloor=16280\), the two heads \(U\bmod64=27\), \(U\bmod3=2\), and the tag \(U\bmod2^{32}=3605247835\).

The exact incidence rows are \(73,29,5501,53,956353\). All seven reads at each of \(1181\) and \(5301533\) are valuation zero. All 42 inert reads pass. The division by 26 in the coordinate formula is actual. At 2 the two coordinates force the displayed parity conditions, and at 13 the two numerator equations collapse to \(b\equiv8e\bmod13\). Since \(13\parallel A=ab\) and \(13\nmid S=de\), this also forces \(13\mid a\), and gives \((a/13)/d\equiv5(A/13)/S\bmod13\). The certificate establishes the named witness and its five rows.

## #2218 · Shared H91 phases

The full norm-one orbit follows from the elementary unit reduction. The least positive unit above one of norm one in \(\mathbb{Z}[\sqrt{10}]\) is \(19+6\sqrt{10}\); checking \(1\le y<6\) rules out a smaller ordinate. Unit reduction gives its powers. Modulo 5 the \(\sqrt{10}\)-coefficient of its \(n\)-th power is \(n(-1)^{n-1}\). The coefficient belongs to \(5\mathbb{Z}\) exactly when \(5\mid n\), giving the generator \(\gamma=39480499+2496966\sqrt{250}\).

The independent matrix test computed the squared-ordinate clocks and explicitly enumerated all \(313937\) \(k\)-classes across the same six phases. It recovered \(75438\) survivors, hence \(238499\) exclusions. The two prime pairs use \(n\bmod3\) and \(n\bmod2\) respectively, and \(k=12\) is a direct control for separate row feasibility with a failed common phase. The original frozen \(E,S\) match the protected certificate and are both divisible by 6, leaving \(23562\) four-prime survivors on that phase.

A Gaussian Euclidean gcd independently reconstructs a genuine nonzero norm at \(\gamma^8\). Its three charts have \(k\)-classes \(193827,73374,279256\). The first two fail the frozen phase already modulo 13. The third passes the frozen four-prime panel but fails modulo 17, where the frozen ordinate is always zero and the chart asks for a square congruent to 5. These controls give genuine unrestricted Pell norms. They add no tenth frozen witness, and panel survival stays a necessary condition.

## #2220 · Fixed-chart cost three

With the minus coordinates, original plus phase and outside choices fixed as in #2208, only the parents of orders 272, 2448 and 139536 are variable. Independent Cartesian enumeration of each old-parent and refined-factor choice gives exactly two height-and-head candidates at cost two, with tags \(758506715\) and \(2069252827\). Their first row-73 reads modulo \(73^2\) are 90 and 66, respectively. The sole cost-three physical survivor has tag \(2228068315\), both original norm identities, all seven exact rows, and all inert checks. Minimum three applies to this finite fixed chart.

In the generic checker, equal **integer** products can safely share their cheapest record because their partner products and final predicates agree. Distinct integer products can have identical residues and different height feasibility. The exact interval is obtained by solving a quadratic in \(d^2\), and the nonunit congruence is reduced by \(g=\gcd(d_{\rm left},m)\) only when \(g\) divides the target. Neighbor ranks certify the full sorted interval. The replay includes extra, missing and clipped rank controls as well as the small \(S=210\) witness pair. The authenticated staged archive matches the published checker and its companion bytes.

## Reproduction and retained scope

Run <code>python3 -I -B verify.py --full</code>. The full replay needs Python 3.10+, a C++17 compiler and GMP. The bundle preserves raw input bytes, Git blob IDs, source heads and complete receipts. The top-level README was created with literal TeX backslashes and checked for control bytes. Wave 262 is preserved separately.

The original audit priorities #367, #356, #693 and #765–774 retain their scope. The #2060 asymptotic and #2219 effective whole-window bounds stay separate from these four results. The pointwise conjecture, global zero rate, literal \(C/T\) and tenth original frozen H91 witness remain open.
