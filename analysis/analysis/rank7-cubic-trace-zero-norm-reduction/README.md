# Reduce literal rank-7 cube norms to two trace-zero cubic lattices

Primitive C³-norm witnesses produce totally real cubic fields of discriminant 3P or 27P, with a converse trace-zero test. Root exact 902-candidate exclusion up to the stated 629-bit y bound and two positive cubic controls passed. Literal C/T still UNKNOWN.

**I reduced the primitive \(C^3\) norm search to trace-zero lattices in cubic fields of two exact discriminants.** Separately, an exhaustive 902-candidate search ruled out every solution of \(x^2+Py^2=C^3\) through an explicit 629-bit bound on \(|y|\). Neither result decides the literal cofactor \(C\) or the genus-16 class \(T\). Both remain **UNKNOWN**.

Put \(s=\lfloor\sqrt C\rfloor+452\) and use the previously certified prime \(P=s^2-C\). Here \(P\equiv7\pmod{24}\), \(C\equiv17\pmod{24}\), and \(P>4s\).

### Cubic-field reduction

Suppose \(x^2+Py^2=C^3\) with \(\gcd(y,C)=1\). Then
\[
f(X)=X^3-3CX-2x
\]
defines a totally real cubic field of discriminant **\(3P\) or \(27P\)**.

First, a rational root \(m\) would be integral and give
\[
4Py^2=(4C-m^2)(m^2-C)^2.
\]
Since \(C\) is nonsquare and \(P\) is squarefree, this implies \(m^2+Pb^2=4C\) for an integer \(b\). But \(m\equiv\pm 2s\pmod P\), while \(|m|\le2\sqrt C<2s<P/2\). Thus \(f\) is irreducible. Its positive discriminant is \(108Py^2\).

At any odd prime other than \(3\), a repeated root is at most double. A triple root would force the prime to divide both \(C\) and \(x\), hence \(y\), contrary to the gcd hypothesis. Hensel splitting therefore leaves at most a quadratic factor. Its discriminant square class is \(3P\), so the field discriminant gains exactly one factor of \(P\) and no factors at the other odd primes outside \(3\). At \(2\), \(f\) has a simple root modulo \(2\), and the remaining quadratic square class is \(3P\equiv5\pmod8\), which is unramified.

At \(3\), \(x,y\) are units and \(v_3(\operatorname{disc}f)=3\). Let \(r\equiv-x\pmod3\). If \(f(r)\equiv0\pmod9\), then \(f(r+3Z)/9\) has a simple root modulo \(3\) because \(r^2-C\) is a unit. The remaining quadratic factor is ramified, giving field discriminant \(3P\). Otherwise \(f(X+r)\) is Eisenstein at \(3\). In this totally ramified case all integral traces are divisible by \(3\), so the trace Gram determinant has valuation at least \(3\). This gives field discriminant \(27P\).

The converse is constructive. In either field, take a nonzero trace-zero integer \(w\) with \(\operatorname{Tr}(w^2)=6C\). Its minimal polynomial is \(X^3-3CX-n\). Since its discriminant is the field discriminant times an index square, \(n\) must be even. An odd \(n\) would give polynomial discriminant \(1\bmod8\), whereas either field discriminant is \(5\bmod8\). Now the discriminant identity gives
\[
x=n/2,\qquad y^2=(C^3-x^2)/P .
\]
Indeed \(4C^3-n^2\) is \(P\) times a rational square, and the squarefree \(P\) forces its square multiplier to be integral and even. If \(\gcd(y,C)=1\), the residue \(x/(sy)\) is a root of \(-1\bmod C\) and Gaussian gcd recovers integer coordinates. A proper \(\gcd(y,C)\) already gives a divisor. The case \(C\mid y\) would force \(C\mid x\) and contradict the same least-residue argument at norm \(C\).

### Size of the remaining searches

For a field of discriminant \(D\), the determinant of the trace-zero Gram matrix is \(3D/\tau^2\), where \(\tau\mathbb Z=\operatorname{Tr}(\mathcal O)\). This follows by projecting a basis vector of trace \(\tau\) onto the line spanned by \(1\). Consequently the two branches are binary quadratic form searches:

| Field discriminant | Integral form on trace-zero integers | Discriminant of form | Target |
|---|---|---:|---:|
| \(3P\) | \(\operatorname{Tr}(w^2)/2\) | \(-9P\) | \(3C\) |
| \(27P\) | \(\operatorname{Tr}(w^2)/6\) | \(-P\) | \(C\) |

Here \(\tau=1\) in the tame branch because the local algebra at \(3\) has a linear factor, and \(\tau=3\) in the totally ramified branch. Evenness of \(\operatorname{Tr}(w^2)\) follows from \(\operatorname{Tr}(w)=0\). [Background on cubic trace-zero forms](https://arxiv.org/abs/1104.4598)

After Gauss reduction, a form \(a u^2+buv+cv^2\) of discriminant \(-d\) is at least \(3\sqrt d\,v^2/8\). Both branches therefore admit the same exact bound \(9Pv^4\le64C^2\) on the second basis coordinate. The literal bound on \(|v|\) has **311 bits**, compared with **822 bits** for the direct count of \(x\) candidates in the two residue classes modulo \(P\). This is a **per-field** reduction. I did not enumerate the cubic fields of the two literal discriminants, and the remaining per-field bound is still too large for direct enumeration. The reduction concerns exponent three and leaves higher odd exponents open.

The completed finite check is separate. With \(Y=\lfloor\sqrt{\lfloor\sqrt{C^3}\rfloor\lfloor P/s\rfloor}\rfloor\), every solution with \(|y|\le Y\) has \(\lceil\sqrt{C^3-PY^2}\rceil\le |x|\le\lfloor\sqrt{C^3}\rfloor\) and \(x\equiv\pm s^3\pmod P\). There are exactly 451 candidates in each class and no solutions.

### Standard-library replay

Run `python3 -I -B check.py` in this directory.
