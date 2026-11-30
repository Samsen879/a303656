# Exact adaptive one-error correction: 2p+1 versus fixed 3p

For every prime \(p\ge5\), deterministic adaptive correction of one arbitrary erroneous answer in the code
\[
F(i,y)=a_i+(b+ci)y,\qquad a_i,b,c\in\mathbb F_p,
\]
has **exact worst-case cost \(2p+1\)**. The zero transcript takes exactly \(2p\) queries in the optimal scheme. At \(p=5\), this gives **10 queries on the zero transcript and 11 in the worst case**, compared with 15 for a fixed design.

## Two-stage decoder

Query \((i,0)\) and \((i,1)\) for every \(i=0,\ldots,p-1\). Write the received values as \(u_i,v_i\). The differences \(v_i-u_i\) disagree with the true affine slope vector \(b+ci\) in at most one class. Two distinct affine slope vectors differ in at least \(p-1\) positions, so exactly one slope vector lies within one disagreement of the received differences.

With that slope vector recovered, compare \(u_i\) and \(v_i-(b+ci)\). If all pairs agree, they give the intercepts and the decoder stops. If a pair disagrees, it is the unique affected class and the error has already been spent. Query \((i,2)\) in that class and subtract \(2(b+ci)\) to recover \(a_i\). Every query is a distinct literal node with \(i+y\le p+1\le2p\).

The decoder also works for the **full mixed-radius module** from #1397 modulo \(p^{p-1}\). Its slopes lie in the subgroup \(p^{p-2}\mathbb Z/p^{p-1}\mathbb Z\). Fit the received differences to those subgroup-valued affine vectors, counting any difference outside the subgroup as a disagreement. The same distance argument applies. Once the intercept values are corrected, the unit Vandermonde matrix on \(0,\ldots,p-1\) recovers the restricted polynomial.

## Sharp adversary

Follow the all-zero transcript of any deterministic strategy. It must query each residue class of \(i\) at least twice. With no queries in a class, the word equal to \(1\) on that class and \(0\) elsewhere is invisible. With one query, the adversary can hide it using the one allowed error.

If the zero transcript takes more than \(2p\) queries, the worst-case lower bound already follows. Otherwise it has exactly two queries per class. Change only the last reply from \(0\) to \(1\), and let \(j\) be the class of that last query. The resulting transcript through query \(2p\) is consistent with both:

- The zero word, with its last answer corrupted.
- The indicator of class \(j\), with its first answer in class \(j\) corrupted.

The query sequence through query \(2p\) is identical in both cases because the previous replies agree. The strategy must ask at least one more question. For the full module, replace \(1\) in this adversary by \(p^{p-2}\).

## \(p=5\) branch certificate

I checked the clean branch and all 40 nonzero first-stage error patterns. They used 10 and 11 queries respectively, and all recovered the original parameters. The check at one truth suffices for every truth because subtracting the true word translates the affine slope fit and preserves the adjusted-intercept comparisons.




The exact adaptive optimum above is for \(p\ge5\). At \(p=3\), the affine slope code has distance two, so the first-stage slope fit can be ambiguous.
Extension of #1397. `python3 -I -B verify.py` replays every one-error branch at p=5.
