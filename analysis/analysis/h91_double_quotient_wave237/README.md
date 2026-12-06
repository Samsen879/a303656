The full divisor-sum equation gives a second finite search and improves the frozen height obstruction from \(k\gg Z^{2/5}\) to **\(k^{29}>(4Z)^{12}\)**. It also excludes every \(11\mid k\) in the stated cover family. The new search found one exact split fiber with the required cover coefficients, but its \(Z\) is off the frozen orbit. The nine positives, 47 negatives, and exact \(e=73\) gate passed the SHA-pinned replay. There is no tenth H91 witness.

### Two quotient constraints

Use the same family
\[
k\ge22,\qquad k\equiv2\pmod4,\qquad k\equiv\pm3\pmod{25},\qquad
c=(k^2-9)/5,\qquad M=(c^2-5)/4.
\]
For a split frozen fiber, the earlier residue tests give an integer square, so there are odd positive integers \(e\le f\) with \(ef=M\) and \(e+f=2kZ\). Set
\[
s=\frac{25e^2-11}{k}.
\]
The congruences on \(k\) imply \(s\equiv13,37\bmod50\). Multiplying the full divisor-sum equation by \(25e\) gives
\[
50Ze=k^3/4-9k/2+s.
\]
Substitute \(k=(25e^2-11)/s\), clear \(4s^3\), and reduce modulo \(e\). Then
\[
e\mid G(s),\qquad G(s)=4s^4+198s^2-1331.
\]
Now put \(h=G(s)/e>0\). Multiplying \(25e^2-11=ks\) by \(h^2\) gives a second divisibility:
\[
\boxed{s\mid 11(25\cdot11^5-h^2).}
\]
The integer on the right is always nonzero, since \(25\cdot11^5\) is nonsquare. Thus **for fixed \(h\)**, the complete search starts with divisors \(s\) of a quadratic in \(h\). For each such \(s\), it recovers \(e\), then \(k\), then \(Z\) by exact division. Conversely, an integral \(Z>0\) from those formulas with \(e^2\le M\) satisfies \(e(2kZ-e)=M\), and \(Y=2kZ-2e\) is an exact square coordinate. This search needs neither a bound on \(Z\) nor factorization of \(W(Z)\).

Two consequences apply at every frozen index:

- **\(11\mid k\) is impossible.** It forces \(11\mid e\) and \(v_{11}(25e^2-11)=1\), so \(11\nmid s\). But \(G(s)\equiv4s^4\not\equiv0\bmod11\), contradicting \(e\mid G(s)\).
- **The improved height bound is uniform in \(k\).** Put \(B=25\cdot11^5\). The second divisibility gives \(s\le11(B+h^2)<7000^2h^2\). Since \(s\ge13\), \(G(s)<6s^4\), and therefore \(e<42000s^{7/2}\). Using \(25\cdot42000^2<8^{12}\) gives \(k<8^{12}s^6\), hence \(e>k^{7/12}/40\). Finally \(e\le\sqrt M<k^2/10\) and \(M<k^4/100\) give
  \[
  Z=\frac{e+M/e}{2k}<\frac{k}{20}+\frac{k^{29/12}}5
  \le\frac{k^{29/12}}4.
  \]

### Exact controls

- **Complete \(1\le h\le100\) search.** Exactly one integral split survives in the stated coefficient family. It has \((h,s,e,k)=(25,80513,6723323725049111855,14035957519844082764523409798511278)\). Reconstructing \(Z\) and \(Y\) verifies the original identity \(W(Z)=(10Z^2-c)^2+Y^2\). Its \(Z\equiv6\bmod10\), while the frozen orbit has \(Z\equiv8\bmod10\). In fact \(250Z^2+1\) is nonsquare. Thus **no frozen split has \(h\le100\)**.
- **Complete \(1\le s\le200\) search.** The preliminary quotient tests and \(e^2\le M\) leave just \((s,e,k)=(37,25,422)\). The numerator for \(Z\) has remainder \(1000\) modulo \(50e=1250\), excluding this candidate.
- **Earlier tests pass, new test fails.** At \(k=22\), \(e=11\) is a divisor of \(M=2255\) and satisfies the earlier \(k\mid25e^2-11\) gate with \(s=137\). The new test fails because \(G(137)\equiv3\bmod11\).


### Replay
`python3 -I -B replay.py h91_crossphase.py` using the [pinned protected fixture](https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py). Derivation extends #2047. Root ran the full SHA-pinned protected checks and both quotient searches. No tenth witness.