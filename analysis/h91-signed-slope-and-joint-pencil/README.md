# Actual folded-unit slope and joint trace-pencil controls

**Both literal full-top blocks exclude the joint projected line \(5a+13b\equiv0\pmod{d/221}\)** in all three original ninth phases and at every lift depth. A separate certificate removes nine joint cells modulo \(N/221\), where \(N=9d\). These are rank-zero restrictions on the excluded families. The ranks on entire stock coordinates remain open.

The known 797-bit progression candidate clips to \(1\) in both blocks, even when supplied at its square. The independent reader agrees with the accelerated Fourier reader on the genuine depth-one native controls and on the separately constructed algebraic \(p^2\) controls.

### Joint projected exclusions

For \(h=221\), use the original folded units \(x=\alpha^m=H^a\) and \(y=\beta^{11}=H^b\). Since \(a=b=1\bmod3\), a hit on \(5a+13b=0\bmod d/h\) implies \(x^{15h}y^{39h}=1\) through the full cap. At the assigned trace set
\[
X=D_{5mh}(T),\qquad Y=D_{13\cdot11h}(-356-T).
\]
Then
\[
D_3(X)-D_3(Y)=(X-Y)(X^2+XY+Y^2-3)
\]
vanishes through that depth. The direct, nonreciprocal equality would require \(5a-13b=0\bmod3\), whereas it equals \(1\bmod3\). The swapped trace retains incompatible private \(11\)- and \(5\)-orders. At the assigned root the two factors cannot both be nonunits, since \(X=Y\bmod p\) would make the second factor \(3(X^2-1)\), and the relevant unit has order \(N/h>6\).

The two exact norm sizes are **492,654** and **985,307** bits for each block, and all four gcds with the frozen signed \(V\) are \(1\). Using both factors covers the unequal ninth digits as well as the equal ones. For each primitive stock \(a\), the exclusion removes one \(b\)-class modulo \(d/221\), with 192 primitive lifts modulo \(d\).

For the second certificate, put \(K=N/221\). The nine simultaneous cells
\[
a+b=r\bmod K,\qquad a+2b=t\bmod K,\qquad
r\in\{2,5,8\},\quad t\in\{3,6,9\}
\]
are all absent. Their ordered pairs are \((2r-t,t-r)\), and \(r\) fixes the original ninth phase. The norm pencil of the two Fricke products has content
\[
519764124368896000000=2^{32}5^6 11^4 23^2
\]
in both blocks, with signed gcd \(1\). The pencil counts the two trace roots separately before combining their minimum valuations. The native countercontrol has both marginal norms hit the same prime on opposite trace roots, while the joint pencil is a unit. Six of the nine cells are outside the previous single-\(b\) exclusion.

Root replay: `python3 -B independent_reader.py`, compile `joint.cpp` with C++17/GMP, then pipe the literal `d,g` to both default and `slope` replays. The finite genuine coarse fixtures and separate algebraic higher-depth controls do not certify an actual whole-stock anchor.
