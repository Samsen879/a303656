# A joint 3-adic divisor for the fixed-U D=13 five-point determinant

Keep the actual frozen inputs \(B=3^{92378}, C=3^{22610}\), and set
\(A=(B-C)/2,\ S=(B+C)/2\). As in the preceding joint determinant,
use the signed integer readings
\[
  L=b-13a,\ R=t-13d,\quad M=b+13a,\ N=t+13d .
\]
Native positive axes satisfy \(ab=A,dt=S\), and fixed ordinary height
gives \(B<U\le\lfloor\sqrt{2B^2+25}\rfloor\).
Put \(\sigma=L^2+R^2=26(U-B)\), \(\alpha=52A,\ \beta=52S\).
The linked shifts are \(M^2-L^2=\alpha\), \(N^2-R^2=\beta\).
The preceding proof, included in this archive, shows for the five-row
determinant \(D=\det(1,L,R,M,N)\) that
\(16\cdot13^{e_{13}}\mid D\), with
\[
 e_{13}=7+\sum_{\epsilon=\pm1}
   (v_{13}(U+\epsilon B)+v_{13}(U+\epsilon C)).
\]
It also proves \(0<|D|<80h^{10}/\sigma^3\) on each real chart,
where \(h\) is the projection span of five distinct pairs in the
chart with fixed signs of \(L,R\) and fixed choice of smaller
absolute coordinate.

## Phases and the two shifts

Write \(m=22610\). The true 3-head is \(U\equiv2\bmod3\), so
\(\sigma\equiv1\bmod3\). Also
\[
 v_3(\alpha)=v_3(\beta)=m,\qquad
 \alpha/3^m\equiv1,\quad\beta/3^m\equiv-1\pmod3 .
\]
Exactly one of \(L,R\) is a 3-unit, and \(M,N\) have the same unit pattern.
On the other axis, both original factors are divisible by 3: either
\(d,t\), or \(a,b\). Let \(r\) be the smaller of their two valuations,
so \(1\le r\le m/2\). For the five points fix the unit axis, \(r\), and
the residues mod 3 of both unit readings. If \(2r<m\), also fix the
relative sign of the other two readings after division by \(3^r\).
There are at most 16 such 3-adic choices for a fixed \(r\), at most eight
at balance. None of this restricts the 13-address or Gaussian stock.

First assume \(2r<m\). Let \(k=3^r\), let \(Y\) be the nonunit lower
reading divided by \(k\), and write \(t_*=Y^2\). Then \(Y\) is a unit.
The two unit readings, after division by fixed 3-adic units with the
specified residues, equal \(\sqrt{1+d_1 t_*},\sqrt{1+d_2 t_*}\).
The two shifts are
\[
 d_1=-k^2/u_1,\qquad d_2=-k^2/u_2,
\]
where \(u_1=\sigma\) and \(u_2=\sigma+\alpha\) or \(\sigma+\beta\)
according to the unit axis. These are 3-units, congruent to 1, with
\(v_3(u_2-u_1)=m\). The three columns \(1\) and the two normalized
unit roots therefore have a joint Vandermonde factor
\[
 v_3\bigl(d_1d_2(d_2-d_1)\bigr)=m+6r.
\]
Indeed write \(F(d,t_*)=\sqrt{1+d t_*}\) using the root \(1\bmod3\)
and take Newton divided differences at \(0,d_1,d_2\).
The resulting columns are \(1,F_1(t_*),F_2(t_*)\) with integral
convergent series in \(t_*\). Coefficientwise modulo 3,
\(F_1(t_*)=t_*/2\) and \(F_2(t_*)=-t_*^2/8\).
This uses integrality of the binomial coefficients at 3 and the
positive orders of the shifts.

The nonunit lower column supplies \(3^r\).
Align the upper nonunit reading with the lower mod 3 after scaling.
Their signed difference supplies \(3^{m-r}\), since their squared
difference is \(\gamma=\beta\) or \(\alpha\) and their sum has order \(r\).
The two normalized nonunit columns can be written as \(Y,H(Y)\), where
\[
 H(Y)=(\gamma/3^m)\,Y
       \sum_{n\ge1}\binom{1/2}{n}
       (\gamma/3^{2r})^{n-1}t_*^{-n}.
\]
The factor multiplying \(Y\) is integral analytic for
\(t_*\equiv1\bmod3\).

