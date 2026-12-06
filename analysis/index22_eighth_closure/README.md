**All 121 capable children of the literal index-22 parent \(x_3\equiv49\pmod{121}\) first fail at \(11^8\).** The parent has \(11^{18}\) original-coordinate roots modulo \(11^7\) and zero modulo \(11^8\). One identity in the original rows covers all 121 children.

With \(p=11\), twist \(1\), gauge \(x_0=1\), and zero-based original row IDs, the identity on the entire live chart is
\[
\boxed{F_{30}-10p^3F_{27}\equiv4p^7\pmod{p^8}.}
\]
The chart uses the unreduced integer sections \(c=3+3a+8b\) and \(d=7+9a+2b+8c\). At any candidate eighth-layer root, \(F_{27}\) vanishes, so the identity contradicts \(F_{30}=0\). The replay also constructs two actual seventh-layer roots in different mod-\(p^3\) children. For each, the original row-30 carry is \(4\) and its entire Jacobian row is zero modulo \(p\), independently excluding every eighth digit above that witness.

| Level | Mod-\(p^3\) children reaching it | Original-coordinate roots over the parent |
|---|---:|---:|
| \(p^6\) | 121 | \(45\,949\,729\,863\,572\,161=11^{16}\) |
| \(p^7\) | 121 | \(5\,559\,917\,313\,492\,231\,481=11^{18}\) |
| \(p^8\) | 0 | 0 |

### Coverage and precision

The 25-variable unit block gives a unique graph over free indices 25 through 31. The fourth-layer equations leave four first-digit parameters \(a,b,c,d\). At level five, row 15 imposes \(d=7+9a+2b+8c\bmod p\). At level six, the normalized row \(F_{28}+5pF_{27}\) imposes \(4+4a+7b+6c=0\bmod p\). Using the displayed integer sections and allowing arbitrary higher digits therefore covers every possible eighth-layer point above the parent.

For the eighth-layer check, the graph is an integral power series in the free-coordinate increments. The increments have weight 2 in \(a,b\) and weight 3 in each component of the higher-digit vector \(T\). A Taylor monomial of weight at least 8 consequently vanishes modulo \(p^8\). The other monomials form an 80-node weighted lower set. Newton interpolation on that set is triangular with diagonal entries that are products of factorials at most \(3!\), all units modulo \(p^8\). Thus the 80 raw congruence checks below prove the row identity coefficientwise, with all \(T\) allowed.

The earlier positive counts are also replayed. Per live mod-\(p^3\) child, the successive free-digit dimensions are \(3,4,7\) at level six and \(2,3,4,7\) at level seven. The extra seventh-layer row has nonzero value \(9\) on a fixed kernel vector of the four head rows for every \(a,b\). This gives rank five uniformly and accounts for all digit multiplicities.


### Replay

Run `python3 -B index22_eighth.py`. The replay verifies the frozen evaluator and prints two witnesses in distinct literal mod-11^3 children. Only the named x3=49 mod-121 parent from #461 is closed by this certificate.
