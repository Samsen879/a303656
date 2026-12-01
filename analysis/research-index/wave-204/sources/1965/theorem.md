**Every viable degree-seven twist must draw an odd-valuation prime from a specific 9,887-bit support integer.** The much larger projected resultant alone allows extra primes. I also excluded the explicit 61-bit twist \(1407287777401924717\) from the **joint binomial chart**, even though its genus-two curve has a \(\mathbb Q_{43}\)-point. The original \(T\) remains **UNKNOWN**.

### A smaller support for the nonsquares modulo \(7\)

Use the original notation
\[
R(k)=\operatorname{Res}_X(X^7-k,J(X-t)),\qquad
\Delta_R=\left|\operatorname{Res}_k(R,(t^7-k)M)\right|.
\]
Let \(\delta\) be the squarefree part of the homogenized sextic norm factor. Define
\[
\Omega=|\operatorname{Res}_X(G(X),J(X-t))|,\qquad
S=J(0)\cdot75\cdot39\cdot\Omega .
\]
The constants are the literal gcds \(\gcd(J(-t),tA)=75\) and \(\gcd(A,R(1))=39\). The replay checks that \(\Omega\mid\Delta_R\) and that \(S\) has 9,887 bits.

Every prime \(p\mid\delta\) with \((p/7)=-1\) divides \(S\). Such a prime cannot divide the denominator of \(k\), since there the other two homogeneous norm factors are units. If \(k\equiv0\bmod p\), odd valuation of \(R\) must be shared with another factor, forcing \(p\mid\gcd(J(-t),tA)\). On a unit phase \(X^7-k\) has one rational local root and all its other factors have even residue degree. The latter contribute even norm valuations. Thus odd valuation of \(R\) requires \(J(X-t)\) to vanish at the unique linear residue root. A collision with \(t^7-k\) forces \(p\mid J(0)\). A collision with \(M\), when \(A\) is a unit, forces the same root to annihilate \(G\): the equations \(X^7=k\) and \(A+k^2(k-1)X^6=0\) determine \(X\) in the residue field. Hence \(p\mid\Omega\). When \(p\mid A\), the unit collision forces \(k\equiv1\) and \(p\mid\gcd(A,R(1))\). [Local fields and unramified extensions](https://math.mit.edu/classes/18.785/2025/lectures.html)

The earlier all-depth test excludes \(k\equiv2\bmod7\). The residues \(0,5,6\) give nonsquare ordinates in at least one odd-residue-degree factor, and a denominator at \(7\) is already excluded. On the remaining residues \(1,3,4\), the values of \(R(k)\bmod7\) are \(6,5,5\). Thus **\((\delta/7)=-1\)**. In particular an eligible twist must contain an odd number of the above primes from \(S\). This rules out twists supported entirely on projected-only primes outside \(S\), without factoring the 70,410-bit resultant.

### Literal projected collision and aligned control

The squarefree integer
\[
\delta_*=13\cdot17\cdot43\cdot173\cdot2447\cdot8761\cdot39929
         =1407287777401924717
\]
divides \(\Delta_R\) and passes the sign tests \((-,+,+,-)\) at \(11,29,37,7\). Its prime \(43\) forces \(k\equiv37\bmod43\). The collision is genuinely projected: \(G\) vanishes at \(X=20\) and \(J(X-t)\) at \(X=12\), and both seventh powers are \(37\). But the same fiber contains \(X=3\), where \(H(3)\equiv33\bmod43\) is nonsquare. This rejects **every original ordinate with \(43\mid\delta\)**. The simple zero of \(R\) at \(37\bmod43\) lifts, so the genus-two twist itself does have a local point there with \(y=0\).

At \(173\), the control \(k=20902\) gives the opposite outcome. The aligned linear root lifts from \(136\), where both \(G\) and \(J(X-t)\) have valuation one and the normalized ordinate is square. The other degree-six factor has a nonzero square ordinate. Thus this is an actual local ordinate with \(v_{173}(R(k))=1\) at a prime with even cyclotomic residue degree. It supplies no rational witness.

### Compact inline replay

This imports the previous joint-isolation replay as `rank7_theta_binomial_joint.py`, which in turn uses the already handed-off curve coefficients. No resultant factorization is required.

Run `python3 -B projected_support.py`. Root exact controls passed after adding local resultant and curve value helpers alongside the exact pinned #1961 replay. Independent proof review pending. Does not resolve general twist or T.
