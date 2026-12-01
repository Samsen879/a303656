# Distinct actual values inside the proved two-parameter height range

The unbounded norm-2 unit aliases in `two_parameter_descent_gate.md` are real,
but none creates extra duplication **inside** the height range of Theorem A.
The following elementary lemma makes the size of the excluded family exact.

For every original Pell index \(n\ge1\), let \(m\) be the largest nonnegative
integer with \(m^8\le2^n\). For integer pairs \((a,b)\ne(0,0)\) with
\(\max(|a|,|b|)\le m\), the map

\[
(a,b)\longmapsto
(a^2+10b^2)X_n+100abZ_n-a^2
\tag{1}
\]

is injective modulo the simultaneous sign symmetry
\((a,b)\sim(-a,-b)\). It therefore takes exactly \(2m(m+1)\) distinct
integer values.

## Proof

Suppose two such pairs give equal values. Subtract their coefficients and put

\[
d_r=(a_1^2+10b_1^2)-(a_2^2+10b_2^2),\quad
d_w=100(a_1b_1-a_2b_2),\quad d_e=a_2^2-a_1^2.
\]

Then

\[
d_rX_n+d_wZ_n+d_e=0,
\quad |d_r|\le11m^2,\quad |d_w|\le200m^2,
\quad |d_e|\le m^2.
\]

If \((d_r,d_w)\ne(0,0)\), the integer polynomial

\[
G(z)=(250d_r^2-d_w^2)z^2-2d_wd_ez+(d_r^2-d_e^2)
\]

is nonzero because 250 is not a rational square. The equality and original
Pell equation imply \(G(Z_n)=0\). Its coefficient mass is at most

\[
251(11m^2)^2+(200m^2)^2+2(200m^2)m^2+m^4
=70772m^4.
\]

A positive integer root of a nonzero integer polynomial is at most the
coefficient mass. But

\[
Z_n>2^{26n-6}>2^{n/2+17}>70772m^4,
\]

where the middle inequality holds for every integer \(n\ge1\), and the last
uses \(70772<2^{17}\) and \(m^4\le2^{n/2}\). This is a contradiction.
Thus \(d_r=d_w=0\), and the initial equality forces \(d_e=0\).
Consequently \(a_1^2=a_2^2\), \(b_1^2=b_2^2\), and \(a_1b_1=a_2b_2\).
For nonzero pairs these imply exactly the simultaneous sign symmetry,
including the cases where one coordinate vanishes.

There are \((2m+1)^2-1=4m(m+1)\) allowed nonzero pairs, and every sign orbit
has two elements. The count follows.

## Consequence for the actual excluded family

At every even \(n\ge152\), the proved positive family excludes exactly
\(2m(m+1)\) distinct actual physical integers \(R_+\) from these parameter
choices. If \(12\mid n\), the negative family does likewise. At indices
where both apply, the two sets of actual integers are disjoint:

\[
0<R_+<Z_n^2,
\qquad R_->(200/11)Z_n^2>18Z_n^2.
\]

Thus at each frozen index the two displayed families provide
\(4m(m+1)\) distinct actual physical candidate values with their respective
signed-square equations rigorously excluded. This counts excluded chart
values, **not** target integers or norm witnesses. The count grows without
bound. The independent norm-2 aliases concern presentations outside this
height range and do not weaken this conclusion.
