A rank-one stride reduction can free **one new direction per digit prime**. Directions at distinct digit primes can be set independently by CRT. Reads driven by the same digit prime must pass a single joint rank test, even when they come from different physical primes.

### Module criterion

Let \(K\) be a verified lattice of shifts preserving the old marked panel and all exact digits that must stay fixed. Let \(\Gamma\subset K\) be the full-rank archived lattice. For each digit prime \(\ell\), suppose the next reads have affine increments \(L_\ell:K\to W_\ell\), where \(W_\ell\) is an \(\mathbb F_\ell\)-vector space. Form
\[
G=K/\Gamma,\qquad
\bar L_\ell:G\longrightarrow W_\ell/L_\ell(\Gamma).
\]
The quotient removes the directions that are already free on the archive.

Adding one shift \(v\in K\) has index \(\operatorname{ord}(v+\Gamma)\) over \(\Gamma\). It frees exactly the line spanned by \(\bar L_\ell(v+\Gamma)\) at each \(\ell\). For a prescribed nonzero new direction \(\delta_\ell\), the minimum index of a single extension freeing all the requested directions is
\[
\boxed{\prod_\ell \ell^{e_\ell}},\qquad
e_\ell=\min\{e:\delta_\ell\in\bar L_\ell(G[\ell^e])\}.
\]
An empty minimum means the direction is unavailable inside \(K\). In particular, a one-layer reduction at \(\ell\) must work on the **order-\(\ell\) torsion**, not just somewhere in \(G\).

To prove the index formula, decompose the new generator into its primary components. The \(\ell\)-read kills every component of coprime order. If its \(\ell\)-component has order \(\ell^a\), it can produce \(\delta_\ell\) only if the latter is in \(\bar L_\ell(G[\ell^a])\). Conversely, choose one component achieving each minimum and add them. Their orders are coprime, so the sum has the required product order. CRT lets one integer coefficient select the different digit values. Two independent directions in the **same** quotient \(W_\ell/L_\ell(\Gamma)\) cannot come from one generator.

### Native \(199,6367\) test

Put \(p=199,\ q=6367\). Use the literal anchor and coordinates \(j=j_*+pJr,\ n=n_*+pSs\) from the oblique-step construction. The old \(p^3\) read is fixed on
\[
H=\{13r+49s=0\bmod p\}
  =\langle v=(1,150),\,e=(0,p)\rangle.
\]
The corresponding archived lattice is \(\Gamma=qH\), and the marked fixed-offset panel is preserved throughout \(H\).

There are two next reads on \(H\): the increment of the **fourth \(p\)-digit**, after fixing \(Q\bmod p^3\), and the increment of \(Q/q\bmod q\). Their values on the basis are
\[
\begin{array}{c|rr}
 &v&e\\ \hline
L_p&49&49\\
L_q&3191&2909
\end{array}
\]
The \(p\)-read is affine at this depth because both step units are principal at depth two, so quadratic terms vanish modulo \(p^4\). On \(qH\), the fourth \(p\)-digit is already free, while the \(q\)-increment is zero. Adding \(v\) therefore frees the \(q^2\) lift **independently of the fourth \(p\)-digit**, at index \(q\). The kernel direction \((1,567897)\) preserves the old \(p^3\) read and gives the same index, but it leaves the \(q\)-read fixed. Exactly \(q\) of the \(q+1\) index-\(q\) directions work.

The two reads along \(kv\) are \(49k\bmod p\) and \(3191k\bmod q\). The following actual points both hit the \(q^2\) lift, with different fourth \(p\)-digits:

| \(k\), with \((r,s)=kv\) | \(Q\bmod p^4\) | \(Q\bmod q^3\) |
|---:|---:|---:|
| \(1245541\) | \(190p^2+90p^3\) | \(2927q^2\) |
| \(831686\) | \(190p^2+91p^3\) | \(5623q^2\) |

Two useful limits follow. If both next digits are initially frozen by refining the archive to \(pqH\), the same \(v\) frees both at the minimum index \(pq\). If the archive is instead \(q^2H\), the \(q\)-read kills all order-\(q\) classes in \(H/q^2H\), so freeing it requires index \(q^2\). Also, the earlier \(199\) first lift and the \(6367\) root label both read digits over \(\mathbb F_{199}\). Their two independent rows cannot be released together by one generator. The CRT argument applies to the later distinct-prime reads above.

The replay passed. For another marked prime, the required arithmetic input is its next-digit map **on the common old-mark stabilizer**, evaluated on the appropriate primary torsion. A nonzero slope on a larger lattice cannot substitute for that check.

Replay with `python3 -B verify.py`. The native marked-lattice antecedent is [#2903](https://github.com/Samsen879/a303656/pull/2903).
