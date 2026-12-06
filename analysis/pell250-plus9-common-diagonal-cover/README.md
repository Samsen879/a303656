# A common diagonal Pell-cover obstruction for the two +9 factors

**No single diagonal Pell cover \(\eta^2=1+DU^2\), with \(D\in\mathbb Q^\times\), can make both \(1+30U^2\) and \(1+150U^2\) symbolic two-square norms and have a rational lift at even one frozen index.** The obstruction is at 79 and holds even on the phases where the first factor has valuation two. There is also a literal control where a cover for the first factor passes the named local tests, while the second factor has valuation one at 1525331.

### Exact diagonal-cover criterion

For \(c=30\) or \(150\), the factor \(1+cU^2\) is a rational-function sum of two squares on \(\eta^2=1+DU^2\) exactly for the following coefficient types, with rational \(a,r\):
\[
\begin{array}{c|c}
D&\text{Norm identity}\\ \hline
c-a^2&\eta^2+(aU)^2\\[1mm]
c(1+r^2)&\displaystyle N_{\mathbb Q(i)/\mathbb Q}
       \left(\frac{\eta+ir}{1+ir}\right).
\end{array}
\]
For necessity, if \(D\ne c\), a zero above \(U^2=-1/c\) is simple and has residue field \(\mathbb Q(\sqrt{-c},\sqrt{1-D/c})\). A simple zero of a sum of two squares requires \(i\) in its residue field. Since \(\mathbb Q(\sqrt{-c})\ne\mathbb Q(i)\), this forces \(1-D/c\) into square class \(-1\) or \(c\). The case \(D=c\) gives a square.

The high-coefficient construction is also reversible at a **fixed** integer \(U\). Given \(1+cU^2=x^2+y^2\), choose the sign of \(x\) so \(x\ne1\), and set \(r=y/(1-x)\), \(\eta=x-ry\). Then \((x+iy)(1+ir)=\eta+ir\) and \(\eta^2=1+c(1+r^2)U^2\). Conversely a rational lift on such a cover gives a rational two-square representation of the integer factor, hence an integer one by the inert-prime criterion.

### Why the two coefficients cannot be shared

On the frozen orbit, \(U=Z/3\equiv34\bmod79\), so \(A=1+30U^2\equiv0\bmod79\) and \(U\) is a unit. For a cover making \(A\) a norm:

- In the low type, \(\eta^2=A-a^2U^2\). If \(v_{79}(a)\le0\), division by the square \((aU)^2\) gives unit \(-1\bmod79\), impossible.
- In the high type, \(\eta^2=A+30r^2U^2\). If \(v_{79}(r)\le0\), division by \(r^2\) again gives unit \(-1\bmod79\).

Thus a rational lift for the first factor forces \(D\equiv30\bmod79^2\). For \(B=1+150U^2\), the low type would then require \(a^2\equiv120\bmod79\), and the high type would require \(r^2\equiv-4/5\bmod79\). Both are nonsquares. This obstruction concerns a **common coefficient**. A tenth witness could still give two separate coefficients through the reversible construction.

For an integer control, \(D=29\) gives the simultaneous identities \(A=\eta^2+U^2\) and \(B=\eta^2+(11U)^2\), for example at \((\eta,U)=(9801,1820)\). This Pell point lies off the frozen orbit. The 79 argument excludes the entire \(D=29\) cover on the literal orbit.

### Literal independent-factor control

At the previously certified frozen index \(k=18160658398237794025414\), one can choose an integer \(r\) by CRT so that the **first-factor** cover \(D=30(1+r^2)\) has local lifts at 2, 3, 5, 79, 1525331, and every original negative witness prime. At 79 choose \(r\equiv-237\bmod79^2\); the auxiliary square has residue \(25\cdot79^2\bmod79^3\). At 1525331 choose \(r\equiv0\); the auxiliary square is a nonzero square modulo that prime, while the actual \(B\) has valuation one there. The replay checks the remaining CRT choices and all 47 original negative gates, including exact \(e=73\). No global lift for this first-factor cover is certified.

Run `python3 verify.py`. It checks every original negative gate and all named first-factor local lifts, plus the off-orbit common cover. The common-coefficient obstruction is exact; the two-factor norm with separate covers remains open.