To read the residual determinant, use \(t_*=1+3z\).
Subtract constants from \(F_1,F_2\) and subtract
\((F_2'(1)/F_1'(1))\bigl(F_1(t_*)-F_1(1)\bigr)\) from the latter.
The two columns supply 3 and \(3^2\) by Taylor's formula with integral
coefficients and \(F_1'(1)\) a unit. Subtracting a constant times \(Y\)
from \(H(Y)\) supplies another 3. Hence on this entire phase
\[
 v_3(D)\ \ge\ (m+6r)+m+4=2m+6r+4.
\]
After these removals the normalized determinant reduces, up to a unit,
to \(\det(1,z,z^2,Y,Yz)\) modulo 3. The choices
\(Y=1,4,2,5,8\) give a nonzero value. They are exact local parameter
values, with upper and unit square roots provided by the displayed
unit-derivative branches. The verifier also checks the whole
normalized-root determinant at the two real anchors' phase depths
\(3^{2m+6r+5}\), for either choice of the unit axis.

## Balanced phase

Now \(r=m/2\). Both nonunit readings have a factor \(k=3^r\).
By the shift signs above, one scaled reading \(Y\) is a unit and the
other \(Z\) is divisible by 3. For the nonunit \(R,N\) pair take
\(Y=R/k,\ Z=N/k,\ t_0=-\beta/3^m\). For the nonunit \(L,M\) pair
take \(Y=M/k,\ Z=L/k,\ t_0=\alpha/3^m\).
In both cases \(t_*=Y^2=t_0+Z^2\). The two unit-square constants
remain separated by a shift of order \(m\). They are
\((\sigma,\sigma+\alpha)\) in the first case and
\((\sigma+\alpha,\sigma+\alpha+\beta)\) in the second.
Their normalized columns are of the same divided-difference form,
hence again supply \(m+6r\). The two nonunit columns supply \(2r=m\).

Writing \(Z=3w\), Taylor expansion at \(t_0\) gives extra factors
\(3^2\) and \(3^4\) from \(F_1,F_2\), and \(Z\) supplies a further 3.
The reduced columns from \(F_1,F_2\) are unit multiples of \(w^2,w^4\)
mod 3. Since these are equal mod 3, there is one more factor 3.
Thus the balanced bound is
\[
 v_3(D)\ \ge\ 5m+8=113058 .
\]
For a local sharpness check, use \(w=0,1,2,4\) with \(Y\equiv1\bmod3\),
and \(w=0\) with \(Y\equiv-1\bmod3\). Since the unit-root shifts here
have order \(m\), the divided differences modulo \(3^9\) are exactly
\(t_*/2,-t_*^2/8\). The verifier finds normalized determinant
valuation exactly 8 for both unit-axis choices. These sharpness
controls are local with the stated phase labels, not physical integer
witnesses for a fixed real height box.

## Full height-box implications and receipt

Write \(e_3(r)=2m+6r+4\) in the nonbalanced phases and \(5m+8\) at
balance. The 3-adic divisor is coprime to the preceding 2- and 13-parts,
so any five points of one specified real chart and one 3-adic phase
must satisfy
\[
 5h^{10}>13^{e_{13}}3^{e_3(r)}\sigma^3 .
\]
For an integer projected width \(W\), the exact bound remains
\(4(\lfloor W/H_r\rfloor+1)\) with
\(H_r=\lfloor(13^{e_{13}}3^{e_3(r)}\sigma^3/5)^{1/10}\rfloor+1\).
It applies across arbitrary 13-addresses and Gaussian allocations.
With \(W=\lfloor\sqrt{\sigma/2}\rfloor\), summing over the eight real
charts and all 3-adic phases gives a whole-domain bound
\[
 512\left(\left\lceil\frac{5W}{2(H_1-1)}\right\rceil+\frac m2\right).
\]
To see this, the unfloored gap grows by at least \(3^{3/5}\) from one
\(r\) to the next, so the reciprocal terms sum to less than \(5/2\)
times the first. There are at most \(8\cdot16\) charts per \(r\);
the factor 4 accounts for the four interleaved sequences.

The two real seven-row anchors have \(r=3124,1431\) and
\(e_3(r)=63968,53810\) respectively. After summing all 3-adic phases and
real charts, the new bounds each have 6,660 decimal digits, compared
with the earlier 8,816. Holding the respective 3-adic phase fixed,
the all-real-chart bounds have 5,764 and 6,249 digits.
The verifier reconstructs both real axes anew, with both heads,
original ordinary height, both signed Gaussian product identities and
their difference, all 49 exact valuations and all 42 inert tests.
No new literal integer pair or exhaustive wide-box exclusion is
asserted.
