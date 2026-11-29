# Chart-wide closure of the designated native alpha=4 chart

The **entire designated \(\alpha=4\) index‑76 graph has zero roots modulo \(11^{10}\)**. The original two-row carry is \(F_{29}-55F_{27}\equiv11^9U^2(U+A)\). A new sibling at \(U=3\) has exactly \(11^{31}\) original roots modulo \(11^9\) and zero tenth lifts. This extends the earlier fixed-region \(\alpha=4\) checks to the whole designated graph. [Earlier \(\alpha=4\) control](https://github.com/Samsen879/a303656/tree/4353f841a61988b11398b21e7f661af90e93e4fa/analysis/r12_split_quadratic_slice_degree)

### Pinned comparison

I used `parent(4)` from the pinned #223 constructor, with \(\beta=2\), collision coordinate \(\gamma=2\), and \(w=(2+U,V)\). This is the same original evaluator, twist \(1\), and gauge \(x_0=1\) as the \(\alpha=1,2,3\) closures. The pinned \(\alpha=7\) coordinate swap is a head-coordinate convention. It does not change the source gauge. [Pinned index and chart constructor](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

| Designated chart | \(\beta\) | \(\gamma\) | Coefficients of \(11^9U^3\) at \(A=0,A=U\) |
|---|---:|---:|---|
| [\(\alpha=1\)](https://github.com/Samsen879/a303656/commit/b6854d8cdbbdd3cfbebaa92a8baef3cef85de601) | 4 | 1 | \(2,1\) |
| [\(\alpha=2\)](https://github.com/Samsen879/a303656/commit/66cb80d38e6a5e57bcdfabdc27b848fc76d46f45) | 7 | 9 | \(2,1\) |
| [\(\alpha=3\)](https://github.com/Samsen879/a303656/commit/4517b5c8864d03734d396802a4a0fd76c007e08f) | 10 | 2 | \(1,2\) |
| \(\alpha=4\), verified here | 2 | 2 | \(1,2\) |

### Whole-chart carry

Set \(p=11\) and use zero-based original row indices. On the full \(\alpha=4\) regular graph, the eighth-layer equation in row 27 is
\[
F_{27}\equiv 6p^7(\eta_0+4\eta_1-23-21U-25V)^2\pmod{p^8}.
\]
Its zeros lie on the linear head
\[
\eta=(3+U+5V+4A+pz,\ 5+5U+5V-A,\ t_2,t_3,t_4,t_5,t_6).
\]
On that entire head, put
\[
\ell=3+U+9V+9A+4UV+6\binom U2+2t_2+6t_3+5t_4+4t_5+t_6.
\]
The original row identities, after the displayed divisions and reduction modulo \(p\), are
\[
\begin{aligned}
F_{15}/p^7 &= A(A-U),\\
F_{27}/p^8 &= 7+9U^3+9U^2A+6\ell^2,\\
F_{29}/p^9 &= 2+2U^3+2U^2A+8\ell^2.
\end{aligned}
\]
The two normalized tail squares have ratio \(8/6=5\bmod p\). In raw precision this gives
\[
\boxed{F_{29}-55F_{27}\equiv p^9U^2(U+A)\pmod{p^{10}}.}
\]
At the collapsed head origin, increasing \(t_6\) by one changes the raw rows by \((9p^8,11p^8)\bmod p^{10}\). Thus a coefficient \(c\) making \(F_{29}-cF_{27}\) constant along that tail must satisfy \(9c=11\bmod121\), which forces \(c=55\).

For comparison with \(\alpha=1,2\), the substitution \(A'=U-A\) makes the cubic \(U^2(2U-A')\). It also makes the coarse terms of the two normalized rows identical to those in the \(\alpha=1\) certificate. The displayed \(\alpha=4\) equations use its pinned \(A\) throughout.

Row 15 forces \(A=0\) or \(A=U\bmod p\). For \(U\ne0\), the boxed carry excludes both heads at layer ten. For \(U=0\), row 15 forces \(A=0\bmod p\), and row 27 would require \(7+6\ell^2=0\) at layer nine. That would make \(8\) a square modulo \(11\). These cases exhaust the designated graph.

The new positive control uses \(U=3,V=0,A=3\) and \(\eta=(7,6,0,0,5,2,2)+pd\). Its ninth-digit matrix has rank three, with solution space
\[
d=(8,10,\ 7+9s_0+9s_1+6s_2+9s_3,\ s_0,s_1,s_2,s_3)\pmod p.
\]
Each of the \(p^4\) digits has \(p^{27}\) original representatives modulo \(p^9\). The origin passes all 33 original equations modulo \(p^9\) and has row-29 carry \(10\) at layer ten.


The full parent balls and the remaining seven chart regions are outside this verifier's scope. Run `python alpha4_chart.py` for the weighted checker and all 242 independent literal coarse/branch controls.
