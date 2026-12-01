# Separate the full sextic word from its norm on mixed septics

**The sextic word at \(7\) excludes a whole mixed septic branch that survives both the ordinate and rational resultant tests at \(7\).** For squarefree reduction of type \(3+1^4\), every candidate with a \(7\)-adic ordinate has linear residues \(1,2,3,4\). Write \(f\) for its residual cubic. The full sextic condition is equivalent, locally, to
\[
\boxed{\quad v_7(S(t))\ \text{even},\qquad \chi_f(J(X-t))=+1.\quad}
\]
In particular, **every negative-sign cubic is excluded from the original target**, at every coefficient depth in this mixed partition. The earlier positive resultant control with cubic \(X^3+2\) is one such exclusion. A different irreducible septic passes the ordinate and every sextic component condition at \(7\). Neither control establishes a rational divisor for \(T\), and **\(T\) and \(C\) remain UNKNOWN**.

### The component condition

Let \(S\) be monic of degree seven, integral at \(7\), and coprime to the branch polynomial \(H=(t-X)G(X)J(X-t)\). For a root \(\beta\) of the sextic \(J(X-t)\), the preceding split-prime argument gives the necessary condition
\[
\eta=\frac{S(\beta)}{S(t)}\in \mathbb Q(\beta,i)^{\times2}.
\]
The factor from transforming to the odd coordinate is a sixth power and drops from the square class. If \(\eta\) is nonsquare in \(\mathbb Q(\beta,i)\), the normal closure contains a Frobenius representative fixing \(\mathbb Q(\beta,i)\) and flipping \(\sqrt{\eta}\). Its conjugacy class supplies positive-density split rational primes with a degree-one place of \(\mathbb Q(\beta)\) detecting the discrepancy. In particular, \(\eta\) must be square after completion at **each** sextic place over \(7\). [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)

At the factor \(q=X^2+2X+2\) of \(\overline{J(X-t)}\), the completion is unramified quadratic and already contains \(i\). For any \(\bar S\) coprime to \(q\), \(S(\beta)\) is a unit there. A rational \(7\)-adic unit reduces to a square in \(\mathbb F_{49}\), so the condition in this component is exactly
\[
v_7(S(t))\equiv0\pmod2,\qquad \chi_q(\bar S)=+1.
\]
For the mixed partition, the four linear residues contribute \(+1\) to \(\chi_q(\bar S)\): each of \(q(1),q(2),q(3),q(4)\) is nonsquare in \(\mathbb F_7\). Also \(\chi_q(f)=\chi_f(q)=\chi_f(J(X-t))\), by taking norms and swapping the resultant of degrees two and three. The other factors of \(\overline{J(X-t)}=4(X-2)^4q\) are squares on the cubic. This proves the boxed necessary condition.

**There is no additional sextic condition at \(7\) on this partition once the ordinate and the boxed conditions hold.** The Newton polygon of the literal \(J(d)\) gives one root of valuation \(8\), three of valuation \(8/3\), and the two unit roots accounted for by \(q\). The first two groups are respectively a rational root and a totally ramified cubic. In either component, adjoining \(i\) makes every unit of the original component square, leaving only valuation parity. [Newton polygon root valuations](https://docs.magma-maths.org/LocalFields/PadicRingsAndTheirExtensions/polynomials.html)

To check that parity, write \(\alpha\) for the unique root of \(S\) near \(t\), and \(n=v_7(\alpha-t)=v_7(S(t))\). In the two components under consideration, the other factors in \(S(\beta)/S(t)\) have unit ratio. In the cubic component the normalized valuation of \((\beta-\alpha)/(t-\alpha)\) is zero if \(n<8/3\), and \(8-3n\) otherwise. It is even for even \(n\). In the rational component the valuation is zero for \(n<8\), and \(8-n\) for \(n>8\). At \(n=8\), the other three small roots contribute total valuation \(8\) to \(J(\alpha-t)\), while \(v_7(G(\alpha))=2\). The ordinate test at \(\alpha\) therefore forces \(v_7(\alpha-\beta)\) even. Subtracting \(n=8\) preserves parity. This proves the stated local equivalence.


### Replay

Run `python3 -B replay.py` with SymPy. The pinned original input is included. The coefficient at degree five lies on the horizontal Newton edge. Exact 7-adic criterion for the original mixed squarefree 3+1^4 chart, with two irreducible local ordinate/resultant-positive controls having opposite full sextic outcomes. All negative-sign cubics are excluded. A local full pass does not solve original T or C.
