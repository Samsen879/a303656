**Three independently known Gaussian norms give a new squarefree block of the actual protected \(+2\) core.** On one explicit subprogression of the original Pell-250 family,
\[
t+2=2(73\cdot1319)^2 C W,\qquad
C=7342297\cdot4909\cdot140015737
 =5046634250198207101,
\qquad \gcd(W,73\cdot1319\cdot C)=1.
\]
Each prime of \(C\) occurs to valuation one. Thus \(C\) remains in the odd squarefree kernel after **any** square removal. Its Gaussian coordinates and a root of \(-1\) are
\[
C=1270447226^2+1852727205^2,\qquad
\sqrt{-1}\bmod C=258880047865833644.
\]
The replay verifies all 47 original negative gates, including \(v_{4259}(2t+73)=1\). The subprogression stays inside the original nine-positive family.

### Transfer and its limit

For an independently known donor \(D=a^2+b^2\), any odd \(c\mid D\) with \(\gcd(b,c)=1\) gives a root \(ab^{-1}\bmod c\). The Gaussian gcd of \(c\) and \(ab^{-1}+i\), using an integer representative for the root, has norm \(c\). Indeed, at each prime dividing \(c\) the two conjugate factors of the root’s norm are coprime above that prime, so exactly one orientation supplies the entire required prime power. To transfer a block to a new target, exact target valuations certify that the block is coprime to its complement. Valuation one further makes the block mandatory in the squarefree kernel.

I used the independent identities, with \(T(z)=500z^4+180z^2\),
\[
\begin{aligned}
T(z)+17&=(20z^2+4)^2+(10z^2+1)^2,\\
T(z)&=(20z^2-6z)^2+(10z^2+12z)^2.
\end{aligned}
\]
The donors were \(T(11)+17,\ T(14),\ T(23)+17\). The middle donor has the explicit Gaussian factorization \(3836+2128i=(70+3i)(56+28i)\). For discovery I factored only small donor values and tested the native Pell orbit, using \(z\le30\) in six existing norm identities. The replay needs neither donor factorization nor a discrete logarithm.

There is an exact limit on what these blocks settle. The original \(e=73\) gate forces \(W\equiv2493\pmod{4259}\), a nonresidue. Hence \(W\) is nonsquare and its squarefree kernel contains a prime outside the transferred block and the removed squares. Because \(4259\nmid W\), further square removal preserves this character. This is a square obstruction, not a two-square obstruction. The tenth positive remains unresolved, and \(t+2\) is a two-square norm exactly when \(W\) is.

A strict control comes from shifting the certified index by \(L/1319^2\), where \(L\) is the joint period. All three donor blocks persist, as does the full original panel, but \(v_{1319}(t+2)\) becomes one. Since \(1319\equiv3\bmod4\), that entire shifted class fails the raw \(+2\) norm test.

### Standalone replay


Run `python -I -S check.py`. The transferred squarefree block is exactly known and coprime to the remaining cofactor, not a full representation. The fixed 4259 character excludes a square remainder but not a Gaussian norm remainder.
