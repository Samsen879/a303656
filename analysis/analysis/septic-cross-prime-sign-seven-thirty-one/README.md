# Use the sextic square sign to exclude a joint 7-and-31 slope pattern

**A third prime distinguishes the two depths. If six roots of the septic are nonintegral at \(31\), the integral quintic at \(7\) must use depth \(8\).** The signed test at \(31\) forces the **negative-square** sign in the literal sextic field. Depth \(2\) at \(7\) forces the opposite sign, so that joint pattern is excluded at every lift depth.

The restriction is sharp locally. I verified three irreducible rational supports with the same coefficient denominator \(7^2 31^{12}\). Two pass the tested words with a consistent sign at both primes. The third has an ordinate and passes the component tests separately at both primes, but the required global signs disagree. **The original \(T\) and \(C\) remain UNKNOWN.**

### Why \(31\) forces the sign

For a root \(\beta\) of the irreducible sextic \(J(X-t)\), set \(K=\mathbb Q(\beta)\) and \(\eta=S(\beta)/S(t)\). The full split-prime word implies \(\eta\in K(i)^{\times2}\). Consequently there is a single sign \(\sigma\) such that \(\sigma\eta\) is square in \(K\). The sign is unique because \(K\) has a rational completion at \(31\), where \(-1\) is nonsquare. In particular the two odd-residue sextic components at \(31\) must agree with the sign found at \(7\).

The literal \(H=(t-X)G(X)J(X-t)\) has squarefree reduction at \(31\). The branch factors have degrees \(1\) for \(X-t\), \(1,1,1,5,8,11\) for \(G\), and \(1,1,2,2\) for the sextic. Outer components contribute principal units to all branch ratios. With six outer roots, the remaining integral part \(B\) is linear.

At each simple branch \(f\), the corrected numerator sign is the character of
\[
(-1)^{m_f}\frac{\bar B/f^{m_f}}{(\bar H/f)^{m_f}},
\qquad m_f=v_f(\bar B).
\]
Divide its sign by the sign at \(X-\bar t\) in odd residue degree. This is exact even when the linear support meets a branch, by the norm-derivative cancellation. The replay checks all 31 linear residues. Only **\(B\equiv X-20\)** can have an ordinate and satisfy the forced negative \(G\)-word. It meets a simple \(G\)-branch, and its corrected sextic ratio signs are **\((-,-,+,+)\)**. Thus it forces \(\sigma=-1\), independently of how closely the support root approaches that branch.

### Exact controls

All three supports are Eisenstein at \(2\) after clearing denominators. Each has an ordinate and a square sextic resultant **locally** at both primes. At \(7\) they have two outer roots and the same integral quintic reduction.

| Depth at \(7\) | Integral part at \(31\) | Sextic sign at \(7\) | Sextic sign at \(31\) |
|---:|---|---:|---:|
| 8 | Linear near \(609\), six outer roots | \(-\) | \(-\) |
| 2 | Linear near \(609\), six outer roots | \(+\) | \(-\) |
| 2 | Cubic \(X^3+2X^2+2X+19\bmod31\), four outer roots | \(+\) | \(+\) |

The middle row is excluded by the single global sign. The last row establishes that the depth-two obstruction depends on the six-outer-root hypothesis at \(31\).


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. If six roots are nonintegral at 31, the forced G sign and linear component census force a negative sextic square sign. This excludes depth 2 at 7 when there are two outer roots there. Actual same-denominator irreducible consistent/inconsistent controls passed. No global T or C resolution.
