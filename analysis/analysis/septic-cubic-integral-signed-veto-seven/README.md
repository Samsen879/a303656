# Exclude a cubic integral part for the signed original word at 7

**The forced negative \(G\)-word excludes every septic with four nonintegral roots at \(7\).** The integral part would be cubic. The sign at the rational \(G\)-root near \(t\) forces that cubic’s reduction to contain \(X-2\), and none of the resulting reductions passes the three corrected character tests. This rules out the joint pattern of four nonintegral roots at both \(7\) and \(11\), even though a cubic integral part can pass the signed test at \(11\).

I verified two irreducible rational supports with the **same exact coefficient denominator** \(7^6 11^{12}\). Both pass the signed test at \(11\) and have ordinates and square sextic resultants at both primes. At \(7\), the support with two outer roots passes the signed tests, while the one with four fails. **The original \(T\) and \(C\) remain UNKNOWN.**

### Cubic exclusion at \(7\)

Strip the negative slopes and let \(B\) be the monic integral part. The outer components contribute principal units to every branch ratio. For the rational \(G\)-root \(\gamma_0\) with \(v_7(\gamma_0-t)=2\), the forced sign requires \(B(\gamma_0)/B(t)\) to be **negative square** in \(\mathbb Q_7\). If \(X-2\nmid \bar B\), that ratio is a principal unit. Since \(-1\) is nonsquare, this forces \(X-2\mid\bar B\).

If \(B\) is cubic, write
\[
\bar B=(X-2)^m U,\qquad 1\le m\le3,\quad U(2)\ne0.
\]
Any irreducible factor \(f\) of \(U\) at which \(\bar H\) is a nonsquare unit must occur with even multiplicity. This follows because every support component above \(f\) must have even relative residue degree for the ordinate to be square. The replay uses just that necessary condition, followed by the exact corrected bits at \(q,g_2,g_{20}\).

| Multiplicity \(m\) | Residual choices | After ordinate screen away from \(2\) | After \(q\) | After \(g_2\) | After \(g_{20}\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 42 | 17 | 6 | 3 | 0 |
| 2 | 6 | 3 | 0 | 0 | 0 |
| 3 | 1 | 1 | 0 | 0 | 0 |

The three finalists are \(U=X^2+X+4,\ X^2+3X+5,\ X^2+X+6\). Each has \(g_{20}\)-bit \(-1\). This exhausts the cubic reductions, including repeated factors, and uses no bound on the depths of lifts. Together with the earlier linear exclusion, it leaves **at most two nonintegral roots at \(7\)** and **at most four at \(11\)**.

### Same-denominator controls

Both controls use the passing integral cubic \(X^3+8X^2+9X+9\bmod11\), with quadratic outer components at depths \(2,4\) there. At \(7\) they use the same rational abscissa \(t+3\cdot49\) for the integral linear component. The positive control adds \(X^4+X^3+2X^2+1\bmod7\) and two outer roots at depth \(3\). The negative control adds \(X^2+X+4\bmod7\) and two outer roots at each of depths \(1,2\). Thus both denominators have \(v_7=6\), although the numbers of outer roots differ.

In the positive control the linear depth \(2\) precedes both small sextic depths, so their ratios are principal units. The rational \(G\)-ratio at \(\gamma_0\) has residue \(2/3\), a nonsquare. The other odd-degree \(G\)-ratios are nonsquare because their numerator signs are positive and the normalized denominator sign is negative. The even-degree bits all pass. In the negative control the \(q\) and \(g_2\) bits pass, and the \(g_{20}\) bit fails.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Exact exhaustive reductions at 7 eliminate every cubic integral part required by four nonintegral roots. At most two outer roots remain at 7; at most four at 11. Irreducible rational controls with the same exact denominator distinguish the two cases. Does not settle original T/C.
