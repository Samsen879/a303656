# CORE-X150 · 3-adic obstruction to extracting an anchor from a cycle

Base: public wave4/integration at 13db8387fead0ad418e641836851cb61b8017b44. The cycle convention follows CORE-X145. The smallest-row parity motivation is from the supplied X148 statement.

Let \(R_{c,d}=n-3^c-5^d>0\). For a simple alternating cycle of positive cells, let \(X,Y\) be its two matching products, \(r\) its designated anchor and \(C=XY/r\). If \(XY\) and \(C\) are both sums of two squares, every inert prime has even valuation in \(r\). We test the required even valuation of \(C\) directly, without imposing coprimality.

## Full physical menu for a zero-score row-zero anchor

On \(n\equiv0\pmod9\) with \(n>3126\), fix anchor \(r=R_{0,5}\), with exact \(v_3(r)=1\). Consider any positive alternating cycle through it, with matchings indexed by column assignments \(p(c),q(c)\) and \(p(0)=5\). Suppose the X148 score difference \(\sum_c3^c(5^{p(c)}-5^{q(c)})\) vanishes. Reducing modulo 3 gives \(q(0)\) odd. Every cell in a positive row is a 3-adic unit, since \(3\mid n\) and \(3\nmid5^d\). Thus the cofactor has exactly the valuation of \(R_{0,q(0)}\). For \(q(0)\equiv1,5\pmod6\), this is exactly 1. For \(q(0)\equiv3\pmod6\), it is at least 2, and the exact parity of that one valuation decides the cofactor test at 3.

The latter class forces row 1 to occur and forces \(p(1)\) even, \(q(1)\) odd. In fact \(5^5-5^{q(0)}\equiv2-8\equiv3\pmod9\). The terms at rows at least 2 vanish modulo 9, so the row-1 power gap must be \(2\pmod3\). This gives a full-menu obstruction to avoiding row 1 or keeping its two columns of the same parity while canceling the score and obtaining an even cofactor valuation at 3. If the cofactor does pass at 3, \(XY\) fails there because \(v_3(r)=1\).

