# Independent Gram10 terminal-ball audit for profile 2328

## Exact result and scope

Let p=11. All polynomial coefficient arrays are in ascending powers of t.

The fixed root coefficient ball modulo p^4=14641 is

~~~
[1740,11915,10930,7656,2945,2497,5566,5324,0]
[1722,11914,11313,14109,487,3058,7381,0,0]
[1688,8537,3040,10078,13978,2926,8349,7986,0]
[1362,6804,294,7,39,770,363,9317,0]
~~~

The anchors are

~~~
(20,7,0,87), (21,2,21,84), (19,8,59,-64), (17,6,57,-60),
~~~

with alpha=(1,5,25,125), beta=(9,81,1,729), and oriented determinant signs
(+1,+1,-1,-1). Coordinate degrees are at most 8, root degrees at most 8, and
matrix degrees at most 16. No highest coefficient is deleted.

The accompanying standalone program independently proves that all 22 terminal
first-row-plus-four-root coordinate balls have no solution modulo p^10. Each
ball retains all seven previous low free kernel directions and every p^5
correction. In all 22 cases, the final finite-field obstruction has a constant
row equal to 8, and the constant row combination

~~~
[0,0,7,0,0,0,0,0]
~~~

equals 1. No parameter value is selected or frozen in making this contradiction.

For the whole-root-ball conclusion, combine this terminal audit with the
initial classification and complete Gram9 phase gate described below. The
terminal script deliberately does not claim to replay the entire initial
classification by itself.

## All 11 fourth-root highest digits remain open initially

Write the weighted initial roots as

\[
\begin{aligned}
Q_0&=8+7S+2S^2+4S^3+xS^4,\\
Q_1&=3+3S+6S^2+yS^4,\\
Q_2&=8+2S+3S^2+6S^3+zS^4,\\
Q_3&=6+4S+3S^2+7S^3+wS^4.
\end{aligned}
\]

Only the cofactor coefficients S^4,...,S^7 are used to obtain

\[
\begin{aligned}
5x+6y+z+8&=0,\\
3x+6y+3z+10&=0,\\
4x+y+10z+10&=0,\\
8x+9z&=0.
\end{aligned}
\]

The determinant of the first three coefficient rows is 2 modulo 11. Therefore
(x,y,z)=(7,1,6) is uniquely forced. This uses neither the S^8 coefficient nor
any restriction on w.

The primary initial classifier and the geometry agent's different, inverse-
division implementation both enumerate every w in F_11 and every four-tuple
of imaginary coefficients in F_11^4. Only w=5 survives, with

~~~
f=[1,10,5,0,7]
g=[0,2,1,6,9] or [0,9,10,5,2].
~~~

This is stated as a necessary classification for all Gram9/Gram10 solutions.
It is not used to claim that all Gram8 representations have been classified.
In fact the primary classifier uses the weaker norm conditions through degree
7 and the degree-5,6,7 quotient conditions, retaining the degree-8 error. A
stronger full-norm condition cannot create omitted branches. Both survivors
also satisfy the highest norm coefficient:
7^2+9^2=9=1^2+6^2+9*5^2 modulo 11.

## Why actual first rows are covered

Any hypothetical four-row Gram10 solution supplies an actual first row and
four roots satisfying the 65 quadratic equations used by the program.

The weighted norm bound forces the monic small Gaussian factor T to satisfy
v(T_j)>=4-j. The reversed first complex column has its unique monic 4+4
coprime Hensel factorization into T and an ordinary packet. The ordinary packet
is uniquely fixed by the matrix/root coefficients modulo p^4 and the original
anchor: the finite norm polynomial is squarefree, its gcd with the determinant
root is one, and the finite Gaussian allocation is consequently unique.
The monic factorization also covers possible nilpotent polynomial units.

Thus the actual first row modulo p^4, rather than a reconstruction of the
other three rows, lies in the canonical factor family. No common-T theorem
at precision 10 is required for this necessary coverage.

For each of the two initial factors, all visible imaginary digits are

\[
z_1=z_1^0,\qquad
z_2=z_2^0+11v,\qquad
z_3=z_3^0+11u+121h,
\qquad u,v,h\in\mathbb F_{11}.
\]

