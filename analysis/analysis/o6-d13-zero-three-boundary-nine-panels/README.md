**The \(v_3(a)=0\) boundary gave two new literal controls and no six-row witness in nine complete exchange panels.** I kept \(d\) fixed and tested both dyadic valuations and both placements of \(73\), with \(956353\mid a\) and \(5301533\mid b\). These panels are disjoint from the previous \(v_3(a)=22610\) search.

The larger positive control, tag **`1878567579`**, passes the four exact rows \(73,1181,29,53\). Tag **`1673559387`** transfers \(73\) into \(a\) and passes the three exact rows \(73,29,53\). Both use the original \(3-2i\) orientation and pass both integer Gaussian norm identities, ordinary height, both heads, and all 42 inert conditions. Both split the old whole atom \(\Phi_{323}(3)\), with \(\gcd(a,\Phi_{323}(3))=\Phi_{323}(3)/647\).

### Complete panels

Let \(a_0,b_0\) denote the preceding five-row anchor and its complement. For \(\nu_2(a)=j\in\{1,3\}\), use the reference
\[
A_j=\frac{13b_0}{2^{3-j}},\qquad a=A_j\,\frac{u}{v},\qquad \gcd(u,v)=1.
\]
The ceilings below are on this reduced denominator \(v\). The first eight panels require the previous five exact rows plus the named additional row. The last panel requires both \(1181\) and \(5301533\), with \(5501\) omitted.

| Row sought | \(j\) | Placement of \(73\) | Denominator ceiling | Reduced CRT joins |
|---|---:|---|---:|---:|
| \(1181\) | 1 | \(b\) | 1,403,021,706,942 | 1,144,953 |
| \(1181\) | 3 | \(b\) | 2,806,043,413,558 | 1,127,940 |
| \(1181\) | 1 | \(a\) | 11,987,422,718,890 | 1,153,032 |
| \(1181\) | 3 | \(a\) | 23,974,845,434,974 | 1,152,882 |
| \(5301533\) | 1 | \(b\) | 188,005,334,280,332 | 2,309,819 |
| \(5301533\) | 3 | \(b\) | 376,010,668,516,660 | 2,303,170 |
| \(5301533\) | 1 | \(a\) | 1,606,318,280,230,840 | 2,309,317 |
| \(5301533\) | 3 | \(a\) | 3,212,636,560,085,708 | 2,308,484 |
| Both, omitting \(5501\) | 3 | \(a\) | 1,488,557,871,744,256 | 2,308,957 |

**Zero joined denominators divide \(A_j\) in every panel.** The joins impose exact Gaussian integrality, both heads, necessary height, the exact \(29^2\) row, and the other required rows modulo their primes. The divisor test is empty before the remaining prime-square and inert gates can remove anything. Other placements of \(956353,5301533\), larger denominators, and different required row sets remain open.

### Orientation and completeness

Set \(g=73\) when \(73\) moves into \(a\), and \(g=1\) otherwise. Write \(u=gx,\ v=t\) and let \(a_{\rm ref}=gA_j,\ b_{\rm ref}=A/a_{\rm ref}\). The exact coordinate condition is
\[
x/t\equiv b_{\rm ref}(8e)^{-1}\pmod {13}.
\]
In the order \((j,g)=(1,1),(3,1),(1,73),(3,73)\), the required residues are **\(9,12,6,8\)**. Thus the transfer of \(73\) requires a *nonsquare* normalized ratio modulo 13. This prunes any factor-exchange family whose normalized factors all have square residues there. The full residue is still essential: negating it switches the Gaussian orientation, and \(-1\) is a square modulo 13.

There is also an exact fixed-\(d\) rigidity statement. Put \(w=a/13\), \(A'=A/13\), and \(R=169d^2+e^2\). In the original orientation \(w\equiv10\bmod13\), and
\[
26\bigl(U(w)-U(w')\bigr)
=(w-w')(w+w')\left(13^4-\frac{A'^2}{w^2w'^2}\right).
\]
The last two factors are 13-adic units. Consequently \(v_{13}(U(w)-U(w'))=v_{13}(w-w')-1\). For each \(k\), a prescribed trace modulo \(13^k\) selects exactly one \(w\bmod13^{k+1}\) in the orientation class. In particular, a literal trace at this fixed \(d\) cannot be preserved by changing the boundary phase.

For each joined residue \(x/t=c\bmod M\), the prior lattice enumerator covers every primitive point of \(x\equiv ct\bmod M\) in the outward height interval \(L/A_j\le gx/t\le H/A_j\), with \(1\le t\le D_{\max}\). Here the lattice uses center zero. The bound \(D_{\max}\) is computed from the width of that interval. The final batch gcd is exact: \(t\mid A_j\) iff \(t\mid\gcd(A_j,\prod t_i)\) within its batch.


### Replay

Use the check commands and SHA-256 receipts in `REPLAY.txt`. The profiles are verified separately by `zero13-controls.py`. All nine counts and exact digests were independently reproduced; these are bounded searches, not a D=13-wide impossibility result.
