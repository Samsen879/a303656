**The literal catalog index-7 seed has no \(11\)-adic lift in the fixed evaluator.** The earlier parent partition is exhaustive, and both remaining branches are now excluded. For the rank-zero \(m=7\) branch, I traced the \(8z^3\) carry to four terms of the original convolution. The identity holds on the larger ninth-layer chart, before imposing the norm-pair condition.

### Where the cubic comes from

Set \(p=11\). Use \(k=(1740,1722,1688,1362)\), twist \(1\), gauge \(x_1=1\), and zero-based original rows. On the unreduced ninth-layer chart of #427, write \(r=R+f(s,W)\) and \(z=V+g(s,W)\). Keep \((s,W,I,J,r)\) fixed. Increasing \(z\) by one moves the five physical free coordinates \(27,\ldots,31\) by
\[
p^3\delta(s),\qquad \delta(s)=9\bigl(8,-5,5-4p(10+7s),0,1\bigr).
\]
This follows directly from \(T=9(pV-10-10s-3s^2)\) and \(d=4(pR-(5+5s)W-(10+7s)T)\). [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Ninth-layer chart #427](https://github.com/Samsen879/a303656/pull/427)

Introduce a formal displacement \(t\delta(s)\) in the free coordinates and solve the original 27 regular equations in \((\mathbb Z/121)[t]/(t^4)\). For the literal evaluator let \(A_i,B_i,C_i\) be its convolution coefficients. Original row 28 is
\[
F_{28}=[T^{29}](AB-C^2)=\sum_{i=13}^{16}(A_iB_{29-i}-C_iC_{29-i}).
\]
The four contributions to its \(t^3\) coefficient are:

| \(s\) | \(i=13,14,15,16\), mod 121 | Sum mod 121 |
|---|---|---:|
| 0 | \(99,68,119,44\) | \(88\) |
| 1 | \(11,57,97,44\) | \(88\) |

Since \(t=p^3z\), the cubic coefficient is \(88p^9=8p^{10}\bmod p^{11}\). This is the precision saving: **the cubic coefficient requires the literal implicit jet only mod \(p^2\)**. The full ninth-layer chart has weights \((1,2,4,4,4,3)\) on \((s,W,I,J,r,z)\) and weighted degree at most ten mod \(p^{11}\). Thus the coefficient of \(z^3\) is at most affine in \(s\), and higher \(z\)-powers vanish. The two jets determine the cubic term, including zero cubic coefficients for rows 29–31. The 158 lower Newton nodes with \(z\le2\) certify the remaining terms. The resulting identity on the unrestricted chart is
\[
(F_{28},F_{29},F_{30},F_{31})\equiv p^{10}(8z^3,0,0,0)\pmod{p^{11}}.
\]

This replaces the 1,380 separate norm-pair node checks with **158 graph evaluations and two mod-121 jets**. The original-coordinate controls include a point failing only row 28, a matched point also failing row 14, and a point on the larger chart with \(z=0\) and zero row-28 carry. The last point fails the earlier norm equation in row 15.

### Exhaustive coverage of the literal seed

There are \(p^5\) mod-\(p^2\) parents because the original Jacobian has rank 27 in 32 coordinates and the first digit system is compatible. Write their free digits as \(a=(a_0,\ldots,a_4)\), \(u=a_0+a_1-3a_4\), and \(\ell=a_2+2a_3-5a_4-3u-7\). The third-layer coefficient packet forces \(\ell=0\). The displayed `old_parent` map in the replay parametrizes this entire hyperplane: recover \(x=u\), \(s=a_3\), \(m=a_1+3x-5-2s\), and \(e=a_4-2m\).

At level four, row 29 forces \(e=0\) and row 15 then forces \(xm=0\). On \(\ell=0\) the next-digit image is the row-14 axis for \(x\ne0\) and zero for \(x=0\). The replay checks the remaining rank-zero row-14 condition. This gives exactly \(121+110=231\) parents at level four. [Earlier fourth-layer certificate #394](https://github.com/Samsen879/a303656/pull/394)

The later entries use the previously checked exact transitions on those two disjoint strata. At level five only \(m=0,7\) remain on the rank-zero side, alongside all 110 rank-one parents. At level six \(m=0\) fails and 77 rank-one parents remain. At level seven only \((x,Z)=(5,4)\) remains on the rank-one side, across all eleven \(s\). Both lines reach level eight. At level nine only \(s=7\) remains on the rank-one side, and its row-31 obstruction closes it at level ten. All eleven \(m=7\) parents reach ten and fail at eleven by the cubic above. [Rank-one fifth and sixth transitions](https://github.com/Samsen879/a303656/pull/397), [rank-one seventh transition](https://github.com/Samsen879/a303656/pull/410), [rank-zero ninth transition](https://github.com/Samsen879/a303656/pull/427), [rank-one ninth transition](https://github.com/Samsen879/a303656/pull/426)

| Level \(e\) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Literal mod-121 parents reaching \(11^e\) | 161051 | 14641 | 231 | 132 | 88 | 22 | 22 | 12 | 11 | 0 |

This closes the literal seed for the stated \(k\), twist and gauge. It gives no exclusion for other catalog seeds or for the integer conjecture.


### Replay

Run `python -B index7_cubic.py`. The later ledger transitions cite the earlier checked certificates; this replay independently checks the entry partition, new cubic jet and original controls.
