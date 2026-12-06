# Chart-wide original-row closure of native alpha=1

I verified **zero roots modulo \(11^{10}\) on the designated native \(\alpha=1\) graph**. The repeated coefficient \(55\) comes from a common square in original rows 27 and 29. Two original evaluations determine that coefficient uniquely modulo \(121\). A previously unchecked \(U=3\) sibling has exactly \(11^{31}\) original roots modulo \(11^9\) and zero tenth lifts.

### Pinned chart and original-row identities

I checked the \(\alpha\) index against the pinned #223 constructor. This is `parent(1)`, with \(\beta=4\) and collision coordinate \(\gamma=1\), so \(w=(1+U,V)\). The raw head coordinates below match the pinned normalization on the affine basis in \(U,V,A\). The checker pins the original mod-\(121\) parent and all affine graph directions. [Pinned #223 index and constructor](https://github.com/Samsen879/a303656/blob/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template/q1_eighth_family.py)

Set \(p=11\), with zero-based original row numbers. On the full designated graph,
\[
F_{27}\equiv 10p^7(5\eta_0+4\eta_1-38-12U-4V)^2\pmod{p^8}.
\]
An eighth-layer root therefore lies on the linear head, which can be parametrized by
\[
\eta=(6-4V+4A+pz,\ 2+3U+6V-5A,\ t_2,t_3,t_4,t_5,t_6).
\]
Throughout this linear head, including higher digits, set
\[
\ell=8+4UV+\binom U2+2A+5t_2+5t_3+2t_4+5t_5+t_6.
\]
The original rows have these normalized digits in \(\mathbf F_{11}\):
\[
\begin{aligned}
F_{15}/p^7 &= A(A-U),\\
F_{27}/p^8 &= 7+7U^3+2U^2A+6\ell^2,\\
F_{29}/p^9 &= 2+4U^3+9U^2A+8\ell^2.
\end{aligned}
\]
The common square has ratio \(8/6=5\bmod p\). Restoring the original row scales gives
\[
\boxed{F_{29}-55F_{27}\equiv p^9U^2(2U-A)\pmod{p^{10}}.}
\]

The coefficient is forced by tail invariance. At \(U=V=A=z=0\), changing \(t_6\) from \(0\) to \(1\) changes the original rows \(27,29\) by \(25p^8,44p^8\bmod p^{10}\). Any combination \(F_{29}-cF_{27}\) constant along that tail must satisfy \(25c=44\bmod121\), giving \(c=55\). This explains the repeated coefficient on the verified graph regions. The \(\alpha=1\) and \(\alpha=2\) linear heads also give the same remaining scalar \(U^2(2U-A)\) in their pinned coordinates. [Pinned \(\alpha=2\) closure](https://github.com/Samsen879/a303656/pull/291) · [Pinned \(\alpha=3\) closure](https://github.com/Samsen879/a303656/pull/288)

### Closure and a positive control

Row 15 forces \(A=0\) or \(A=U\bmod p\). At \(U\ne0\) the boxed identity excludes both choices at layer ten. At \(U=0\), row 15 forces \(A=0\bmod p\), and row 27 at layer nine would require \(7+6\ell^2=0\), or \(\ell^2=8\). This is impossible modulo \(11\).

For an actual positive control at layer nine, take \(U=3,V=0\) and \(\eta=(6,0,0,0,4,0,1)+pd\). Its rank-three ninth-digit equation has solution set
\[
d=(7,5,\ 6+10s_1+10s_2+6s_3,\ s_0,s_1,s_2,s_3)\pmod p .
\]
The four free digits give \(p^4\) choices, each of weight \(p^{27}\) in original coordinates. The origin passes all 33 original equations modulo \(p^9\), and row 29 has carry \(10\) at the next layer. Its SHA256 is `55b9758a3484af9d0168c51db820176a399a2871375211c3e00797d0f2ba746b`.


Run `python alpha1_chart.py` for the exact weighted node proof plus 242 literal representatives, including both head branches and every coarse pair. Neither the full index-76 parent nor integer realization is claimed.
