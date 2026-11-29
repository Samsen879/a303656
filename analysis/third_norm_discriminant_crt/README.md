**The \(10/25\) displacement construction extends to a true \(5/10/25\) family with all 47 negative requirements and the exact \(e=73\) residue.** It keeps 34 inherited negative certificates and supplies replacement primes for the other 13. For \(4/20\), I proved a scoped obstruction: no primitive displacement line can add a third affine norm at any distinct offset in \(0,\ldots,29\) while retaining the negatives and \(e=73\).

### Exact third-offset test

Let
\[
t(n)=s\,N(a+nLJd)-b,\qquad Jd=(-d_2,d_1),\quad D=N(d),\quad h=a\cdot d.
\]
For a proposed offset \(o\), write \(t(n)+o=A n^2+2Bn+C\). The Gram identity gives
\[
AC-B^2=L^2F_o,\qquad F_o=s^2h^2+sD(o-b).
\]
**An integer affine two-square identity exists exactly when \(F_o\) is a nonnegative square.** Here \(A=sL^2D\) is already a Gaussian norm. Necessity follows by taking the determinant of the slope and intercept. For sufficiency, take \(z=B+i\sqrt{AC-B^2}\), of norm \(AC\). Since \(A\) is a Gaussian norm, Gaussian prime exponents in \(z\) can supply a divisor \(\bar w\) of norm \(A\). For split primes choose exponents summing to the required exponent in \(A\); for inert primes select half that exponent; at 2 use the ramified prime. Then \(wn+z/\bar w\) is the desired identity. The zero case \(z=0\) uses zero intercept. If the slope \(w\) itself is prescribed, the additional exact test is divisibility of \(B\pm iL\sqrt{F_o}\) by \(\bar w\).

The same square condition is necessary for a rational-function two-square identity. A negative determinant makes the quadratic negative on a real interval. A positive nonsquare determinant makes the quadratic irreducible over \(\mathbb Q(i)\), where it has odd valuation in \(t(n)+o\), impossible for a Gaussian norm.

For the two pair constructions, the test becomes
\[
\begin{aligned}
4F_o&=(8D+o-12)^2+64-(o-12)^2 &&(4/20),\\
36F_o&=(45D+2o-35)^2+225-(2o-35)^2 &&(10/25).
\end{aligned}
\]
For a distinct third offset, factor the difference of squares on each line. The replay exhausts the signed divisors of the fixed nonzero right-hand difference. It also reconstructs the first displacement coordinate of each earlier certified line and checks \(D>5\), excluding a third identity on either of those **fixed** lines.

| Pair | Complete list of \((o,D)\) for distinct \(0\le o\le29\) |
|---|---|
| \(4,20\) | \((1,5),(2,2),(5,1),(8,1),(10,2),(13,1),(25,5),(29,1)\) |
| \(10,25\) | \((5,1)\) |

For \(4/20\), the \(D=1,5\) lines, up to integral coordinate symmetries, are \(t=4n^2-4\) and \(t=20n^2+64n+60\). The discriminants of \(2t+73\) are nonsquares modulo 4259 in both cases. The \(D=2\) line is \(t=8n(n+1)\), on which the forbidden value \(t+34=(2n-3)^2+(2n+5)^2\) is always a norm.

### Actual three-offset family

The \(10/25\) case \(D=1\) gives \(t=5(n^2-1)\), with
\[
\begin{aligned}
t+5&=n^2+(2n)^2,\\
t+10&=(n-2)^2+(2n+1)^2,\\
t+25&=(n-4)^2+(2n+2)^2.
\end{aligned}
\]
For the 24 odd-prime rows, 11 exact frozen target residues lift to this line, including \(2t+73\equiv4259\cdot4017\bmod4259^2\). The other 13 fail the square test at their original prime. For example, the \(t+32\) row at 2467 would require \(n^2\equiv488\), a nonsquare. The replay uses a fixed replacement prime for each such row and imposes \(ct+e\equiv p\bmod p^2\).

CRT combines those roots with \(n\equiv65\bmod128\) and \(n\equiv1\bmod p^4\) at the six small guard primes. All 47 negative requirements then persist for the entire progression. The targets have \(v_2(t)=7\), outside the integral Pell polynomial \(20Z^2(25Z^2+9)\), which has even binary valuation for even \(Z\ne0\) and valuation 3 for odd \(Z\). These are three simultaneous positives, with no claim of simultaneous four or a new frozen norm.


### Replay

Run `python replay.py` with Python 3.8+. The certificate is uniform on the printed CRT progression for positive targets, not just the two checked representatives. The binary residue and six odd-prime fourth-power divisibilities fix the remaining negative witnesses. The primitive-line exclusion concerns offsets 0 through 29 and does not exclude general nonlinear families.
