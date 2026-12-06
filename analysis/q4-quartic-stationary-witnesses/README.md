# Exact quartic-field stationary witnesses and sparse radial screen for Q4

Finite arithmetic follow-up to #2557. The two scripts run on the four literal phase addresses and do not assume containment of any global representation. The local spectral interpretation below uses the stationary-phase decomposition and its normalized Morse-plus-Fourier return; the finite arithmetic is verified separately. No global common-stalk conclusion is asserted.

### Native quartic-field witnesses

Keep $p=1009$, the original eighteen entries $A_i$, and $w=\pm16\cdot303d$ for $d=1,11$. Take $Z=d(1+\theta)$ with $\theta^2=11$. The replay below supplies active roots in two groups. In the first group the roots are $r_i\in k_2$. In the second they are $t r_i$ with $t^2=\nu$ nonsquare in $k_2$. Their squares are exactly $303(Z+dA_i)/w$. The first group supplies the phase $-1$, the second has zero sum, and the two derivative sums vanish separately.

Writing the quadratic coefficient as $h=-(H_S+tH_N)/4$, the two unscaled witnesses have
$
N_{k_2/\mathbb F_p}(H_S^2-\nu H_N^2)=684,\ 910,
$
both nonsquare. Thus $h$ is nonzero and nonsquare in $k_4$. Frobenius exchanges the radial points $Z,Z^p$. Its square returns to $Z$ and complements a nonzero active row, giving a cycle of four distinct label packets. All roots return after four steps. The normalized Morse and Fourier Gauss factors give return scalar $\chi_{k_4}(h)=-1$. Consequently the packet has characteristic polynomial $(X^4+1)^M$, where $M$ is the actual microscopic label count. 
| Original phases | Active positions | Lower multiplicity of each primitive eighth root |
|---|---:|---:|
| 812, 860 | 18 | 927712935936 |
| 197, 149 | 16 | 64925062108545024 |

### Sparse exact controls


For three active positions, put $X,Y,W$ equal to the three squared phase terms. The norm of the phase equation is
$
P=\bigl(D^2+W-4XY\bigr)^2-4D^2W,\qquad D=\tfrac14+W-X-Y.
$
A nonrational smooth critical point gives a multiple root. At such a point two different sign choices cannot coincide: a two-sign collision would force equality of two of the linear squared terms, hence a rational coordinate. A nonrational critical root would therefore force $P$ to be a scalar times an irreducible quadratic squared. The replay checks all $1{,}410{,}048$ choices per sign. There are zero such squares. With two active positions the phase norm has degree at most two, which already rules out a nonrational multiple root.

At a rational smooth critical point with at most three active positions, all active roots are split. Two nonsplit terms could cancel in the value equation, but their different reciprocals prevent cancellation in the derivative equation. Thus return over $k_2$ has sign $+1$ on the smooth sparse sector. At a cluster, a cancelling nonsplit pair and one split term can give a negative return. If the nonsplit pair has squared term $H$ and gaps $x,y$, and the split term has gap $z$, the return sign is
$
\chi_p\!\left(\frac{1}{4z^2}-H(1/x-1/y)^2\right).
$
The exact census below works in units of $J=36^{14}$. Scaling by $11$ swaps the $+1,-1$ counts and preserves the $i,-i$ counts. On the larger rational-radial sector all roots split over $k_2$, and the normalized return is a sign, so $F^4=1$ regardless of support. This is the smaller exponent that remains available for a global piece **if** its actual reflection projection satisfies the confinement.



### Replay

Run `python3 -I -B eighth.py` and `python3 -I -B sparse.py`. The former verifies the exact split/non-split stationarity conditions, nonsquare curvature norms and positive microscopic counts. The latter enumerates all three-active quartic cases and replays sparse weighted traces. It is not a complete local census. In particular, testing only the radial degree does not remove the new nonsplit witnesses.
