The minimum extension has **index \(199^2\cdot6367\)** over the component of the archive that fixes both first reads. It controls every pair of \(199\)-digits and, whenever the second digit retains label \(671\), every next \(6367\)-digit independently of the first read.

### The extension and its minimum index

Put \(p=199,\ q=6367,\ S=157081129293072600000,\ J=13S\). Use the literal archived anchor
\[
(j_*,n_*)=(136817663614266234600099,\ 10995679050515117110960)
\]
and write \((j,n)=(j_*+Jr,n_*+Ss)\). In the marked coefficient lattice \(K=\mathbb Z^2\), the two first reads are
\[
a=101r+197s,\qquad b=160r+112s\pmod p.
\]
The determinant is \(90\bmod p\). The normalized first read is \(Q/p\equiv75a\bmod p\), and \(b=0\) retains label \(671\) at \(q\).

The doubly frozen archive is \(\Gamma_0=pqK\). Its two order-\(p\) Smith directions are both needed, so any full release has index divisible by \(p^2\). An extension of index prime to \(q\) lies in \(qK\). On the retained-label branch in \(qK\), the step units are \(p\)-torsion modulo \(q^2\) and reduce to the identity modulo \(q\). They are therefore the identity modulo \(q^2\), leaving \(Q/q\equiv2015\bmod q\). Thus the index must also be divisible by \(q\).

One lattice attaining the lower bound is
\[
\boxed{E=qK+\mathbb Z(1,150)
       =\langle(1,150),(0,q)\rangle.}
\]
It has index \(q\) in \(K\), hence index \(p^2q\) over \(\Gamma_0\). Relative to the **unrefined** two-arm archive \(\langle(pq,0),(0,q)\rangle\), the minimum index is \(pq\), since that archive already frees one \(p\)-direction. Relative to the earlier two-direction extension \(qK\), the additional index is \(q\).

### Exact reachability and its boundary

On \(b=0\), the actual next digit throughout \(K\) is
\[
\frac Qq\equiv2015+p^{-1}(2822r+3950s)\pmod q.
\]
To see this, choose a representative in \(qK\) with the same first two digits. Its retained-label \(q^2\) read is the anchor read. The difference is \(p(x,y)\), and the two principal step units in these coordinates add \(2822x+3950y\bmod q\).

In \(E\), the shift \(p(1,150)\) leaves both first digits fixed and adds \(3191\bmod q\) to the next read. It even preserves the chosen representative’s full \(p^3\) residue, since \(13+49\cdot150\equiv0\bmod p\). Thus any target \((a,0)\) and any \(Q/q\bmod q\) are attainable. Among index-minimal extensions, the exact criterion is that their line modulo \(q\) have nonzero image under \(2822r+3950s\).

If \(b\ne0\), the label changes within its fixed class modulo \(32\). Label \(671\) is the unique root there, so \(v_q(Q)=0\) and no \(q^2\) lift is possible. If \(a\ne0\), a \(q^2\) lift is still reachable on \(b=0\), but \(v_p(Q)=1\) gives the original norm veto. These are separate obstructions.

Let \(k=3976p\), so \(2015+3191\cdot3976\equiv0\bmod q\). The named controls are:

| Control | Coefficient shift \((r,s)\) | \((a,b)\) | Exact result |
|---|---|---|---|
| Frozen-label lift | \((k,150k)\) | \((0,0)\) | \(Q\equiv190p^2\bmod p^3\), \(Q\equiv4648q^2\bmod q^3\) |
| First-read toggle | \((k,150k)+q(127,46)\) | \((1,0)\) | \(v_p(Q)=1\), \(Q\equiv1251q^2\bmod q^3\) |
| Lost-label control | \((k,150k)+q(84,63)\) | \((0,1)\) | label \(2463\), \(Q\equiv4126\bmod q\) |

All shifts use the original \(J,S\) marks. The replay checks their exact preservation conditions and the controls without a scan.

The replay passed. The frozen-label control passes the retained local panel and both valuation gates. A rational norm or integer square certificate remains a separate condition.

Run `python3 -B verify.py`. Antecedents: [#2903](https://github.com/Samsen879/a303656/pull/2903) and [#2910](https://github.com/Samsen879/a303656/pull/2910).
