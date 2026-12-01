**No primitive N3 bridge point has \(k=17^j\) for any \(j\ge1\). Nor can \(k\) be a power of any prime dividing the literal residual \(r\).** This is a finite integer obstruction for the joint signed bridge. It does not require factoring \(C\), which remains **UNKNOWN**.

### Exact reduction to a divisor and a square

Write \(L=n+r\). For \(k=\ell^j\), primitivity gives \(\ell\nmid U\). Thus all of \(\ell^j\) lies on one side of
\[
(W-U)(W+U)=rk.
\]
Choose the signs of \(W,U\) so that \(W>0\) and \(W+U\) contains \(k\). Then, for a positive divisor \(d\mid r\),
\[
W+U=dk,\qquad W-U=r/d,\qquad \ell\nmid r/d.
\]
The remaining equation is the exact square test
\[
V^2=nk-\left(\frac{dk-r/d}{2}\right)^2.
\]
Conversely, a nonnegative square in this test gives a primitive integer solution. A common prime of \(U,V,W\) would have its square divide \(k\), since \(\gcd(n,r)=1\). The only candidate is \(\ell\), which cannot divide \(W-U=r/d\).

Two restrictions make the test finite and small. Since \(W^2+V^2=Lk\), we have \(dk\le2\sqrt{Lk}\), hence \(k\le4L\). Also \(8\mid U\) and \(7\mid U\) by the exact valuations of \(nk\) at 2 and 7, so
\[
dk\equiv r/d\pmod{112}.
\]
The previously proved local tests at 2 and 7 require \(j\) odd and \(\ell\equiv17,33,41\pmod{56}\). This computation uses no additional exclusions at 3 or 5 and assumes nothing about the unknown inert divisors of \(C\).

### Literal certificate

I certified the complete factorization of the 206-bit residual:
\[
r=3\cdot37\cdot41\cdot1627\cdot67362697
  \cdot114399845016951322909879911366867541743002035181.
\]
Of these prime divisors, only \(41\) and \(67362697\) pass the base-prime congruence. The largest prime has a two-step Pocklington certificate included below.

| Base \(\ell\) | Largest odd \(j\) with \(\ell^j\le4L\) | Nonnegative radicands after orientation and mod-112 checks | Squares |
|---:|---:|---:|---:|
| 17 | 215 | 886 | 0 |
| 41 | 163 | 502 | 0 |
| 67362697 | 33 | 70 | 0 |

In particular, \(k=17\) has the previously verified primitive local points at 2 and 7 but no primitive integer bridge point. This comparison uses only those two verified places. It does not assert that \(k=17\) passes at every inert divisor of \(n\).

### Standalone replay

I ran the factor, primality and square checks with exact big-integer arithmetic. This standard-library Python replay gives the certificate.

Run `python3 -I -B verify.py` for the exact certificate and finite controls.
