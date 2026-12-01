The affine plane \(s=c+dz\) has exactly **eight jointly realizable residue-sector pairs above 5**. Above 17, the screens leave **at most 24 sectors at \(i\equiv4\)** and **at most 50 at \(i\equiv-4\)**. Of those, 10 and 27 respectively give actual local ordinates for every lift in the sector. I also verified a single Gaussian-integer parameter that gives all four local ordinates at each of 5, 17 and 37. That parameter fails at 13. **The literal \(C\) and global \(T\) remain UNKNOWN.**

### Scope and results

Use \(z=X-5^{10}\), \(A=U+iV\), \(B=W+iZ\), \(J=A\bar A+zB\bar B\) and \(h=-zgJ\), with the literal coefficients in the replay. The two supports are
\[
N=A+sB,\qquad D=zB-\bar s A.
\]
I require a square ordinate in the residue field of **each root of both individual supports**. A construction that cancels common factors before imposing ordinate conditions has a different scope.

At a split prime, write the projective reduction of \([1:c:d]\) as \([\ell:a:b]\). In the row indexed by \(i\equiv j\), the two tests are on \(\ell A_j+(a+bz)B_j\) and \(\ell zB_{-j}-(a+bz)A_{-j}\). The row for \(-j\) uses the conjugate parameter residues, which can be chosen independently in the split local algebra.

| Place | Sectors left by the proved necessary tests | Sectors with proved local realizations |
|---|---:|---|
| \(5,\ i\equiv2\) | 2 | Exactly \((a,b)=(1,1),(2,2)\) |
| \(5,\ i\equiv-2\) | 4 | Exactly \((1,1),(2,2),(2,4),(4,4)\) |
| \(17,\ i\equiv4\) | 24 | Every lift of \((1,15),(2,1),(2,4),(3,5),(5,4),(5,12),(5,16),(8,11),(9,3),(9,10)\) |
| \(17,\ i\equiv-4\) | 50 | Every lift in the 27 sectors in which all finite residual factors have nonzero square ordinate |

All listed sectors have \(\ell=1\). The remaining 14 and 23 sectors at 17 are unresolved by these tests.

### Why the screens work

For a residual irreducible factor \(f\) of multiplicity \(m\), a nonzero square value of \(h\bmod f\) gives a square at every root in that cluster. If the residue value is nonsquare and \(m\) is odd, some root has odd local degree over the unramified field of \(f\). Its residue degree is odd, so the nonsquare persists. This also covers repeated factors of odd multiplicity. Roots of negative valuation give squares at the split primes here because \(\deg h=34\) and its leading coefficient is a square unit.

At the positive place above **5**, the first screen leaves \((1,1),(2,2),(3,3)\).

- In \((3,3)\), the simple denominator root at zero satisfies \(z/25\equiv2\bmod5\) for every lift. Using \(g(0)\equiv1\), \(J(0)/25\equiv1\), \(J'(0)\equiv4\bmod5\), the unit \(h(z)/5^4\) is nonsquare.
- For \((1,1)\), take \(c=16,d=1\) at this embedding. The numerator is cubic with constant valuation 2 and reduction \(2z^3\), so all three roots have valuation strictly between 0 and 2. Throughout this range \(h(z)/z^2\) is a square unit. The denominator root at zero is \(276650\bmod5^8\), with \(h(z)\equiv218750=14\cdot5^6\bmod5^8\). Its ordinate is a square.
- For \((2,2)\), take \(c=d=2\bmod125\). The denominator cluster at zero reduces after \(z=5w\) and division by 25 to \(2w^2+w+2\). Both roots have valuation 1 in \(z\), including when the scaled roots are in a ramified extension. The numerator loses one degree in reduction, and the escaping root has a square ordinate. The other factors pass the unit test.

At the positive place above **17**, \(A_{-4}(0)/17\equiv2\) and the denominator derivative at zero is \(10-2a\bmod17\). For \(a\ne0,5\) the simple root has \(z/17\equiv u=a/(5-a)\), and \(h(z)/17^2\equiv-u(2+u)\). This rejects 29 of the first 54 sectors. When \(a=5\) in the three listed positive sectors, the denominator has a double zero in reduction and constant valuation 1. The two roots have valuation \(1/2\), and \(h(z)/z^2\) has square residue \(-1\).

The second test at 17 is joint. If a simple support root meets a simple nonzero branch of \(h\), its ordinate can be a square only if it agrees with the branch root modulo \(17^2\). Otherwise the ordinate has valuation 1. Each agreement is a linear condition on the same two next digits of \(c,d\). Simultaneously testing all such conditions rejects the additional sectors \((5,10)\) at \(+4\) and \((15,12),(16,16)\) at \(-4\).

### Same-parameter controls

\[
(c,d)=(68877+24750i,\ 75002+33750i)
\]
gives actual local ordinates on both supports at both embeddings of 5, 17 and 37. At \(13,\ i\equiv5\), its numerator has a simple irreducible factor \(z^2+2z+6\) with nonsquare ordinate. Its supports are coprime over \(\mathbb Q(i)\), as certified by the reduction at 37.

The parameter \((7252+69375i,\ 30377+23125i)\) has the same certified local behavior at 5 and 17. At \(37,\ i\equiv6\), it reduces to \(c=d=0\) and its numerator has an irreducible cubic with nonsquare ordinate. This gives a genuine independent cut at 37.

### Exact replay

PARI/GP, with no external inputs. I ran the checks and obtained `PASS affine classifiers and CRT controls`.

Run `python3 wave245_affine_plane.py` (SymPy) or `gp -q verify.gp` (PARI/GP). Both use the literal coefficients; the independent Python implementation replays the projective residue counts, the low-depth arithmetic and same-parameter controls.
