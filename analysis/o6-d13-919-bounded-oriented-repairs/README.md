**No correction in the verified family repairs ordinary height while retaining both large rows.** I started from the three actual Aurifeuillean divisor pairs and allowed up to six transfers in each direction, using the frozen cyclotomic factor slices on the two sides of each pair. The search found 85 labelled corrections that pass both large rows modulo \(P^2,Q^2\). Every one is outside the exact height interval.

A separate rational correction of the middle pair reaches ordinary height, satisfies the original Gaussian identities over \(\mathbb Q\), repairs the orientation and both head residues, passes all seven exact rows and all 42 inert tests, and **retains the two original \(P^2,Q^2\) readings**. Its divisor coordinates are nonintegral. Thus the congruences and height interval are compatible; the remaining requirement is an integer divisor exchange.

### Exact quotient test

Write \(a'=a u/v,\ b'=b v/u\). In lowest terms, a genuine exchange requires \(u\mid b,\ v\mid a\). Its exact height and orientation conditions are
\[
Lv\le au\le Hv,\qquad u/v\equiv b/(8e)\pmod {13}.
\]
For a correction \(\lambda=u/v\) that preserves the placement of \(p\in\{P,Q\}\),
\[
26(U'-U)=(\lambda^2-1)\bigl(169a^2-b^2/\lambda^2\bigr).
\]
The second factor is a unit at \(p\), since \(v_p(A)=1\). **Preserving the literal reading modulo \(p^k\) is therefore equivalent to \(\lambda\equiv\pm1\bmod p^k\).** If only the exact row must survive, there are four allowed base multipliers at each prime, obtained by dividing the four allowed active units by the original unit, or taking the inverse ratios when the active unit is \(b\). Joining these sixteen CRT words exhausts the corrections that could retain both rows. The replay checks their exact \(p^2\) readings individually.

The factor slices come from the full frozen factorization of \(3^{69768}-1\), with the Aurifeuillean factors split as in the preceding work. I stripped \(2,3,13,73,P,Q\) from each factor and assigned its surviving part to the two sides of each source pair by successive gcds in increasing cyclotomic order. The search allows up to six whole slices from each side. Counts below are for labelled choices, so a cancelling exchange can represent the same divisor twice.

| Source panel | Slices from \(b/a\) | Both exact large rows | Also original orientation | Also both heads | Closest oriented correction outside height |
|---|---:|---:|---:|---:|---|
| `011` | \(37/37\) | 29 | 1 | 1 | \(L/a'\ge 2^{961}\) |
| `101` | \(40/35\) | 25 | 1 | 1 | \(a'/H\ge 2^{901}\) |
| `111` | \(39/36\) | 31 | 1 | 0 | \(L/a'\ge 2^{2892}\) |

The last oriented correction passes **\(29,P,Q\) and all 42 inert tests**, with head residues \(59,2\) and \(U>V\). In the other direction, a genuine integer correction of `101` has tag \(U\bmod 2^{32}=649696987\). It satisfies ordinary height, orientation, both heads, the Gaussian identities and all 42 inert conditions. Its only exact row is \(29\). The only exchanges preserving both literal large readings in the bounded family give the original \(a\) back.

This is an obstruction for the specified whole-slice family with the marker placements fixed. Larger exchanges and internal splits of a slice remain open.


Run `python3 -I -B correct306.py stock13.py`. All three complete declared joins and exact controls independently reproduced. Rational seven-row control is not an integral witness; no new integral row record.
