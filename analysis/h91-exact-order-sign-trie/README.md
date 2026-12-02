# Coupled exact-order/sign CRT trie

A trie of the declared order vectors gives an exact CRT state with **four node IDs, one per sign**. With \(J\) distinct exact alternatives, each layer has at most \((J+1)^4\) joint states. At the native H91 prime \(67763063787851521\), two intercepts give identical local order and sign marginals. One has no certificate, and the other has two.

### Exact certificate

Fix the assigned trace and original cap \(p^k\). Write \(x=H^a,\ y=H^b\), with \(H\) of order \(N\) and \(p\nmid N\). For sign \(s=(\epsilon,\eta)\), the word \(H^{-c}x^{\epsilon u}y^{\eta v}\), raised to \(hN/q\) for a primary divisor \(q\mid N\), has exact order
\[
\frac{q}{\gcd(q,h(\epsilon ua+\eta vb-c))}.
\]
The order holds through the cap because reduction is injective on prime-to-\(p\) torsion. Thus the exact order test also gives the corresponding cyclotomic vanishing through \(p^k\).

At primary coordinate \(i\), let \(E_i\) contain the pairs \((j,s)\) for which the read with sign \(s\) matches the projection of declared alternative \(j\). **A certificate exists iff \(\bigcap_i E_i\ne\varnothing\).** Four bitsets of alternative labels implement this by intersection and also handle alternatives with overlapping sets of permitted orders.

For exact alternatives, encode each as its vector of primary orders and build a trie. At each coordinate a sign observes one exact symbol, so it follows one edge or goes dead. Its node represents exactly the alternatives with the observed prefix. A live terminal node identifies the surviving alternative and its sign. With several fixed order tests, the symbol is their tuple and the same proof applies.

For CRT counting on a product of primary cell domains, tally each local four-sign observation with its multiplicity and propagate the joint state through all four edges together. CRT gives one global address per tuple of local cells, including when several signs accept it. With one declared alternative, each node ID reduces to alive or dead, recovering the ordinary 16-state mask fold. The separate finite control for this artifact is the two reduced-native intercepts below.

### Native counterexample

Use the fixed assigned roots and reduced folds from the previous replay. Put \(N=9\cdot29\cdot137\cdot293\cdot1187\). For \(u=v=1\), declare the two exact orders \(A=N/29\) and \(B=N/137\). The masks use bits \(1,2,4,8\) for \(++,+-,-+,--\).

| Intercept \(c\) | Masks for \(A,B\) at 29 | At 137 | At 9 | Surviving pairs |
|---:|:---:|:---:|:---:|:---|
| \(9665807472\) | \(1,14\) | \(14,1\) | \(9,9\) | None |
| \(7487244648\) | \(1,14\) | \(7,8\) | \(9,9\) | \((A,++),(B,--)\) |

At 293 and 1187 both masks are 15 in both cases. Only \(c\bmod137\) changes. At every coordinate the two cases have identical projections onto alternative labels and signs, so even keeping **both** marginals cannot distinguish them. At the failed intercept, \(++\) has exact order \(N/(29\cdot137)\), a proper divisor of both declared orders. Both plain power tests pass there, making the primitive-order guard essential.

The inline check uses the assigned residues modulo \(p^2\). The full replay derives them from the frozen \(E,S\), certifies the native orders, and checks that the original signed cap has valuation one.



Run `python3 -IB verify.py | diff -u ROOT_REPLAY.txt -`. The good and bad reduced-native cases retain the certified assigned residues from the earlier literal signmask result. This proof does not establish a full-top prime.
