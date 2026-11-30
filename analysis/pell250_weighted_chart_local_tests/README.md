**On the frozen nine-positive Pell-250 progression, every weighted shared-coordinate chart with slope integral at \(79\) is excluded for \(+9\).** More generally, the chart has exact local tests at \(2\) and \(79\), including every denominator depth. The exclusion is for this specified coordinate class. No tenth positive was certified.

Write \(Y^2-2250U^2=1\), with \(U=Z/3\) on the frozen progression, and put \(A=1+30U^2,\ B=1+150U^2\). Then
\[
t+9=9AB,\qquad \gcd(A,B)=1.
\]
The two norm factors can be scaled to share the same leading term:
\[
F=225A=3Y^2+222,\qquad G=45B=3Y^2+42.
\]
Both multipliers are Gaussian norms. Consider the anchor-independent chart
\[
x^2+y^2=F,\qquad (\rho x)^2+z^2=G,\qquad \rho\in\mathbb Q^\times.
\]
An actual rational solution would give integer coordinates for \(+9\). Divide the two Gaussian numbers by \(15\) and \(6+3i\), respectively, to obtain rational norms \(A,B\). Gaussian gcd descent removes the rational denominators, and multiplying the resulting Gaussian integers by each other and by \(3\) gives norm \(t+9\).

### Exact local tests

**At \(2\)**, the chart is soluble exactly when
\[
v_2(\rho)\le1,\ v_2(\rho)\ne0,
\qquad\text{or}\qquad
v_2(\rho)=0,\ \rho^2\equiv9\pmod{16}.
\]
In fact \(F\equiv1,\ G\equiv13\pmod{16}\) throughout this Pell orbit. Integral norms in \(\mathbb Q_2\) force both Gaussian coordinates to be integral. The even coordinate in the first row is divisible by \(4\), whereas the even coordinate in the second has valuation one. For a unit slope both shared coordinates must therefore be odd, and their squares are \(1,9\bmod16\). Conversely, when \(\rho^2\equiv9\bmod16\), choose \(y=0\) or \(4\). Both choices make \(F-y^2\) a \(2\)-adic square, and the choice toggles \((G-\rho^2(F-y^2))/4\) between \(1\) and \(5\bmod8\). For valuation \(1\), take \(x^2=F\). For negative valuation, take \(\rho x=2\). The remaining square tests then follow modulo \(8\). In particular, the ordinary shared coordinate \(\rho=1\) is impossible even with rational coordinates.

**At \(79\)**, the frozen progression has \(79\mid A\) and \(G\equiv57\bmod79\), a nonsquare unit. If \(v_{79}(A)\) is odd, the first row already fails. Otherwise write \(A=79^{2h}a\), with \(a\) a unit and \(h\ge1\). The exact condition is
\[
\boxed{\quad v_{79}(\rho)=-h
\quad\text{or}\quad
v_{79}(\rho)<-h\ \text{ and }a\bmod79\text{ is a square}.\quad}
\]
Indeed the first row forces \(v_{79}(x)\ge h\), and the nonsquare unit in the second row forces \(\rho x\) to be a unit. If \(v_{79}(\rho)<-h\), the normalized \(x/79^h\) vanishes modulo \(79\), so \(a\) must be square. This also suffices by choosing a unit coordinate in a representation of \(G\) and lifting the first row. At equality, the replay verifies that for every pair of nonzero normalized units \(a,b\) there is a nonzero \(X\bmod79\) with \(a-X^2\) and \(57-b^2X^2\) square. The second square is nonzero since \(57\) is nonsquare. If the first is zero, lift \(X\) as a square root of the first norm unit. Thus there is no missing higher-depth condition at equality.

For a matched control, \(\rho=2/79^2\) passes the dyadic test at both protected indices in the replay. Both have \(v_{79}(A)=2\). At \(k=47\) the normalized unit is \(8\), a square, so the chart passes at \(79\). At \(k=18160658398237794025414\) the unit is \(34\), a nonsquare, so the same chart fails. The first control certifies only these two places. The replay verifies all 47 original negatives, including the exact \(e=73\) residue. No GitHub writes were made.


Run `python -I -S check.py`. The valuation obstruction at 79 excludes locally integral slopes; it does not exclude rational slopes with denominators, nor rule out (t+9) being a norm.
