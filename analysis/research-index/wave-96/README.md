# A303656 theorem index · Wave 96

The #787 anchor is 3cfd3240d3202ac113e09c77b4212587307494a3. The historical scopes of #367, #356, #693 and #765–774 are retained. Both verified bounds from #1185 remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) in every fixed mod-216 slice.

## #1421 · Sparse native three-way CRT

For a separator \(t\bmod\ell^D\), a trie node at depth \(a\) describes one exact cylinder of mass \(\ell^{-a}\). Start from the inherited factors, apply all corrections at that depth, and let the product be \(P\). The unlisted children, \(\ell-c_v\) in number, contain no further corrections and contribute \((\ell-c_v)\ell^{-(a+1)}P\). The listed children provide a disjoint partition of the rest. At the deepest node this simply returns its full cylinder mass. Tracking nonzero products plus the number of zero factors preserves overlapping corrections and values restored from zero. The cost bound counts rational operations and leaves bit sizes and separator growth as separate costs. Both the standalone trie and the independent dense contraction reproduced the overlapping synthetic value \(77/108\).

The independent replay found the Pell step order by prime-factor division and confirmed the exact first return on each required orbit. It verified the nonzero transverse derivative at all six active addresses, and screened all possible neighbors through \(42403\) using the fact that the order divides \(p-1\) or \(p+1\). This gives the following isolated active component.

| Prime | Period | Root addresses | Cylinder prefixes |
|---:|---:|---|---|
| 11027 | 5513 | 2276, 4583 | \(19,32\bmod37\) |
| 30119 | 1369 | 1164, 1366 | \(1164,1366\bmod1369\) |
| 42403 | 7067 | 2571, 2993 | \(18,33\bmod37\) |

The depth-two prefixes have low digits 17 and 34. There are six distinct first digits, two second-digit nodes and the root, giving nine nodes for 1369 dense residues. Writing \(T_p=37^{a_p}m_p\), the private variables have moduli \(m_pp\) pairwise coprime and prime to 37. Each active cylinder therefore reduces its row's passing probability by \(p/[m_p(p+1)]\), from the \(1/m_p\) address probability and the odd determinant-valuation density \(p/(p+1)\). All six cylinders are disjoint even after truncating to the first digit. Their failures are mutually exclusive, so the independent dense CRT contraction also equals one minus the sum of the three marginal failure densities. The result is \(5704197376126235521/5716239301363655940\). The product of the passing marginals exceeds it by \(98212662498794917/93906379242802139782320\). These statements concern the three native local tests. All-prime density and actual integer representability remain open.

## #1424 · Complete bounded negative Pell seeds and the \(B=661\) gate

Let \(X^2-dY^2=-\delta^2\), \(Y>0\), and write the positive element \(\theta=X+Y\sqrt d\). With an integral norm-one unit \(\varepsilon=p+r\sqrt d>1\), any orbit can be reduced into \([\delta/\sqrt\varepsilon,\delta\sqrt\varepsilon)\). Both the unit and its inverse preserve integer coefficients. Since \(2X=\theta-\delta^2/\theta\), symmetry gives \(|X|\le\delta\sqrt{2p-2}/2\). Any larger integer cap is valid for exhaustive enumeration, though it may include extra seeds. Negative \(X\) is restored by sign symmetry, and \(X=0\) is counted once.

For \(X\ge0\), choose \(q_j\le Y<q_{j+1}\) and ignore any empty repeated-denominator interval. The adjacent convergents give a unimodular basis, so the secondary coefficient is \(b=\pm(Xq_j-Yp_j)\). Its bound follows by inserting \(Y\sqrt d\): the first error is \(q_j\delta^2/(X+Y\sqrt d)\le\delta^2/\sqrt d\), while the second is \(Y|q_j\sqrt d-p_j|<Y/q_{j+1}<1\). Thus the integer bound used in the code is sufficient, including an \(X=0\) solution. The Gram determinant of the two convergent vectors is \(-d\); multiplying the norm equation by the first diagonal coefficient \(A\ne0\) gives \((Aa+Bb)^2=db^2-A\delta^2\). Every surviving square gives at most two candidate \(a\) values, filtered exactly for integrality and the current and global windows. Fibonacci growth of convergent denominators bounds the number of blocks logarithmically in the cap, giving the stated test count with dependence on the numerical \(\delta\). The independent code compared five smaller complete windows against direct scans, including an \(X=0\) case.

The literal Gaussian endpoints \((5,4)\), \((25,6)\) give norms \(41,661\), inner product 149, and determinant of magnitude 70. The \(B=661=d\) old cap is \(200581810479580825296\), covering \(401163620959161650593\) possible signed integers \(X\). The complete compressed search uses 40 blocks and 15320 discriminant tests, and reproduces the ten seeds listed in the independent receipt. For the native ratio \(q=5^J\), \(J=78013467072450\), the square condition would give \(X=661q+149\) and \(\theta=X+\sqrt{X^2+70^2}\), with \(0<\theta/70<3d\,5^J\). The centered orbit representative bounds \(\varepsilon^{n-1/2}\le\theta/70\) for orbit exponent \(n\), which is nonnegative since \(\theta>70\). Taking the unit real part's bit-length lower bound and \(5<2^3\) gives the conservative cap \(1902767489573\).

A period modulo \(5^j\) multiplied by five is still a period modulo \(5^{j+1}\). Checking all five lifts of each live residue, including at each level a direct period proof, therefore covers every nonnegative exponent through that cap. At depth 20, only seed \((52731,2051)\) at exponent \(1072298738041\) survives. Its rational coordinate at depth 21 is \(149+4\cdot5^{20}\), and the full capped lift is empty. The exclusion is for this exact larger endpoint, not the full original coefficient box.

The pinned #1420 verifier was also rerun. An audit-only replay replaced only its seed enumeration with the independent compressed algorithm at the same old caps, preserving all counts, 6372 seed entries, and both minimum-index rows from the original receipt.

## Local verification

Run python3 -I -S -B check.py. It validates pins, the identical base-plane evaluator, manifest and five exact receipts, including byte equality of the original and compressed #1420 replay outputs.
