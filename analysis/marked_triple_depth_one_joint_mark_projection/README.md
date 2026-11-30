The six native marks and \(k\equiv1875\pmod{3125}\) jointly force **\(|k|\ge261{,}992{,}500\)** at depth one. This uses the actual quotient at each mark. The three zero marks also determine the slope modulo \(103\cdot131\cdot151\), with one explicitly identified two-slope exception. Combining that determination with the reverse lift gives an upper bound on the number of possible targets throughout \(3H/2<n\le7H/4\).

### Eliminate the slope at the zero marks

Use the previous chart notation
\[
g=5^\nu,\quad p=rg,\quad A=1+s^2,\quad c=(T-A)/2,\quad
F=\delta+Tk+A k(k-1),\quad q=F/p.
\]
Write \(V=(q-p)/2\), \(Y=p+V-ks\), \(X=c-sY\), and \(N=(n-H)/G=(X+k)^2+V^2\).

At each \(\ell\in\{103,131,151\}\), the original zero mark is equivalent to \(X+k=V=0\bmod\ell\), since \(-1\) is a nonsquare. These equations force
\[
q=p,\qquad k(k-1)A=p^2-\delta-Tk,\qquad
2ps=(2k-1)A+T\pmod\ell .
\]
For \(k\ne0,1\bmod\ell\), the last two equations determine \(A,s\) in order. The check \(A=1+s^2\) then decides whether that \(k\) occurs. For \(k=0,1\), check the first equation for \(A\) before solving the quadratic in \(s\). There is exactly one nonempty exceptional fibre, at \((r,\ell,k)=(2,131,1)\), with slopes \(40,96\bmod131\).

At \(2,3,127\), I projected the literal marked equation onto \(k\), cancelling the nonunit part of \(p\) before reading \(q\). At any extra prime dividing \(r\) I included the required divisibility of \(F\). Joining these projections with the three zero marks and \(k\equiv1875\bmod3125\) gives the following exact table. A signed minimum is a representative of least absolute value in the projected set.

| \(r\) | Period \(J_r\) | Classes \(C_r\) | Signed minimum \(k\) | Max. zero-mark slope multiplicity \(h_r\) |
|---:|---:|---:|---:|---:|
| 2 | 5,589,113,637,600,000 | 2,460,672 | 261,992,500 | 2 |
| 12 | 33,534,681,825,600,000 | 1,787,904 | −12,706,713,750 | 1 |
| 14 | 39,123,795,463,200,000 | 1,622,016 | 12,730,342,500 | 1 |
| 22 | 61,480,250,013,600,000 | 3,465,216 | 1,223,942,500 | 1 |
| 46 | 128,549,613,664,800,000 | 5,898,240 | −38,454,545,000 | 1 |
| 104 | 290,633,909,155,200,000 | 41,213,952 | −3,914,776,250 | 1 |

Every projected class has a common finite \(s\)-class by CRT. It still needs the high-\(5\) lift and the real test with that same \(s,k\). As a direct consequence for ordinary height, **\(|s|\ge R/10^8\) is impossible**, with \(R=\sqrt{H/G}\). Indeed \(|ks|\le |p|+(1+\sqrt2)R<4R\). For \(r=2\) the right side is less than \(2.45R\), using \(R>69g\), whereas the projected minimum gives \(|ks|\ge2.619925R\). The other five projected minima already give \(|ks|>12R\).

### Count across a whole middle-height interval

For a fixed \(k\), reduce \(F\equiv0\bmod 5^{\nu-1}\) after dividing by \(625\) as in the reverse lift. This fixes \(s^2\bmod 5^{\nu-5}\), independently of the top cancellation digit. At depth one, \(s\) is a unit, so there are at most two choices of \(s\bmod25\). Each choice fixes the cancellation digit and hence at most one \(s\bmod g/625\). Joining each with the zero-mark slope modulo \(Q=103\cdot131\cdot151\) gives spacing \(Qg/625>6R\). Since every ordinary solution has \(|s|\le2\sqrt2R\), **each projected \(k\) contributes at most \(2h_r\) actual slopes across all six-mark cells**, without multiplying by the number of nonzero-mark slope choices.

For the interval \(3H/2<n\le7H/4\), set
\[
U_b=\sqrt{\tfrac34R^2+\delta},\quad
S_b=\sqrt{\big(\sqrt{T+U_b^2}-U_b\big)^2-1},\quad
K_r=\frac{|r|g+\sqrt{3/4}\,R+U_b}{S_b}.
\]
The early norm bound and \(X+sY=c\) give \(T\le A+2\sqrt A\,U_b\), hence \(|s|\ge S_b>0\). Then \(ks=p+V-Y\) gives \(|k|\le K_r\). Consequently the number of distinct native depth-one targets in the entire interval is at most
\[
\boxed{\displaystyle
\sum_r 2h_r C_r\left(\left\lfloor\frac{2K_r}{J_r}\right\rfloor+1\right).}
\]
Positive \(r\) suffice for target counting because simultaneous reflection \((p,s)\mapsto(-p,-s)\) fixes \(k,X,N\) and negates \(V,Y\).

The count is an upper bound. At any shortlisted pair the final test still uses \(q=F/p\) and
\[
\tfrac12 AR^2 < Z^2+(AV-sZ)^2\le\tfrac34 AR^2,\qquad Z=Ak+c-sp.
\]
The depth-one cancellation makes the norms integral. The same signed rotation \((u/5,v/5)\mapsto ((3u-4\sigma v)/25,(4\sigma u+3v)/25)\), with \(s\equiv2\sigma\bmod5\), then gives integer coordinates for all three shifts. No middle-height hit or full middle-strip exclusion follows from the count.

### Replay

This computes the table and checks the zero-mark elimination against direct two-variable enumeration. The minimum search examines every candidate in \([-10^{11},10^{11}]\) through the three-zero-mark CRT classes. Each row has a hit inside that interval, which certifies its global minimum for the projected set.


Run `python -I -S check.py`. The low-coordinate table and upper count are necessary gates for the same actual quotient, not a surviving marked ordinary integer target.
