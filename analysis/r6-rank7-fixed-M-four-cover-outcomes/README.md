# Same-M integer controls show the limit of rank-7 quadratic data

**The tested data admit all four outcomes for the two full-\(h=[C]\) cover pairs, even with the exact auxiliary \(M\) held fixed.** I constructed integer comparison controls with the same floor-square identity, coprimality, and quadratic square classes at every tested place. Two controls also have opposite two-square verdicts. This gives a precise limit to the local strategy. **Literal \(C\) remains UNKNOWN.**

For each control below, \(n=pq\) is a certified squarefree core. The replay constructs integers \(x,y\) and checks
\[
N=ny^2,\qquad PN=x^2+M,\qquad x=\lfloor\sqrt{PN}\rfloor,\qquad
\gcd(N,2PM)=1.
\]
Every \(N\) has the same square class as literal \(C\) at \(2,3,P,u,v,\ell,F,G\). Thus the exact \(M\)-allocation matrix and the whole-integer Jacobi data used in the previous argument agree. The individual prime tests give:

| Comparison core \(n\) | \(3P\) pair | \(uP\) pair | Two-square verdict for \(N\) |
|---|---|---|---|
| \(953\cdot1321\) | Pass | Pass | Yes |
| \(89\cdot8641\) | Fail | Pass | Yes |
| \(593\cdot1009\) | Pass | Fail | Yes |
| \(193\cdot2441\) | Fail | Fail | Yes |
| \(23\cdot151\) | Fail | Fail | No, \(v_{23}(N)\) is odd |

The positive verdicts have integer coordinates obtained by multiplying the displayed core coordinates in the replay by \(y\). The negative verdict uses the genuine inert prime 23 of that comparison integer. In particular, **failure of both cover pairs can coexist with an integer two-square representation** under the exact same \(M\)-identity.

The comparison integers have different heights from \(C\), and they do not satisfy its sparse exponent formula. The result rules out an implication using only the fixed-\(M\) identity and the tested quadratic data. I obtained no unitary part of literal \(C\).


Run `python3 -I -B verify.py` to reconstruct the five positive literal integers N and check the exact common M floor-square identity and tested quadratic square classes. The two-square conclusions concern only these comparison integers, not C. The original literal C remains UNKNOWN. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Related auxiliary factorization: #2340.
