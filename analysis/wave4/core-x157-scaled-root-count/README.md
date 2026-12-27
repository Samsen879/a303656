# CORE-X157 — Scaled signed root counts

A303656 remains unresolved. The result certifies existence on a prescribed growing row for an explicit family, and gives an endpoint obstruction for the uncorrected folded scalar on complete physical menus.

Let \(E\) be a prescribed set of legal exponent pairs for \(n\), and \(R=n-3^c-5^d\). Check zero separately. For \(R>0\), let \(u\) be its odd part, and let \(\chi\) be the real character modulo four. Define \(A(q)\) as the number of cells in \(E\) with \(R>0\) and \(3^c+5^d\equiv n\bmod q\). The exact scalar \(S=\sum_{q\text{ odd}}\chi(q)A(q)\) is finite and equals \(\sum_{E:R>0}r_2(R)/4\) by the sum-of-two-squares divisor formula. Thus a positive residual is represented exactly when \(S>0\). Equivalently, if \(\rho(t)\) counts the roots of \(x^2+1\equiv0\bmod t\), the cell score is \(\sum_{s^2\mid R}\rho(R/s^2)\). Indeed at a split odd prime the local root counts are \(1,2,2,\ldots\), at an inert prime they are \(1,0,0,\ldots\), and at 2 they are \(1,1,0,0,\ldots\). Summing over square divisors gives precisely the local factors of the signed divisor sum. For P55, \(R=600000000001\) at \((2,1)\), and \(100692185392\) is a root modulo \(R\), independently checked along with the supplied two squares.

For an odd part \(u\), pair divisors \(q\) and \(u/q\). The folded signed contribution at each \(q\mid u\) with \(q<\sqrt u\) is \(\chi(q)(1+\chi(u))\). Include \(\chi(\sqrt u)\) exactly once if \(u\) is a square.

## Growing row with a subpower cutoff

For integer \(k\ge1\), put \(L=\lfloor\sqrt{k}\rfloor\), choose any integer \(3^L\le m\le2\cdot3^L\), and put \(n=5+9^k m\). Prescribe the row segment \((c,d)=(2k+j,1)\) for \(0\le j\le L\). These are all legal cells of that row with \(c\ge2k\), since \(m<3^{L+1}\). Their actual residuals are \(9^k(m-3^j)\).

For every positive integer \(x\), \(r_2(9^k x)=r_2(x)\). If \(3\mid a^2+b^2\), then the square residues modulo 3 force both coordinates to be divisible by 3. Apply this repeatedly and reverse by scaling. Thus the entire row score is exactly the folded scalar on reduced residuals \(m-3^j\), computed by the actual root tests \(3^j\equiv m\bmod q\), with midpoint and quotient signs as above. The uniform cutoff is \(\lfloor\sqrt{2\cdot3^L-1}\rfloor=\exp(O(\sqrt{\log n}))\), with \(O((L+1)3^{L/2})\) divisibility tests by direct evaluation. Zero is detected by \(m=3^L\). This cutoff is for the reduced moduli on the specified row.

There are arbitrarily many positive and zero score inputs in these intervals as \(k\) grows. For \(m=3+t^2\) in the interval with \(t>0\), \(j=1\) gives a positive square residual. For \(m\equiv24\bmod36\), \(j=0\) gives an odd residual \(3\bmod4\), while \(j\ge1\) gives exact valuation one at 3 after division by \(9^k\). For \(j=1\), use \(m-3\equiv3\bmod9\), and for \(j\ge2\), use \(m-3^j\equiv6\bmod9\). Consequently every residual in the specified row segment is positive and obstructed for the latter class. This does not exclude representations outside the row.

## Complete-menu endpoint obstruction

For \(p=3^k\) with \(k\ge1\), set \(n=p^2+2\) and use the complete legal menu. All residuals are odd and positive. The maximum residual \(p^2\) occurs uniquely at \((0,0)\). A folded term at divisor index \(q=p\) requires \(R\ge p^2\), so the only such term is the midpoint of the maximum residual, with sign \((-1)^k\). There are no terms at indices above \(p\). Thus the uncorrected folded sum truncated at \(p-1\) differs from the exact full-menu sum by \((-1)^k\) at arbitrarily large targets. This rules out the rule that discards the final index without a tail correction. The proof does not rule out early termination with a certified tail or altered folding.

## Independent finite checks

Direct signed-coordinate enumeration on the reduced residuals agreed with folded scores for all parameter values in the specified intervals for \(1\le k\le9\). Direct physical-menu enumeration verified the endpoint difference for \(1\le k\le6\). These bounded checks supplement the proofs.
