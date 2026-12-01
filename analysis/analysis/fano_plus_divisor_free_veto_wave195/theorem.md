**The accepted minus divisor blocks both missing Fano rows for every actual plus divisor.** This extends to a complete ordinary-height exclusion for the family \(a=3^k a_0\), \(0\le k\le22610\), with \(d\) allowed to be **any** positive divisor of the literal \(S\). Here \(a_0\) is the accepted minus divisor. The five-row target \(U\equiv174009051\pmod{2^{32}}\) still passes its exact height, both integer norm identities, all five physical rows, and the six inert tests. No sixth row was found.

### Exact test with the plus divisor free

In the \(D=13\) rectangle, put \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), and \(S=(B+C)/2\). For \(a\mid A\), \(d\mid S\), write
\[
\ell=169a^2+(A/a)^2,\qquad 26U=\ell+169d^2+(S/d)^2.
\]
At a row prime \(p\) where \(S\) is a unit, set \(x=13d\) and \(y=S/d\). The sign \(U=\sigma\bmod p\), \(\sigma\in\{1,-1\}\), is possible over unit residues \(d\bmod p\) exactly when **both**
\[
26\sigma-\ell+26S,\qquad 26\sigma-\ell-26S
\]
are squares, including zero. They must equal \((x+y)^2,(x-y)^2\). Conversely, take square roots \(r,s\) of the two values and use \(x=(r+s)/2,\ y=(r-s)/2\). Their product is \(13S\), so both are units and give a common \(d\).

At \(p=956353,5301533\), the literal \(S\equiv-1\), \(v_p(A)=1\), and \(-1\) is a square. Thus \(\ell\) is always a nonzero square and the two signs reduce to the separate tests \(\chi_p(52-\ell)\ge0\) and \(\chi_p(-52-\ell)\ge0\). At \(a=a_0\), the values of \(\ell\) are **646370** and **1008922**, respectively. Both characters are \(-1\) in each row.

For ordinary height, \(B<U\le V=\lfloor\sqrt{2B^2+25}\rfloor\) forces
\[
\left\lceil\frac{A}{\lfloor\sqrt{26V}\rfloor}\right\rceil\le a\le
\left\lfloor\sqrt{2V/13}\right\rfloor.
\]
The literal inequalities leave only \(k=0,1\) for \(a=3^k a_0\). At \(k=1\), the same two-square test eliminates the accepted row \(73\) for every \(d\). The distinction matters. At this \(k\), the unit \(d\equiv2465790\bmod5301533^2\) gives a full physical read at \(5301533\) with \(U\equiv4375037092919\bmod5301533^2\). This is a modular positive control. The accepted-row veto still applies, and the control provides no integer target.

### Exact coverage across the refined minus factors

I counted the same obstruction over the full gcd-refined minus catalogue in the replay. Each coprime block can move to any exponent in its available range, \(13\) remains in \(a\) as required by coordinate integrality, and all \(22611\) depths of 3 are included. The counts cover actual divisors \(a\) in this catalogue before the real-height filter. Each row count is a separate exclusion for **every** plus divisor.

| Missing row | Allocation | Minus divisors excluding both signs |
|---|---|---:|
| 956353 | \(p\nmid a\) | 400710115049292157987162858 |
| 956353 | \(p\mid a\) | 400710115049755329099592252 |
| 5301533 | \(p\nmid a\) | 400601760724934153104011895 |
| 5301533 | \(p\mid a\) | 400601760725537052456658627 |

Each allocation has \(1601661428162483218903203840\) divisors. The counts use cyclic convolution in the group of nonzero squares. A block \(q^e\) contributes shifts \(0,\log(q^2),\ldots,e\log(q^2)\). The powers of 3 contribute one cyclic interval of length \(22611\) along the \(\log 9\) step. This is linear in the group size per block exponent, with one final sliding sum. Over the **same** \(22611\) divisors \(3^ka_0\), the coupled counts are \(9100,2800,8190,2521\) for neither row blocked, only \(956353\), only \(5301533\), and both. No joint count is inferred from the two large marginal tables.

The physical lift also has an exact boundary. If both squares in the sign test are nonzero, the derivative with respect to \(d\) is a unit. Each of the four hit labels forbids at most one next digit, so a physical unit lift exists. At \(956353\) this covers every allowed sign. At \(5301533\), the only exceptions are \(\ell\equiv52\sigma\pmod p\). There the opposite sign is impossible and \(x\equiv\sigma y\), so \(x^2+y^2\equiv26\sigma S\pmod{p^2}\) for every lift. The replay checks the four forbidden \(\ell\)-digits for each sign directly. A physical unit lift always refers to residues of \(d\). Global existence still requires \(d\mid S\).

### Standalone replay

Save as `plus.cpp` and `replay.py`. Run `g++ -O3 -std=c++17 plus.cpp -o plus` and `python3 replay.py ./plus`.

Root replay passed; independent audit pending.