The real coefficients are uniquely determined by the four highest norm
coefficients. The complete Gram9 phase gate leaves exactly

~~~
branch 0: u=1, v=3, h arbitrary;
branch 1: u=9, v=7, h arbitrary.
~~~

That is 22 terminal coordinate balls out of 2*1331. Root's separate complete
phase replay checks all 2662 classes and every low free kernel direction.
The present program starts from those 22 terminal classes.

If an unnormalized solution existed in this root ball, its root derivative
(y0-y1)'(0) is 1 modulo p^4 and is a unit. Scaling t by its inverse preserves
the same coefficient ball and yields the normalization used here.

## Full low-kernel and high-correction quantifiers

The polynomial map has 64 variables: the 32 nonconstant coefficients of the
first four coordinates and all 32 nonconstant root coefficients. Its 65
equations comprise:

- all 16 nonconstant coefficients of det(first row)-y0, including degrees
  9 through 16;
- all 16 nonconstant coefficients of each of the three remaining root-square
  differences, expressed using the first-row norms;
- the derivative normalization.

Constants are fixed by the original anchors. Lagrange's identity ensures that
the first-row determinant equation and the three root-square differences
retain all four matrix determinant identities; no higher-degree determinant
condition is omitted.

Let x8 be a Gram8 point in a terminal coordinate p^4 ball. Any possible Gram10
point in that ball is x8+p^4*d. Modulo p^8, the quadratic term vanishes
exactly, giving J*d=0 modulo p^4. The nonzero DVR pivot valuations are at most
3. Consequently every torsion direction has zero lowest digit, and the
complete lowest-digit kernel has dimension seven. Therefore every possible
center modulo p^5 is

\[
x_\gamma=x_8+p^4K_0\gamma,\qquad \gamma\in\mathbb F_{11}^7.
\]

Every remaining correction is an arbitrary p^5*delta. Since 2*5=10, the
Gram10 condition is exactly the linear system

\[
J(x_\gamma)\delta=-F(x_\gamma)/p^5\pmod {p^5}.
\]

The program checks all pivot divisibility conditions coefficientwise. It
constructs the exact affine polynomial left annihilator L_gamma modulo p^5.
The derivative perturbations are divisible by p^4 and the corresponding
left-row corrections by p, so all cross products vanish modulo p^5. The
complete compatibility polynomial L_gamma*(-F/p^5) has degree at most three;
every coefficient is divisible by p^4. Division yields the complete F_11
gate in all seven gamma variables. Its constant row combination is 1 for
every terminal ball.

Thus no first-row-plus-four-root Gram10 solution exists in any of the 22
terminal balls. Together with the complete phase cover, no four-row Gram10
solution exists anywhere in the specified root-mod-14641 ball.

## Independent implementation and actual replay

This implementation was written independently from the root agent's
Gram10 source. Cross-agent function stores were tested and were inaccessible.
Only the explicit root ball, anchors, two initial factors, and mathematical
system were used.

It independently reconstructs A,B,C modulo p^4, performs small and ordinary
Gaussian Hensel factorizations, derives an analytic Jacobian, computes its
own two-sided DVR diagonalizations, and forms the complete cubic gates.
It uses x8 modulo p^5 rather than depending on a supplied Gram9 coordinate
array.

The first pure-V8 run checked all 22 balls in 5.753 seconds. The Node-compatible
version was then actually run in V8 again, checking all 22 in 5.847 seconds.
The saved result is the second run, with the first run time retained as
metadata. Execution time is not part of the mathematical proof.

Run:

~~~
node independent_2328_gram10.js
~~~

No file reads, libraries, network access, or repository writes are needed.

This finite nonexistence result excludes integral exact polynomial paths
inside this root ball. It does not assert a global Q_11 or integer
classification, and the separate actual Gram9 positive control does not
by itself constitute an exact Q_11 path.

## Environment interruption and restored delivery

The original executor became unavailable around 05:12-05:13 UTC. Mathematical
work and exact independent pure-JavaScript replays continued in the available
V8 tool environment. These three deliverable files were reconstructed from
the retained independent source and actual results after executor restoration.
No claim about a continuously measured 90-minute net research duration is
made by this audit.

