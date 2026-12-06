The corrected pairing gives an all-depth obstruction at four split places above **53 and 173**. It removes **53 affine residue sectors that passed the earlier factor screen**. At **39929**, where a root of \(g\) lies in the same residue disk as the root of \(J\), a different calculation excludes exactly **19,964 of the 39,928 simple slopes** on one forced affine line. The other half admit actual nonzero square ordinates at the two clustered roots. Literal \(C\) and global \(T\) remain **UNKNOWN**.

### Paired-branch criterion

Use \(E=\bar D=z\bar B-s\bar A\), so \(\bar A N+B E=J\). At a split place over an odd prime \(p\), let \(r\) be a simple integral root of \(J\), and suppose \(N,E\) each have a simple residual root at \(r\bmod p\). Write \(z_N,z_E\) for their lifts and \(n=N'(r),e=E'(r)\) for the unit derivatives. For a pair off the common branch,
\[
q_E-q_N=m,\qquad
q_F=v_p(z_F-r),\qquad m=v_p\bigl(\bar A(r)/B(r)\bigr).
\]
This follows by evaluating the paired identity at \(r\), since \(F(r)/(r-z_F)\) is a unit congruent to \(F'(r)\).

If \(r\,g(r)\) is a unit, the quotient of the ordinates has square class
\[
\left[\frac{h(z_E)}{h(z_N)}\right]
=\left[-\frac{\bar A(r)}{B(r)}\frac{n}{e}\right].
\]
Indeed, \(h(z)/(z-r)\) has the same nonzero residue on the whole disk. Thus odd \(m\) vetoes both ordinates at every lift depth. For even \(m\), the displayed unit class gives a further character test.

This criterion has a fixed support for the odd-\(m\) search. At a nonzero residual root, a vanishing \(\bar A\) forces \(B\bar B=0\), and a vanishing \(B\) forces \(A\bar A=0\). Candidate rational primes therefore divide the Gaussian norms of \(\operatorname{Res}(A,B)\) or \(\operatorname{Res}(A,\bar B)\). A residual root at zero instead requires \(p\mid J(0)\). The replay verifies \(v_{53}\) and \(v_{173}\) of the first resultant norm are both one.

In the table, \(s\bmod p=a+b(z-r_0)\). Each row excludes every \(b\) except the listed slope, where one derivative vanishes and the simple-root criterion stops.

| \(p\) | \(i\bmod p\) | \(r_0\) | \(a\) | \(m\) | Slope outside test | Newly vetoed after factor screen |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | \(23\) | 16 | 30 | \(-1\) | 43 | 8 |
| 53 | \(-23\) | 16 | 3 | \(1\) | 31 | 8 |
| 173 | \(80\) | 126 | 145 | \(1\) | 107 | 22 |
| 173 | \(-80\) | 126 | 91 | \(-1\) | 113 | 15 |

### The three-branch disk at 39929

At \(i\equiv-14772\), take \(c\equiv29144\). The roots \(0\), \(r\) of \(J\), and \(r_g\) of \(g\) have distinct residues after division by \(p\), namely \(0,4386,889\). Here \(m=1\). The derivatives are units unless \(b=38755\bmod p\).

For an off-branch pair, \(q_N\ge2\) gives consecutive ordinate valuations. If \(q_N=1\), write \(u=z_N/p\bmod p\). Unless \(u=0\) or \(889\), the numerator ordinate has valuation 3. In the two remaining cases the denominator ordinate has valuation 4, with residue after division by \(p^4\) given by
\[
\begin{cases}
8267(37858+2345b), & u=0,\\
19109(37858+2345b), & u=889.
\end{cases}
\]
Their ratio is a square, so the two choices give the same test. The nonconstant linear factor takes every nonzero value once on the simple slopes. Exactly half fail.

The passing half are feasible **at these two roots**. Prescribe \(z_N=p^2\) and set \(c=-A(z_N)/B(z_N)-d z_N\) in \(\mathbb Q_p\). Then \(h(z_N)/p^4\equiv24429\), a square unit, and the displayed test gives a square denominator ordinate. For example, \(b=0\) fails and \(b=3\) gives this two-root positive control. The other support roots were outside this test.

There is also the separate local exception \(s(r)=-A(r)/B(r)\) on these disks, where both clustered ordinates equal zero. The global affine pair cannot use a shared branch root because \(J\) is irreducible over \(\mathbb Q(i)\) and the support degrees are below six. The local exception was preserved throughout the calculation.

### Exact replay

The PARI/GP code below ran and printed `PASS affine paired branches`.

Run `python3 wave247_paired_disks.py` with SymPy for the independent replay, or `gp -q verify.gp` with PARI/GP.
