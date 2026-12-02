**The entire opposite-assignment family \(k=41^a67362697^b\), \(a,b\ge1\), is excluded on the literal N3 bridge.** The certificate is periodic in both exponents and uses no height bound. Together with the previously verified same-side and single-prime exclusions, this rules out every multiplier supported on \(\{41,67362697\}\). **Literal \(C\) remains UNKNOWN.**

### Periodic obstruction

Set \(p=41,\ q=67362697\) and orient the coprime factors so that
\[
X=W-U=d p^a,\qquad Y=W+U=e q^b,\qquad de=r.
\]
Here \(p\mid d\) and \(q\mid e\). This preserves the full prime-power assignment, including the copies of \(p,q\) already in \(r\). The other requirement is the exact square equation
\[
4V^2=4n p^a q^b-(d p^a-e q^b)^2.
\]

The local conditions already proved give \(a+b\) odd and \(X\equiv Y\bmod112\). Since both bases are \(9\bmod16\) and \(r\equiv1\bmod16\), these force \(d^2\equiv9\bmod16\). Exactly eight of the oriented divisors remain.

For each screening modulus \(m\), the replay verifies \(p^M\equiv q^M\equiv1\bmod m\) for the applicable period \(M\). It then requires the right-hand side of the square equation to lie in \(\{4v^2\bmod m\}\). Every positive exponent, including a positive multiple of \(M\), is represented in the finite residue grid.

| Exponent period | Surviving pairs, summed over all eight divisors |
|---:|---:|
| 2520 | 76 |
| 5040 | 6 |
| 15120 | 0 |

At period 5040, only two divisors remain, with three exponent pairs each. Lifting each pair to period 15120 gives 54 classes. The single modulus **109** rejects all 54. This is an integer obstruction to the specified orientation family. It uses neither a numerical search for near-squares nor any assumption about the unknown inert divisors of \(C\).



Run `python3 verify.py` for the standalone exact arithmetic replay.
