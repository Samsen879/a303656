**Splitting the held factor \(\Phi_{57}(3)=229\cdot453762754059541\) adds \(412{,}316{,}860{,}416\) genuine minus-divisor allocations to the fixed \(D=13\) stock. None gives six rows.** The two new branches are disjoint from the old stock and from each other. They put exactly one of the two coprime factors into \(a\), whereas the old stock put the whole factor into \(a\) or left it in \(b\).

The plus divisor \(d\) and the \(v_3(a)=0\) branch stayed fixed. I checked all eight placements of \(956353,5301533,73\) for each new branch. The common large-row CRT join had **zero hits in every panel, even without a height cut**. The two single-large joins covered the remaining six-row patterns. Their ordinary-height candidates were reconstructed in the original \(3-2i\) orientation and checked against both heads, the Gaussian identities, all seven exact rows and all 42 inert conditions.

| Factor put into \(a\) | Height and base hits \(P/Q\) | After both heads and orientation \(P/Q\) | Exact large row and all inert \(P/Q\) | Most exact rows among those points |
|---|---:|---:|---:|---:|
| \(229\) | \(1588/290\) | \(40/11\) | \(20/5\) | 3 |
| \(453762754059541\) | \(1481/280\) | \(26/6\) | \(12/2\) | 2 |

Here \(P=956353\) and \(Q=5301533\). The three-row point has \(U\bmod 2^{32}=4134023259\) and exact rows \(29,53,P\). The count covers this specific internal split. Further splits of the cofactor and unrestricted minus divisors remain open.

### Exact transfer between the two split branches

Write \(f=229,\ g=453762754059541\), and fix a marker panel with fixed factor \(K_0\) and \(T_0=A/K_0\). In branch \(s\in\{f,g\}\), put \(a=K_0sr\). At either large prime \(p\), the allowed base residues of \(r\) are the old \(K_0,T_0\) menu multiplied by \(s^{-1}\). This holds in both placements, since the active term of \(26U-R\) is either \((13K_0sr)^2\) or \((T_0/(sr))^2\).

For a move \(r_f\mapsto r_g=u r_f\) in the same panel, preserving the original orientation forces \(u\equiv2\bmod13\). For both endpoints to pass the \(Q\) base row, the possible values of \(u\bmod Q\), as the first allowed unit varies, are exactly
\[
224040,\ 1070536,\ 2050558,\ 3250975,\ 4230997,\ 5077493.
\]
Indeed, let \(H_Q\) be the four roots of the two allowed values \(26-R,-26-R\bmod Q\). The quotient menu is \((f/g)(H_Q/H_Q)\) in either placement. All four roots have the same quadratic character. Since \(f/g\) is nonsquare at \(Q\), every allowed \(u\) is nonsquare. In particular, keeping the remaining factor product \(r\) fixed cannot transport the \(Q\) row.

For a **fixed first reading** and a compatible base multiplier, the second digit excludes exactly four values. The derivative of \(U^2\) with respect to \(u\) modulo \(Q\) is \(\pm4Uh^2/(26u)\), where \(h\) is the active unit. This is a unit, and the four designated row readings are distinct modulo \(Q^2\).

There is a literal control on both sides of this transfer in marker panel `100`, with the indices ordered \(P,Q,73\).

| Factor in \(a\) | \(U\bmod 2^{32}\) | Exact rows | \(U\bmod Q^2\) | Opposite reading \(U^2\bmod P\) |
|---|---:|---|---:|---:|
| \(f\) | 1466638619 | \(Q\) | 10598162081974 | 134902 |
| \(g\) | 3264871515 | \(29,Q\) | 14866606552396 | 215182 |

Both controls pass ordinary height and all 42 inert conditions. Their actual ratio is \(u=5077493+2964478Q\bmod Q^2\). The original \(Q^2\) reading excludes digits \(568403,1678855,2755497,5083945\) on that base branch. The actual digit passes.


Run `python3 -I -B split57.py stock13.py`. Root verified all sixteen exact branches and the three literal controls. This exhausts six-of-seven only on the fixed internal split stock defined here; it does not decide all original D=13.
