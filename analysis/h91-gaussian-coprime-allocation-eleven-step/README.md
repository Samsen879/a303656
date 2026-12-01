# Coprime Gaussian allocation and an eleven-step overlap reduction

**On the frozen H91 orbit, eleven successive Pell basis changes put any proposed Gaussian representation through eleven pairwise coprime overlap tests.** If the trace parameter has at most ten eligible prime divisors, one of those changes gives coprime row norms while preserving the exact Gaussian coordinates. For arbitrary overlap, there is an exact reduction to coprime Gaussian ideals. I replayed the pinned nine positive identities, all 47 negatives, and the literal \(e=73\) gate. No tenth protected integer witness was found.

### Coprime Gaussian reconstruction

Write \(Z=Z_{E+St}\), \(C=50Z^2+9\), and \(W=100Z^4+36Z^2+5\), so \(25W=C^2+44\). The audited determinant criterion in #1911 gives the following equivalent test for the frozen even \(Z\). Find Gaussian integers \(r,w\) with
\[
D=N(r),\quad H=N(w),\quad \bar r w=j+i,\qquad
11D-H=C,\quad D\equiv2\pmod5,\quad j\equiv0\pmod5 .
\]
The recovered Gaussian integer is \(\pi=(11r^2-w^2)/5\). Its norm is \(W\), and \((2+i)\pi\) gives the original \(+25\) coordinates. [Audited determinant criterion](https://github.com/Samsen879/a303656/pull/1911)

The overlap \(g=\gcd(D,H)=\gcd(D,C)\) can be removed exactly from the ideal allocation, even when \(g>1\). Put \(A=1-ij\) and take \(G=\gcd_{\mathbb Z[i]}(g,A)\). Every prime \(p\mid g\) is odd and split, since \(C\) is odd and \(j^2\equiv-1\pmod p\). Moreover, \(A\) and \(\bar A\) have no common odd prime ideal because they sum to \(2\). Thus every odd prime power of \(N(A)=DH\) lies entirely in one orientation. It follows that \(N(G)=g\) and \(G^2\mid A\).

This gives an exact parameterization. Choose \(g\mid C\) and \(j\equiv0\pmod5\) with \(g^2\mid j^2+1\). Factor \(A/G^2=\delta\zeta\) with **coprime rational norms** \(d=N(\delta)\), \(h=N(\zeta)\), subject to
\[
11d-h=C/g,\qquad gd\equiv2\pmod5.
\]
For such data, \(r=\overline{G\delta}\) and \(w=iG\zeta\) reconstruct the determinant-one rows and the original coordinates. Conversely, every determinant certificate gives such a factorization by stripping \(G\) from both factors of \(A=\bar r w/i\). The coprime-norm requirement allocates a whole rational prime power to one factor, including at \(2\). This reduction applies to every frozen phase.

### Eleven-step overlap bound

The change of rows
\[
(r,w)\longmapsto(10r+3w,\ 33r+10w)
\]
preserves \(11r^2-w^2\) exactly, so it preserves the signed \(\pi\) itself. Its determinant is one. It preserves the residue condition \(w\equiv3ir\pmod5\), which is equivalent to the two congruences above on determinant-one rows.

An overlap prime must lie in
\[
\mathcal P(C)=\{p\mid C:p\equiv1\pmod8,\ (11/p)=1\}.
\]
Indeed, \((-1/p)=1\) comes from \(DH-j^2=1\), and \(C=9+2(5Z)^2\) gives \((-2/p)=1\). The primary Pell equation gives \(5C=X^2+44\), hence \((-11/p)=1\). Here \(5\nmid C\), \(11\nmid C\) on the frozen orbit, and \(p=3\) already fails \((-1/p)=1\).

For \(p\in\mathcal P(C)\) choose \(a^2=11\bmod p\) and set \(\alpha=j+aD\), \(u=(10+3a)^4\). On \(C\equiv0\pmod p\) the row change sends \(\alpha\) to \((10+3a)^2\alpha\), and \((j+aD)(j-aD)=-1\). Thus at step \(k\)
\[
p\mid D_k\quad\Longleftrightarrow\quad u^k=-\alpha^{-2}\pmod p .
\]
Each prime forbids either zero or one class modulo \(d_p=\operatorname{ord}_p(u)\). This gives an exact CRT test for this basis orbit. In particular, \(\sum_{p\in\mathcal P(C)}1/d_p<1\) suffices to clear all overlap, with no independence assumption.

**Every eligible prime dividing an actual frozen \(C\) has \(d_p\ge11\).** To verify this, \(u+u^{-1}=158402\bmod p\). The trace polynomials for primitive orders \(1,\ldots,10\) leave only the eight eligible primes below. For each I checked the entire frozen orbit modulo \(p\), and \(C\) never vanishes.

| \(d_p\) | Eligible prime | Frozen period |
|---:|---:|---:|
| 4 | 79201 | 1 |
| 5 | 31601 | 1 |
| 6 | 97 | 7 |
| 7 | 449, 7561, 140057 | 1 each |
| 9 | 577, 2953 | 17, 1 |

Consequently, the eleven integers \(\gcd(D_k,C)\) for \(0\le k\le10\) are pairwise coprime. If all eleven exceed one, they certify at least eleven distinct eligible prime divisors of \(C\), without factoring \(C\). If \(C\) has at most \(m\le10\) eligible primes, one of \(0\le k\le m\) clears the overlap. The changed basis can lie outside #1911’s original bounded search interval for \(D\).

### Exact controls and replay

- **Overlap and recovery control.** At the auxiliary \(Z=606\), the determinant certificate \((D,H,j)=(2995457,14588218,6610475)\) has overlap \(97\). Gaussian gcd reconstruction, followed by one basis change, gives overlap \(1\) and keeps \(\pi=(-2914375,-2234426)\) exactly. The original \(+25\) pair is \((-3594324,-7383227)\). This is an auxiliary integer positive.
- **Literal frozen negative control.** At \(t=205\), \(W(Z_{E+205S})\equiv276\cdot1439\bmod1439^2\). The inert prime \(1439\) has valuation one, so neither ideal parameterization can produce a pair at that phase.


Run `python3 -I -B verify.py` to reproduce the exact arithmetic with pinned literal Pell constants (protected source SHA-256 `5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70`). This standalone replay uses its own modular Pell operations and does not execute the archived source. The criterion strips the necessarily common factor from both Gaussian integers, then asks for allocation of whole rational prime powers. It preserves the signed recovered Gaussian integer; an auxiliary positive is only a control. No new protected H91 witness is claimed.
