# A303656 theorem index · Wave 41

Baseline [#787 at 48c369357876](https://github.com/Samsen879/a303656/tree/48c3693578766af15d75e18408e24916dbb3b71f). [PR metadata](pr-metadata.json) pins the draft heads and shows the selected divergent Git comparisons. [Source map](source-map.json) and [scope](scope.json) distinguish fixed inputs and mathematical dependencies.

## #1118 · One complete key and two selected ancestors at \(11^{15}\)

The original gauge is index 14, \(j=9\), twist 1, \(x_0=1\), \(\alpha=(1,47,9,0)\), labels \((1740,1722,1688,1362)\), and \(p=11\). Counts concern residues of all 33 original equations in this gauge.

| Physical key and chart set | Charts | \(p^{15}\) subblocks | Passing subblocks | Original-coordinate roots |
|---|---:|---:|---:|---:|
| \(K_5(8)=(8,10,3,0,5)\), #934 | 4 | 484 | 0 | 0 |
| \(K_5(8)\), #951 complement in #928 | 196 | 23,716 | 0 | 0 |
| \(K_5(8)\), ancestor \((0,44)\) | 11 | 14,641 | 2,541 | \(21\cdot11^{38}\) |
| \(K_5(5)=(5,2,4,9,5)\), ordinary ancestor \((40,25)\) | 11 | 1,331 | 0 | 0 |
| \(K_5(5)\), exceptional ancestor \((33,9)\) | 11 | 14,641 | 2,541 | \(21\cdot11^{38}\) |

Both new coefficient replays completed and matched the full frozen logs byte for byte. K5(8) took 335.976 s and K5(5) took 433.076 s. The independent original-row evaluator checked 22 and 33 points, respectively.

The checker independently reconstructs the partition from old chart fingerprints. #951's table contains all 200 #928 keys with the #934 four overlaid. Each of these four carries the same nonzero digit as #934. Removing them leaves 196 charts and 23,716 new vetoes. The other 11 chart addresses are \(u_s=((9s^2+4s+2)\bmod11,s,0,\ldots,0)\), compatible with #937's eleven deeper charts. Thus \(K_5(8)\) is complete at \(p^{15}\), with **\(21\cdot11^{38}=78549121234024379167245989812631018990301\)**. The \(K_5(5)\) count covers only the 22 named charts, with 189 other charts outside the certificate. Wave 40's all-key total remains \(31\cdot11^{37}\) at \(p^{14}\). [#1118](https://github.com/Samsen879/a303656/pull/1118) · [#928](https://github.com/Samsen879/a303656/pull/928) · [#934](https://github.com/Samsen879/a303656/pull/934) · [#951](https://github.com/Samsen879/a303656/pull/951) · [#937](https://github.com/Samsen879/a303656/pull/937)

**Coefficient contract.** Keep the integer representatives and read \(Q=F_{\rm tail}/p^4\) modulo \(p^{11}\). Extend the actual \(p^{14}\) affine block by four next digits and make the \(p^7\) normal correction in \(U\). After restricting to the actual block, divide by \(p^{10}\) to obtain \(G\). Solve \(w\Pi=e_{29}\) for \(\Pi=D_{\rm left}B_{\rm left}\) in the six tail-row coordinates and check \(wG=F_{29}/p^{14}\bmod p\) coefficient by coefficient. A nonzero constant vetoes the whole block. The \((40,25)\) family has constant 2 in every subblock. In both exceptional families row 29 vanishes identically at this level, so the full projected gate must still be solved. Each passing subblock has \(11^{13}\) field solutions, with \(11^{23}\) original-coordinate lifts per field solution.

On the \(K_5(5)\) chart \(u=(6,0,\ldots,0)\), its actual labels \((a,b)=Wq\) give row 28 as \((5+a+4b)(5a+6b)\bmod11\), with transverse determinant 8. At \(q=(0,5,0,\ldots)\) and \(q=(12,12,6,0,\ldots)\), the pair of old \(K_5(8),s=0\) and actual values is respectively \((0,4)\) and \((5,0)\). These independently evaluated cases are a false acceptance and a false veto under label transfer. The three named original controls have zero-based digit sets \(\{(14,4),(28,1),(29,2)\}\), \(\varnothing\), and \(\{(14,6),(15,6),(28,1)\}\). The audit recomputes original rows and highest-digit directions with a separate rational evaluator.

## #1115 and #1121 · Reflection return and ring-class order

For a primitive integral three-square \(v\) with \(D=v\cdot v\equiv5\bmod12\), take either initial legal normal \(h=(1,\pm1,\pm1)\) and follow the non-backtracking integral reflection. Write \(t=2\sqrt{-D}\), \(\mathcal O=\mathbb Z[t]\), \(\mathfrak p=(3,1+t)\). Return at positive length \(L\) is equivalent to \([\mathfrak p]^L=1\) in \(\operatorname{Pic}(\mathcal O)\), with discriminant \(-16D\). This includes nonsquarefree \(D\), distinct primitive witnesses and both initial directions. The split primes over 3 are invertible since 3 is prime to the order discriminant. [#1115](https://github.com/Samsen879/a303656/pull/1115) · [#1121](https://github.com/Samsen879/a303656/pull/1121)

The forward quaternion word has norm \(3^L\), commutes with \(v\), and equals \(a+bv\) with integers \(a,b\), \(4\mid b\), \(3\nmid ab\). The distinct rank-one lines of the four normals modulo 3 keep the non-backtracking product nonzero. The element \(a+(b/2)t\) generates a pure prime power over 3. Conversely the generator of a principal prime power gives an integral quaternion \(a+2cv\). Its successive right kernels choose the normal word, and the cyclic movement of each normal verifies the actual integral reflection step because \(3\nmid2c\). Conjugation exchanges the two starting directions.

For \(L=2k\), the positive coprime \(A_\pm=(3^k\pm a)/2\) have product \(D(b/2)^2\). Saturated gcds against \(D\) give disjoint blocks \(U_\pm\) with \(U_-U_+=D\) and \(U_\pm\equiv3^k\bmod4\). A qualifying \(L\equiv2\bmod4\) is a one-way negative two-square certificate. A qualifying norm equation can supply the certificate directly. A return \(L\equiv0\bmod4\) leaves the norm status open, as witnessed by \(161\) with first return 16 and \(v_7(161)=1\). The same-scale matched-prefix examples share 80 labels and have opposite norm statuses. The full 528- and 530-step controls are at other values.

The complete pinned baby-step/giant-step rerun reproduced the strict literal bound **\(L>2^{35}=34,359,738,368\)**. It compares \(g^j\) and \(g^{im}\) for \(g=[\mathfrak p]^2,\ m=2^{17},\ 0\le j<m,\ 1\le i\le m\). Every \(1\le e\le m^2\) is \(im-j\), including the endpoint. The scan uses \(2m-1=262,143\) advancing compositions and a setup square. The separate lattice implementation computes each index from all \(2\times2\) minors, compares five class orders to walks from both initial normals, and factors the quaternion products back into the words. It recovers 10, 16, 48, 24, 24 for the \(737,161,593,425,425\) witnesses. The literal return parity, a verified annihilator and the two-square status of \(C\) remain open.

## #1126 · Conductor kernel

The kernel from \(\operatorname{Pic}(\mathbb Z[2\sqrt{-D}])\) to \(\operatorname{Pic}(\mathbb Z[\sqrt{-D}])\) has the two mod-2 unit markers \(1,\sqrt{-D}\) for \(D\equiv17\bmod24\). The independent lattice calculation verifies \(S^2=T\ne1,\ T^2=1\) for literal \(C\), where \(S=[(8,-4,(C+1)/2)]\) and \(T=[(4,0,C)]\). The bounded controls give both six-stage order towers, and the pinned replay gives both same-bit fourth-power outcomes. To read the target order's \(2\)-part, the certificate still requires a verified lower-order annihilator \(M\) or a relation from the target class to \(S\). With \(g_1^M=T\) the valuation is \(v_2(M)+1\). With \(g_1^M=1\) one can strip the two-part of \(M\) and square to the identity. The fourth-power test concerns \(T\); literal \(C\) remains UNKNOWN. [#1126](https://github.com/Samsen879/a303656/pull/1126)

## Reproduction

From this directory run:

    python3 -I -S -B check.py

[Replay receipts](receipts/runs.json) give commands, hashes, elapsed times and exit status. The extinct predecessors' dense generators are inherited. The [manifest](manifest.json) covers the staged inputs and outputs.

#367 retains \(224885250841757/10^{18}\), with \(227577731963248/10^{18}\) for fixed mod 216. #356 retains \(348499/348511\), \(4788/4788\), finite joint \(5/29\) and its admissible wings. #693 retains the fixed extinction of 19,487,171 index-76 mod-121 parents at level 11, with prior #345 replay provenance. #765–774 retain their ten individual scopes, including #771's distinct index-12 gauge.

The publication includes the portable C source, not the runner's prebuilt binary. If a full native generator needs it, run `cc -O3 -fPIC -shared inputs/771/base205/native.c -o inputs/771/base205/native.so` from this directory.
