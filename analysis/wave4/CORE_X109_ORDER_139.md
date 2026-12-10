# CORE-X109 — A same-target two-base witness at 139

A303656 remains unresolved. Let \(R=n-3^c-5^d\), and take any target \(n\equiv177580453\pmod{180193188}\) as in [X106](https://github.com/Samsen879/a303656/pull/3934). The result also applies on the narrower X106 progression. No target digit at 139 is imposed.

## Every target digit occurs

Work in any of the seven phases \((c_0,d_0)=(5,17),(11,35),(17,11),(23,29),(29,5),(35,23),(41,41)\) modulo 42, where \(R\equiv0\pmod{49}\). At the inert prime \(p=139\), the orders of 3 and 5 are 138 and 69, both composite and neither dividing 42. For 3 the powers at exponents 69, 46, 6 are respectively 138, 42, 34 modulo \(p\). For 5 the powers at 23 and 3 are 96 and 125, and its 69th power is 1. Thus both 42nd powers generate the unique subgroup \(H\) of order 23. Both sixth powers belong to \(H\), so in every phase the ordered pair of power orbits is \(104H,9H\), using \(3^5=104\) and \(5^{17}=9\) modulo \(p\).

The sum \(104H+9H\) is all of \(\mathbb F_{139}\). An exact certificate is to start at 1 and multiply by 52 modulo 139 to generate the 23 elements of \(H\), and for each digit \(t\) count the \(h\in H\) for which \(t-104h\) lies in \(9H\). The counts are 23 at zero and are 2, 4, 5 for 46 digits each. A separate reverse-orbit implementation checked all seven phases by testing every target digit and both exponent orbits.

## Exact valuations inside every old escape class

Choose common old row and column periods \(A,B\) as the least common multiples of the respective lists
\[
(294,126,210,42,378,6510,7602,519498),\qquad
(294,42,546).
\]
These are multiples of the orders needed in X106. In particular Euler's theorem gives period 294 modulo 343 in both bases, and 126 and 42 accommodate the tests at 19 and 127. Both periods are coprime to \(23\cdot139\). Fix any old phase modulo \((A,B)\) where \(v_7(R)=2\) and the other old palette primes and 19 do not divide \(R\). The phase is allowed to depend on \(n\). It lies above one of the seven phases modulo 42.

The Chinese remainder theorem permits all 529 orbit pairs modulo 23 independently within this old phase. At least two of those pairs give \(139\mid R\) for the actual target digit. Fix any such pair. Its rows and columns are progressions modulo \(23A\) and \(23B\). For each actual row \(c\) take the least nonnegative column representative \(d_*\) modulo \(23B\) and write \(d=d_*+23Bv\). Direct exponentiation gives
\[
3^{966}\equiv1+37p,\qquad 5^{966}\equiv1+137p\pmod{p^2}.
\]
As \(23B/966=B/42\) is prime to \(p\), \(g=5^{23B}\equiv1+\gamma p\bmod p^2\) with \(\gamma\ne0\) modulo \(p\). For each \(j\ge1\), \(v_p(R)\ge j\) specifies exactly one residue class of \(v\bmod p^{j-1}\). Indeed, when a class is known modulo \(p^{j-1}\), adding \(tp^{j-1}\) to \(v\) changes \(5^d\) modulo \(p^{j+1}\) by \(tp^j\gamma5^d\). Among the \(p\) lifts exactly one gives \(v_p(R)\ge j+1\). All remaining \(p-1\) lifts have exact valuation \(j\). This follows by binomial expansion, with invertible coefficient, and works at every depth.

Both bases move in the lifted congruence. For example, let \(c=c_*+23Au\) in the selected row progression, set \(r=(n-3^{c_*}-5^{d_*})/p\), and put \(\alpha=37A/42,\ \gamma=137B/42\) modulo \(p\), with the integer quotients \(A/42,B/42\) taken first. The exceptional column digit at the first lift satisfies
\[
5^{d_*}\gamma v\equiv r-3^{c_*}\alpha u\pmod p.
\]
Its slope is nonzero. At higher levels the same binomial argument makes either exponent a unique lifting variable with the other fixed. The lift arithmetic for the step 966 was separately checked by modular exponentiation through four levels.

## Physical height and proportions

Fix \(0<\eta<1\). Truncate at \(C=\lfloor\log_3(\eta n/2)\rfloor\), \(D=\lfloor\log_5(\eta n/2)\rfloor\). Then \(R\ge(1-\eta)n>0\). Every selected pair has at least \(\lfloor(C+1)/(23A)\rfloor\) rows. In each row, for odd \(j\ge1\), the exact witness class has \(p-1\) column residues modulo \(23Bp^j\), hence at least \((p-1)\lfloor(D+1)/(23Bp^j)\rfloor\) physical columns. All these cells preserve the old escape phase at the same \(n\). For any fixed \(0<\delta<1\) these lower bounds grow in both dimensions uniformly for odd \(j\le(1-\delta)\log_p\log n\). The prime 139 therefore obstructs entire lifted residue classes while the number of physically usable valuation levels grows.

In a selected orbit pair the fraction with exact valuation \(j\) in a complete column period is \((p-1)/p^j\), so the limiting odd fraction is \(p/(p+1)=139/140\). For each old escape phase the resulting fraction of obstructed cells is \(m(n)139/(529\cdot140)+o(1)\) with \(m(n)\in\{2,4,5,23\}\) the orbit count of \(n\bmod139\). For uniformity in the choice of phase and target, first truncate the sum at fixed depth \(J\), with \(O_J(C+D+1)\) endpoint error on the rectangle. The omitted cells have valuation at least \(J+1\), so they are bounded in each selected row by one class modulo \(23Bp^J\). Let \(J\) tend to infinity after taking the height limit. X106 ensures old escape phases exist for every target. The other cells still require a norm or other witnesses. Zero is excluded throughout the full menu by parity, since \(n\) is odd and \(3^c+5^d\) is even.