The condition is sharp at 3 within genuinely score-canceling cycles. The [X148 ten-cell cycle](https://github.com/Samsen879/a303656/pull/3964) uses \(p(0)=5\), \(q(0)=3\), \(p(1)=0\), \(q(1)=5\). For every \(n\equiv0\pmod{27}\) above 3128, the row-zero residuals have exact valuations 1 and 2, from the offsets 3126 and 126. Hence the cofactor has valuation 2 and the full product valuation 3. This settles cofactor parity only at 3. The scores, connected support and direct valuations were checked at \(n=3132\).

## Exact high-row rule on \(n\equiv19\pmod{36}\)

Take any \(D\) bounding all physical column exponents, and \(h\ge2\) with \(D<2\cdot3^{h-1}\). Allow every positive cell with \(c\ge h\). For each used column put \(t_d=v_3(n-5^d)\), finite by positivity. All but at most one physical column have \(t_d<h\). Each such ordinary column contributes the same valuation \(t_d\) at every used row. For an exceptional column with \(t=t_d\ge h\), put \(u=(n-5^d)/3^t\). Its valuation at a used row is
\[
f(c)=
\begin{cases}
c & c<t,\\
t+v_3(u-1)&c=t,\\
t&c>t .
\end{cases}
\]
If the cycle uses the exceptional column at rows \(a,b\), put \(\delta=f(a)+f(b)\pmod2\). Otherwise put \(\delta=0\). Then
\[
v_3(XY)\equiv\delta,\qquad v_3(C)\equiv\delta+v_3(r)\pmod2.
\]
Thus when the anchor has odd 3-adic valuation, even cofactor valuation requires the exceptional column and opposite valuation parities at its two incident rows. There is then odd valuation in the full product. In the absence of a switch the cofactor itself fails. For an anchor with even valuation, the full product and cofactor pass this prime exactly when there is no switch. This tests only the prime 3.

For the order calculation, an odd exponent difference \(k\) gives \(5^k-1\) a unit modulo 3. For \(k=2m\), the identity \(v_3(25^m-1)=1+v_3(m)\) follows by cubing and factoring, since raising a number congruent to 1 modulo 3 to the third power adds exactly one to the valuation of its difference from 1, and raising to an exponent prime to 3 adds zero. Hence \(3^h\mid 5^{d'}-5^d\) forces \(2\cdot3^{h-1}\mid d'-d\). Two exceptional columns would contradict the physical bound. The same argument can be phrased through the actual column gap and \(R_{c,d}-R_{c,d'}=5^{d'}-5^d\). The row comparison is \(R_{a,d}-R_{b,d}=3^b-3^a\) with valuation \(\min(a,b)\) for distinct rows. Subtracting \(3^c\) from \(3^t u\) gives the displayed row rule, including the diagonal. Each ordinary column contributes once to either matching. In particular, if the exceptional column is used, the exact matching valuations are \(B+f(a), B+f(b)\) for the same integer \(B\). When these differ, \(v_3(X-Y)=B+\min(f(a),f(b))\).

For every target on the progression, \(t_2=v_3(n-25)=1\). Any anchor in column 2 at an even row \(c\ge h\) therefore has exact odd valuation at 3 and also \(R_{c,2}\equiv1\pmod4\). A mod-4 test alone misses this obstruction.

## Size of the exceptional set

On \([N,2N)\) put \(D=\lfloor\log_5(2N-1)\rfloor\) and \(h=\max(2,\lceil\log_3((D+1)^2)\rceil)\). Then the order inequality holds. For each \(d\le D\), exceptionality requires \(n\equiv5^d\pmod{3^h}\). Joined to \(n\equiv19\pmod{36}\), this gives at most one class modulo \(4\cdot3^h\). The total number of exceptional targets is at most \((D+1)(N/(4\cdot3^h)+1)\), hence \(O(N/\log N+\log N)\). At every other target all positive high-row cycles through any even-row column-2 anchor fail even cofactor valuation at 3. The anchors are physically present for sufficiently large \(N\), since at the least even row at or above \(h\), \(3^c\le3^{h+1}=O((\log N)^2)\).

## Sharpness at 3 with true power gaps

Take \(n=1+14\cdot3^t\), odd \(t\ge3\), rows \(t-1,t+1\) and columns \(0,2\). This lies on the progression, and all four residuals are positive. In this row and column order the exact valuations are (\(t-1,1\)) and (\(t,1\)). For sufficiently large \(t\) both rows also exceed the dyadic cutoff, since \(D=O(t)\). The row gap is \(8\cdot3^{t-1}\), the column gap is 24, and the matching difference has absolute value (192\cdot3^{t-1}). Either column-2 anchor has even cofactor valuation at 3 and the full product has odd valuation \(2t+1\). The exceptional switching condition can therefore occur in a physical rectangle for arbitrarily large targets.

## A rectangle where even valuation at 3 is insufficient

On \(n\equiv19\pmod{108}\) with \(n>106\), take rows \(2,4\) and columns \(0,2\). Offsets are \(10,34,82,106\) in row order. Exact valuations are (\(2,1\)) and (\(2,1\)). The row and column gaps are 72 and 24. Including diagonal gaps \(72\pm24\), every difference has prime support contained in \(\{2,3\}\). Both column-2 residuals are 1 modulo 4 and have valuation 1 at 3, so each has an additional inert prime of odd valuation. An additional inert prime cannot divide another cell because it would divide a difference. Therefore the full rectangle product and either column-0 anchor cofactor fail the two-square criterion, even though all three products pass at 3. At \(n=127\) the matrix is (\(117,93\)), (\(45,21\)), with private witnesses 31 and 7.

These results constrain a cycle selector with a prescribed anchor or row regime. They leave other anchors, low rows and the full representation question open.

Independent arithmetic replay checked modular order at levels 2–7, the positive rectangles at t = 3, 11, 51 by direct integer products and divisibility, and all six offset differences and the private witnesses at n = 127. The progression valuations were also checked directly from the residue class modulo 27.
