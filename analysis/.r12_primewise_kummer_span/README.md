# Determine the missing primewise Kummer support span

**For a fixed panel of local rows, the exact missing information is the span of the individual cofactor-prime character columns.** One can compress that span further by quotienting out the known columns with zero target parity. Aggregate Jacobi symbols do not determine the resulting space. The replay gives two explicit cofactor controls with identical residues at the entire panel, but only one defeats the five-row obstruction. Every prime in the controls has a modular Pell witness for the same quadratic factor of $B$.

### The factorization-free test

Let $A=t+8,\ B=A+1$, and use the three Kummer coordinates on $Y^2=X(X-AD)(X-BD)$. Write the selected local equations as $m$ binary rows. Append a last row for the denominator-orientation parity difference, which must equal 1 to repair the mixed seed.

Let $K\subseteq\mathbb F_2^{m+1}$ be the span of the columns for the known support. At an unknown prime $r$ outside the panel and $D$, the only possible support column is

- $(r,r,1)$ if $r\mid A$;
- $(r,1,r)$ if $r\mid B$.

Indeed, odd valuations can occur only in root differences whose roots collide modulo $r$, and the product of the three classes is a square. At a panel prime the valuation bits of these new columns are zero, so their row entries use only the Legendre characters of $r$. Let $W\subseteq\mathbb F_2^m$ be the span of those row vectors over the unknown primes. The selected system excludes alignment exactly when
$
(0,1)\notin K+(W,0).
$
This is an exact statement about the selected **linear system**. Membership need not come from a rational point.

More precisely, set $K_0=\{z:(z,0)\in K\}$. If $K$ has no column combination with last bit 1, the obstruction is immediate. Otherwise choose $(a,1)\in K$. Alignment survives the linear test exactly when $a\in K_0+W$. Thus the extra information needed is the image of $W$ in $\mathbb F_2^m/K_0$. Any **proved upper bound** for that image can be used without factoring the cofactors.

For the previous five-row certificate, XOR of the rows gives the target on known support. On an unknown $A$-side prime its discrepancy is the nonsquare bit of $(r/(5\cdot113\cdot101\cdot7177))$. On a $B$-side prime it is the bit of $(r/(5\cdot7177))$. The fixed certificate extends exactly when those characters are $+1$ **on every individual prime on its side**. A Jacobi symbol of a whole cofactor gives only the exponent-weighted XOR of these bits.

The Pell structure supplies some individual character constraints without factoring. For $Z=2yw$ and $y^2-250w^2=1$, put $H=y^2+250w^2$. Then
$
5A=(50Z^2+9)^2-41,\qquad
B=(10Z^2+3)(50Z^2+3),\qquad H^2=1+250Z^2.
$
Away from primes dividing the displayed constants, the $A$-side primes have $(41/r)=1$. The first $B$ factor forces the two characters of $-30,-74$ to be $+1$; the second forces those of $-6,-14$ to be $+1$. One may take the span of the signatures consistent with these restrictions as a factorization-free upper bound. These restrictions alone do not certify that the five-row discrepancy vanishes.

### Strict cofactor control

Keep the known $Z=24$ support columns and test two alternative inputs for an anonymous $B$-side cofactor:
$
N_0=41902442827561,\qquad N_1=269\cdot5073689306789.
$
Both are $1\bmod 5986063261080$, so all observed residues and aggregate Jacobi characters agree. These are **support-column controls**, not two claims about the cofactors of the same consecutive pair.

For $N_0$, its single prime adds the zero column, and the obstruction survives. The two primes of $N_1$ each add column 16, encoding the five panel bits and a zero target bit. The known generator $(5,1,5)$ has column 48. Their XOR is 32, precisely $(0,1)$. Thus the second support defeats the entire five-row linear obstruction even though the aggregate column is zero. The replay checks explicit $y,w\bmod r$ for all three primes with $y^2-250w^2=1$ and $50(2yw)^2+3=0$.



Run `python3 -B replay.py`. The alternative cofactors are support-only controls; no claim of factoring the literal frozen offsets.
