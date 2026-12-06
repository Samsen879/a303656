**Shift \(+2\) has an exact integer criterion using seven reduced binary quadratic forms of discriminant \(-71\).** The criterion recovers square coordinates without factoring the residual. It also gives a growing, whole-progression exclusion for square deficits from a proposed coordinate to \(50Z^2+9\). The same reduction works for \(+10\) with three forms of discriminant \(-31\).

On the literal progression from [#469](https://github.com/Samsen879/a303656/pull/469), the starting index \(k=0\) fails \(+2\) at \(823\). The exceptional index \(k=557\) passes that prime, and its integer norm remains unresolved. A genuine \(+2\) witness at the small Pell exponent \(m=10\) is outside the literal progression and fails the required \(e=73\) residue.

### Exact reduction and recovery

Put \(X=50Z^2+9\) and \(\delta=81-5o\), where \(o=2\) or \(10\). Then
\[
5(t+o)=X^2-\delta.
\]
Multiplication by \(5\) preserves two-square norm status in both directions. For recovery, divide the Gaussian witness by whichever of \(2+i,2-i\) divides it.

Because \(X\) is odd and \(\delta\equiv3\bmod4\), any witness \(x^2+y^2=X^2-\delta\) has both coordinates odd. Set
\[
A=(X+x)/2,\qquad B=y,\qquad C=(X-x)/2.
\]
The exact integer conditions are
\[
A+C=X,\qquad 4AC-B^2=\delta,\qquad A,C>0.
\]
Thus \(t+o\) is a norm exactly when one of the following reduced forms has trace \(X\) in an integer unimodular basis. Here the trace is the sum of the form's values on the two basis columns.

| Shift | Reduced forms \((a,b,c)\) |
|---|---|
| \(2\) | \((1,1,18),(2,\pm1,9),(3,\pm1,6),(4,\pm3,5)\) |
| \(10\) | \((1,1,8),(2,\pm1,4)\) |

For completeness, a shear reduces \(|b|\) to at most \(a\). If \(c<a\), swap the basis columns with a sign change and repeat. The leading positive integer decreases on every swap. The resulting form has \(|b|\le a\le c\), so \(3a^2\le\delta\). Taking \(b\ge0\) at either equality gives the finite lists above.

The replay enumerates just the shorter primitive column \(u\), with \(A=f(u)\le X/2\). A Bézout column \(v_0\) has \(\det(u,v_0)=1\). Every second column is \(v_0+ku\), and its mixed coefficient is \(B_0+2Ak\). The remaining test is
\[
B^2=4A(X-A)-\delta,\qquad B\equiv B_0\bmod2A.
\]
A hit gives \(k\) and the integer witness \((2A-X,B)\) before division by the prime above \(5\). This is a finite, factor-free decision for an explicitly supplied integer \(Z\). Its bound is on the size of \(X\), so I did not exhaust it at a literal progression index.

### A growing exclusion for \(+2\)

Let \(d=X-|x|\) for either proposed coordinate of a witness to \(X^2-71\). It is positive and even. If \(d=4r^2\) with \(r\ge1\), the other coordinate must satisfy
\[
y^2=(20r|Z|)^2-\bigl(16r^4-72r^2+71\bigr).
\]
The correction is positive and at most \(16r^4\). For \(r^3\le2|Z|\), it is smaller than \(40r|Z|-1\), so the value lies strictly between consecutive squares. Thus **every square deficit \(d\le4(2|Z|)^{2/3}\) is excluded**. More generally, an odd prime divisor \(p\) of either \(A\) or \(C\) must split for the discriminant \(-71\) or be \(71\) itself, since \(B^2\equiv-71\bmod p\). Also \(71^2\) cannot divide either coefficient.

### Exact controls

- **Literal \(k=0\).** \(t+2\equiv196\cdot823\bmod823^2\), so the integer norm fails.
- **Literal \(k=557\).** \(t+2\equiv241\cdot823^2\bmod823^3\). The coordinates \(823(1,477)\) give the scaled norm modulo \(823^3\), and the unit test lifts at \(823\). This is a local control.
- **Actual Pell points off the progression.** At \(m=5\), \(t+2\equiv276=12\cdot23\bmod23^2\) fails. At \(m=10\), \(Z=154800875592\) gives the exact \(+2\) coordinates \((-410807788828317622182431,\ 344030666792165296401569)\). The scaled witness reduces to \((2,1,9)\). This point has \(2t+73\equiv12372775\bmod4259^2\), whereas the literal gate requires \(17108403\).



## Replay

Run `python trace_forms.py`. The finite trace search can be impractical at literal indices; it is a decision criterion, not a completed search there.
