# Original binomial Kummer chart: global exclusion

**The original degree-seven binomial chart is excluded for the designated Kummer class \(T\), at every rational \(k\) with \(X^7-k\) irreducible.** The full words at split good primes force the sextic norm \(R(k)\) to be a rational square. The exact \(7\)-adic ordinate condition forces \(R(k)\) to be a nonsquare. This closes the chart without factoring the support resultant or bounding the height of \(k\). The original \(T\) and \(C\) remain **UNKNOWN** outside this result.

### Split-prime words force a square norm

Keep the original ordinate polynomial \(H(X)=(t-X)G(X)J(X-t)\), put \(w=t^7\), and write the odd coordinate as \(z=A_0/(X-t)\) with \(A_0=-G(t)J(0)\). At every good prime \(p\equiv1\pmod4\), the designated target has the word of \(z\). This is the reduction of the fixed support \(z=0\) over \(\mathbb Q(i)\).

Let \(\beta\) be a root of \(J(X-t)\) and \(K=\mathbb Q(\beta)\). The replay certifies \([K:\mathbb Q]=6\) by irreducibility modulo \(73\). The monic transformed support of the binomial divisor is
\[
u(z)=\frac{(tz+A_0)^7-kz^7}{w-k}.
\]
At \(z_\beta=A_0/(\beta-t)\) it satisfies
\[
\frac{u(z_\beta)}{z_\beta}
=\left(\frac{A_0}{\beta-t}\right)^6
 \frac{\beta^7-k}{w-k}.
\]
Consequently, equality of the full words requires \(\eta=(\beta^7-k)/(w-k)\) to have square residue at each good split prime of degree one in \(K\), away from the finitely many primes where the evaluation is nonunit. The assumed irreducibility of \(X^7-k\) ensures \(w-k\ne0\) and \(\beta^7-k\ne0\).

If \(\eta\) were nonsquare in \(K(i)\), take the normal closure \(L/\mathbb Q\) of \(K(i,\sqrt\eta)\) and an automorphism \(\sigma\) fixing \(K(i)\) and flipping \(\sqrt\eta\). The conjugacy class of \(\sigma\) has positive prime density \(|\operatorname{Cl}(\sigma)|/[L:\mathbb Q]\). At each such unramified rational prime one can choose a place of \(L\) with Frobenius \(\sigma\). It gives a degree-one prime of \(K\), a split prime for \(i\), and a nonsquare residue for \(\eta\). Removing finitely many bad primes leaves the same density. Thus having the full target word at all good split primes forces \(\eta\) to be square in \(K(i)\). [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)

For an element of \(K\), being square in \(K(i)\) means it is a square or the negative of a square in \(K\). The degree of \(K\) is even, so either sign gives a rational square norm. Therefore
\[
R(k)=\operatorname{Res}_X(X^7-k,J(X-t))
    =J_6^7(w-k)^6 N_{K/\mathbb Q}(\eta)
    \in\mathbb Q^{\times2},
\]
since \(J_6\) is itself a square. This step uses no choice of a rational representative for the target at inert primes.

### The all-depth obstruction at \(7\)

- **\(v_7(k)<0\).** In each component of \(X^7-k\), the ordinate is \(-J_6X^{34}\) times a principal unit. At least one component has odd degree over \(\mathbb Q_7\), since the total degree is seven. Its residue degree is odd, so \(-1\) is nonsquare there.
- **\(k\in\mathbb Z_7\), \(k\not\equiv2\pmod7\).** All roots reduce to \(k\bmod7\), since \(X^7-k=(X-k)^7\) in characteristic seven. The values of \(H\) exclude \(k\equiv0,5,6\) using an odd-degree component. For the other residues \(1,3,4\), the sextic norm reduces to \(J(k-t)\), with values \(6,5,5\), all nonsquares in \(\mathbb F_7\).
- **\(k\equiv2\pmod7\).** If \(v_7(k-w)=1\), the polynomial for \(d=X-t\) is Eisenstein. Then \(v_7(d)=1/7\) in a component with residue field \(\mathbb F_7\). If \(v_7(k-w)\ge2\), \(k\) has a seventh root \(\alpha\in t+7\mathbb Z_7\). Indeed the map \(((1+7s)^7-1)/49\) is \(s\bmod7\) and has unit derivative, so Hensel applies. In the component \(X=\alpha\zeta_7\), \(v_7(d)=1/6\), again with residue field \(\mathbb F_7\). In both cases \(G(t+d)/d\) and \(J(d)/d^4\) are units with residues \(5,5\). Hence \(H(X)/d^6\equiv-25\pmod{\mathfrak m}\), a nonsquare. This also treats \(k=w\) for the local ordinate test.

Thus a \(7\)-adic ordinate permits only \(k\equiv1,3,4\), and on all three disks it forbids the square norm forced by the split-prime words.


### Replay

Run `python3 -B replay.py` with SymPy and the adjacent #1944 input fixture. The exact `7`-valuations of the coefficients of `J` in ascending order are `(16,8,8,5,0,0,0)`. For the two ramified components, all terms below degree four in `J` have valuations strictly larger than `4v_7(X-t)` by these exact valuations; similarly the constant of `G(t+d)` has valuation at least one, its derivative is a unit, and all higher coefficients are integral. Thus both local normalized units have the claimed residue 5 at depths `1/7` and `1/6`. The original Kummer class and C in other charts remain open.
