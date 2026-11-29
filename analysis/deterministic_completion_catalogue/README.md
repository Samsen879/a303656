**The deterministic tradeoff is exact when one lower shift remains.** For several survivors, the actual shift differences give a finite prime and depth catalogue for finding the least completion modulus. The rule gives two opposite infinite families: in one, a 3-adic lift costs \(9\) versus \(49\) for a fresh row, and in the other a fresh 7-row costs \(49\) while the lift cost grows proportionally to the endpoint \(H\).

## Exact cost for one remaining shift

Fix an endpoint \(H=3^c+5^d\) and a legal CRT class that already excludes every lower shift except \(h\). Keep the base residues fixed. The available operations are refinement of existing odd inert rows at even depths, and addition of fresh odd inert rows. Two-adic constraints can be frozen in the base.

For an inert prime \(p\), put
\[
d_p(H,h)=2\left(\left\lfloor\frac{v_p(H-h)}2\right\rfloor+1\right).
\]
The least added modulus factor at \(p\) is:

| Status of \(p\) | Least added factor |
|---|---:|
| Fresh prime | \(p^{d_p(H,h)}\) |
| Existing row \(a\bmod p^e\), with \(a\not\equiv h\bmod p^e\) | Unavailable |
| Existing row matching \(h\) and differing from \(H\bmod p^e\) | \(p^2\) |
| Existing row matching both \(h\) and \(H\bmod p^e\) | \(p^{d_p(H,h)-e}\) |

The minimum over these factors is the exact optimum even if the completion can use arbitrarily many rows. One row must exclude \(h\), and that row alone completes the certificate. For the fresh-prime minimum it suffices to check through the first unused inert \(q\) with \(v_q(H-h)\le1\), since that row costs \(q^2\).

**Proof.** Write \(v=v_p(H-h)\) and let \(t\) be the first digit at which a new row differs from \(h\). Exclusion requires \(t\) odd. If \(t<v\), the endpoint has that same odd valuation against the row and is excluded too. If \(v\) is odd, the first possible \(t\) is \(v\), attained by taking the endpoint residue through depth \(v+1\). If \(v\) is even, the first possible \(t\) is \(v+1\), attainable by agreeing with \(h\) through depth \(v+1\) and changing the next digit. This gives \(d_p(H,h)\). If an existing row already differs from \(h\), its even valuation against \(h\) is fixed. If it matches \(h\) but differs from \(H\), endpoint legality is already fixed and the first available odd digit is \(e+1\).

## Finite exact catalogue for several survivors

Let \(S\) be the distinct survivors of the frozen base. Include all existing inert primes and all inert prime divisors of the nonzero pair differences in \(\{H\}\cup S\). To this catalogue add the first \(|S|\) unused inert primes outside it.

This suffices for the **global minimum added modulus** in the stated model. Any fresh prime outside the special catalogue can hit at most one survivor, and that survivor is separated from \(H\bmod p\), so depth two suffices. Remove redundant rows. The remaining fresh rows have distinct indispensable survivors, so there are at most \(|S|\) of them. Replace the outside primes by the same number of smallest generic primes, assigning each its original survivor. This preserves coverage and does not increase the modulus.

There is also a finite depth cap. For each catalogue prime, set
\[
V_p=\max_{x\ne y\in\{H\}\cup S}v_p(x-y).
\]
When a refinement is used, cap it at the least even \(E\) with \(E\ge e_0+2\) and \(E\ge V_p+2\), where \(e_0\) is its base depth or zero for a fresh prime. Truncate a deeper row at \(E\). At most one shift it formerly excluded can match the truncated row. If such a shift exists, change the digit at index \(E-1\), which is odd. Since \(E-1>V_p\), that prefix contains neither \(H\) nor another survivor. The change restores the lost exclusion while preserving every other required exclusion and the frozen prefix.

Thus one can minimize products by union of literal kill masks on a finite catalogue. The extra separation digit genuinely matters. For \(H=28\), the actual lower shifts \(2,8,14\) have maximum pair valuation one at 3. They occupy all three second digits of one first-digit class. Depth two leaves at least one survivor, while \(29\bmod81\) clears all three.

**Native multi-shift result.** At \(H=32=3^3+5\), freeze \(n\equiv5\bmod9\). The remaining shifts are \(4,6,10,14,28\). The exact least added factor is
\[
9\cdot49\cdot121\cdot361=19{,}263{,}321.
\]
With the 3-row held at depth two, the exact optimum is \(49\cdot121\cdot361\cdot529=1{,}132{,}255{,}201\). The optimizer therefore replaces a fresh 23-row with a 3-adic lift, while reselecting the other fresh rows. The replay certifies the true target
\[
4330288803465257=32+64711356^2+11946933^2
\]
with exact minimum shift 32.

## Infinite families in both directions

The following common construction protects one designated lower shift \(h\). Pin \(n\equiv H\pmod9\). For every other surviving lower shift \(s\), choose its own inert prime \(q\notin\{3,7\}\) with \(q\nmid(H-s)(h-s)\), and pin \(n\equiv s+q\pmod{q^2}\). This excludes \(s\), preserves the endpoint, and leaves \(h\) a unit at that row. Refining those private rows can never exclude \(h\).

- **Lift wins.** Take \(H=3^{6j+3}+1,\ h=10=3^2+1,\ j\ge0\). Then \(v_3(H-h)=2\) and \(7\nmid H-h\). The exact least refinement factor is \(9\), and the exact least fresh factor is \(49\).
- **Fresh wins.** Take \(H=3^{m+1}+1,\ h=3^m+1,\ m\ge4\). Now \(H-h=2\cdot3^m\). The exact least refinement factor is \(3^{2\lfloor m/2\rfloor}\), and the exact least fresh factor is \(49\). Their ratio grows proportionally to \(H\).

Both completions give actual bounded-height witnesses. A unit modulo an odd prime is a sum of two squares because the square set and its translate each have size \((p+1)/2\). Lift a unit coordinate and scale by half the even valuation. CRT the two coordinates separately and center each modulo the completed modulus \(M\). This gives a true \(n=H+x^2+y^2\) with \(H<n\le H+M^2/2\) for these families, whose private rows ensure the coordinates cannot both vanish. All genuine lower shifts are excluded.

There are \(O((\log H)^2)\) lower shifts, and only \(O(\log H)\) primes can divide either protected difference for any \(s\). The prime number theorem in the class \(3\bmod4\) therefore supplies enough private primes of size \(O((\log H)^2\log\log H)\). Both completions satisfy
\[
\log n=O((\log H)^2\log\log H).
\]
The modulus ordering and the height bound concern the certificates. The replay even gives an example at \(H=28\) where the centered witness for the smaller modulus is larger than the centered witness for the larger modulus. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.3](https://arxiv.org/pdf/1802.00085#page=5)


## Replay

Run `python trade101.py`. The optimum is over the stated refinement model, with frozen base residues. Minimum certificate modulus need not minimize the height of its centered witness.
