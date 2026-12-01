The remaining derivative-zero sector at **\(53,\ i\equiv23\)** is excluded at every lift depth for global affine parameters. I also verified two exact local controls in that sector. One passes the entire numerator support and fails the denominator, while the other passes the entire denominator support and fails the numerator. The other five derivative-zero sectors from 53, 173 and 18541 all have a simple outer-root veto. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### A cluster norm test that allows repeated reduction

Use \(N=A+sB\) and \(E=\bar D=z\bar B-s\bar A\), so \(\bar A N+BE=J\). Let \(r\) be a simple root of \(J\) over \(\mathbb Q_p\), with \(r\,g(r)\) a unit. Assume both supports have roots in the residue disk of \(r\), and work off the shared-root case \(N(r)=E(r)=0\).

For either support \(F\), take the monic Hensel factor containing the entire cluster. The complementary factor evaluates to a unit at \(r\). On the cluster disk, \(h(z)/(z-r)\) is a unit, so the valuation of the product of the clustered ordinates, counted with multiplicity, is exactly \(v_p(F(r))\). If every ordinate is square in its own root field, that product is a square by taking field norms. Thus \(v_p(F(r))\) must be even, **even if the residual factor is repeated or its lift is ramified**.

For the pair, evaluation at \(r\) gives
\[
v_p(E(r))-v_p(N(r))=v_p\!\left(\bar A(r)/B(r)\right).
\]
An odd right-hand side is therefore an all-depth veto. At \(53,\ i\equiv23,\ r\equiv16\), that difference is \(-1\). This closes the sector \((c,d)\equiv(31,43)\), where \(E\) has a double residual root. The shared-root case is a separate local possibility with zero ordinates. A global affine pair cannot have that shared root because \(J\) is irreducible over \(\mathbb Q(i)\) and the support degrees are below six.

### Exact field counts at 53

Both controls use the same embedding and the same residue sector. In the table, \(a_F\) counts the local fields of the support and \(b_F\) counts the fields after adjoining the ordinate. A full support passes exactly when \(b_F=2a_F\).

| Integer lift \((c,d)\) | \((a_N,b_N)\) | \((a_E,b_E)\) |
|---|---:|---:|
| \((448883308913,43)\) | \((2,4)\) | \((2,3)\) |
| \((168601969327,910537990919)\) | \((2,3)\) | \((3,6)\) |

The outer factor of each support is an unramified quadratic with square ordinate. In the first lift, the double denominator cluster is a ramified quadratic. Its two distances from \(r\) have valuation \(1/2\), giving an odd ordinate valuation in the ramified field. In the second lift, that same double residual cluster splits into two rational roots with square ordinates. The simple numerator root then has ordinate valuation 5.

The five other derivative-zero sectors checked were \((p,i,d)=(53,-23,31),(173,80,107),(173,-80,113),(18541,-6526,2146),(18541,-6526,3738)\). Each has a simple outer factor with nonsquare ordinate, independently of its repeated cluster.

### Exact replay

The PARI/GP replay verifies the residual factors, Newton data and Hensel inequalities that determine the field counts. It ran and printed `PASS six repeated derivative sectors and field counts`.

Run `python3 wave249_repeated_branch.py` (independent SymPy replay) or `gp -q verify.gp`. The repeated local clusters are determined by the displayed Hensel and Newton inequalities, not by an unverified residue-only square test.
