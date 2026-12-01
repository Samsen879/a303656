**The split \(113352313846215770112583=919\cdot123343105382171675857\) changes the simultaneous \(P/Q\) join from zero hits to three.** All three pass both exact large-row tests modulo \(P^2,Q^2\), where \(P=956353\) and \(Q=5301533\). Exact reconstruction excludes each from the original integer problem. Each lies outside ordinary height, has denominator 13 in both Gaussian coordinates, and fails at least one inert condition.

I chose this split because the ratio of its factors has quadratic characters \((-1,+1)\) at \((P,Q)\), compared with \((-1,-1)\) for the \(\Phi_{57}\) split. The new atom is the Aurifeuillean factor
\[
\gcd\bigl(\Phi_{306}(3),\,3^{51}+1+3^{26}\bigr).
\]
The two partial placements give \(412{,}316{,}860{,}416\) distinct allocations across the 16 panels. They are disjoint from the old stock and from the partial \(\Phi_{57}\) placements.

### Marker separation

For a fixed factor \(K\) in \(a=Kr\), put \(b_p=v_p(K)\), \(\widehat K=K/p^{b_p}\), and \(A_p=A/p\). The two large primes have \(v_p(A)=1\). If \(H_p\) denotes the four roots of \(26-R,-26-R\bmod p\), the base menu for \(r\) is
\[
\widehat K^{-1}V_{p,b_p},\qquad
V_{p,0}=H_p/13,\qquad V_{p,1}=A_p/H_p.
\]
For a transfer \(r'\!=ur\) between any two marker panels, the exact local ratio test is therefore
\[
u\in \frac{\widehat K}{\widehat K'}\,V_{p,b'_p}/V_{p,b_p}\pmod p .
\]
The orientation adds \(u\equiv K/K'\bmod13\). These tests are sufficient for the existence of compatible **local residues** by CRT. A specified integer factor product still has to occur in the stock and satisfy the physical tests.

At \(u=1\), the exact menus at **each** of \(P,Q\) separate all 120 pairs of distinct panels in each split. At \(Q\), the quadratic character alone separates 64 of the 120 pairs for \(\Phi_{57}\) and zero pairs for the 919 split. For the latter split, switching the internal factor in a fixed marker panel gives the exact \(Q\)-ratio set
\[
\{517221,818148,1212693,4088840,4483385,4784312\}.
\]
Every member is square at \(Q\), yet \(1\) is absent. This is the concrete case where the exact marker test succeeds and its character reduction loses all separation.

### Original-coordinate replay

Panel digits are the placements of \(P,Q,73\) in \(a\). The required orientation is \(b\bmod13=3\). The head column gives the rational \(U\) residues modulo 64 and 3, which are defined here because its denominator is 13.

| Panel | Split factor in \(a\) | Exact height failure | \(b\bmod13\) | Head residues | Exact row residues \((U\bmod P^2,U\bmod Q^2)\) | Inert primes failing |
|---|---:|---|---:|---|---|---|
| `011` | 919 | \(a<L,\ U>V\) | 1 | \(59,2\) | \(157732256642,\ 16578063340055\) | 7, 31 |
| `101` | 919 | \(a<L,\ U>V\) | 2 | \(27,2\) | \(854729017515,\ 26315161035236\) | 7 |
| `111` | 123343105382171675857 | \(a>H,\ U>V\) | 7 | \(59,2\) | \(60050361222,\ 11837363611528\) | 23 |

The replay verifies the Gaussian identities exactly over \(\mathbb Q\) for all three, and checks all seven rows and all 42 inert tests. Their exact row set is \(\{P,Q\}\).

I also completed the single-large height joins, which cover the six-row patterns with just one large row. For the 919 branch, the \(P/Q\) joins had \(1610/310\) height-and-base hits, of which \(11/1\) passed the exact large row and all physical conditions. For its cofactor branch, the counts were \(1595/291\) and \(17/3\). The maximum among these physical points was two exact rows. Two literal controls in panel `010`, with tags \(U\bmod2^{32}=625170651\) and \(2847759899\), each pass exactly \(73,P\). Thus this particular split has **no six-row integer**. Other splits and unrestricted minus divisors remain open.


Run `python3 -I -B split306.py stock13.py`. Root verified all 16 panels, exact exclusions, two valid native controls and three nonphysical dual-large points. These are not six-row witnesses.
