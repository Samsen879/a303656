For the literal N3 bridge, I excluded **all six two-prime supports drawn from the split prime divisors of \(r\)** whenever the smaller prime-power block is at most \(4L\), where \(L=n+r\). I also excluded every case in which both blocks go to the same side of \(W\pm U\), or one block is at least the square of the other. The certificate tested **85,018** nonnegative radicands and found no square. **Literal \(C\) remains UNKNOWN.**

### Exact composite parameterization

Let \(k\) be odd. In a primitive bridge solution, choose \(W>0\) and put \(X=W-U,\ Y=W+U\), so \(X,Y>0\). Then
\[
XY=rk,\qquad \gcd(X,Y)=1,\qquad
V^2=nk-\left(\frac{Y-X}{2}\right)^2.
\]
An odd prime dividing \(X,Y\) would divide \(U,W\). If it divides \(k\), the numerator norm forces it to divide \(V\) as well. Otherwise its square divides \(r\), which is squarefree. Conversely, any coprime positive factor pair \(XY=rk\) with a nonnegative square on the right recovers a primitive bridge point.

For \(k=x y\), with \(x=p^a,y=q^b\) and distinct \(p,q\mid r\), the divisor \(d\mid r\) assigned to \(X\) **determines the assignment of both prime-power blocks**. The entire block \(p^a\) goes with the factor containing \(p\) from \(r\), and likewise for \(q^b\).

Set \(H=4L\). If both blocks go to one side, that side is at least \(k\) and at most \(2\sqrt{Lk}\), so \(k\le H\). If they go to opposite sides, the same upper bound on each side gives
\[
x\le Hy,\qquad y\le Hx.
\]
Consequently, if \(\min(x,y)\le H\) or \(\max(x,y)\ge\min(x,y)^2\), both blocks lie in the certified rectangle \(\max(x,y)\le H^2\). The ratio bound alone gives no cap on both exponents in the remaining region.

### Literal results

Let \(P=114399845016951322909879911366867541743002035181\), the largest certified prime factor of \(r\). In the rectangle, I used the necessary tests \(k\equiv1\bmod8\), \((k/7)=-1\) and \(X\equiv Y\bmod112\), then tested the actual integer square condition.

| Prime bases | Nonnegative radicands | Squares |
|---|---:|---:|
| \(37,41\) | 51,107 | 0 |
| \(37,67362697\) | 10,487 | 0 |
| \(37,P\) | 1,720 | 0 |
| \(41,67362697\) | 20,216 | 0 |
| \(41,P\) | 1,184 | 0 |
| \(67362697,P\) | 304 | 0 |

This includes the entire family \(k=(37P)^j\), \(j\ge1\), since \(P>37^2\). There is also an **unbounded orientation exclusion** for \(k=41^a67362697^b\). Both bases are \(9\bmod16\) and nonsquares modulo 7, so \(a+b\) is odd and \(k\equiv9\bmod16\). Since \(X\equiv Y\bmod16\) and \(r\equiv1\bmod16\), the residual divisor assigned to \(X\) must satisfy \(d^2\equiv9\bmod16\). This removes 16 of the 32 unordered divisor allocations of \(r\) at every exponent.

The remaining two-prime region has opposite assignments, both prime-power blocks greater than \(4L\), and neither block at least the square of the other. No claim is made about that region or the unknown inert support of \(C\).

### Standalone replay

The arithmetic was run with exact big integers. This Python replay checks the residual prime certificates and reproduces all six counts.

Run `python3 -I -B verify.py` for the exact arithmetic and finite controls.
