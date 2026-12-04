# Gap-24: growing-edge fan unions and an aperture limit for separate costs

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Retains the original fixed-13 geometric subset and builds on [the common Farey completion #3647](https://github.com/Samsen879/a303656/blob/2359c0fc5578608065d716f7e6938f33a4142757/analysis/gap24-joint-adjacent-farey-fan/README.md).

The joint fan method extends to growing primitive edges, but its positive cost budget has a sharp coverage limit. At primitive norm \(B=X^{9/20}\), I obtain a disjoint union of fans with edge lengths \(S\asymp X^{1/50}\), total aperture \(\asymp X^{-17/200}\), and original fixed-\(13\) geometric contribution
\[
 O_{C,\epsilon,\xi}\!\left(Ha_vX^{-1/150+\xi}\right).
\]
For this family, wedges centred on the short edges have the same cost order. More generally, any union paid by the present joint-chart costs, using edges of length at least \(S_0\), has angular measure
\[
 \boxed{\displaystyle O\!\left(\frac{X^{3/8}}B\,S_0^{-1/4}\right).}
\]
The construction approaches this bound up to an arbitrarily small power loss. The barrier is for the positive costs of the method, even with overlaps allowed.

### Growing-edge completion

Let \(e\) be a primitive edge of length \(S\), choose \(u\) with \(\det(e,u)=1\) and \(\|u\|\asymp R\), and take \(J\) adjacent cells from \(u\) to \(u+Je\), with \(JS\ll R\). In the common chart
\[
 r=wu+te,\qquad 0<t<Jw,\qquad P=B/R,\qquad w\asymp P,
\]
the exact primitive norm is
\[
 Q=w^2\|u\|^2+2wt\langle u,e\rangle+t^2S^2.
\]
Thus the fan aperture is \(\asymp J/R^2\). At fixed \(w\), the actual norm shell and hard physical-coordinate prefix give interval cuts in \(t\).

For a top row \(\ell e+bu\) and bottom gcd fibre \(d\mid24\), the determinant equation is \(w\ell-tb=k=24/d\). Before CRT normalization the literal endpoint is
\[
 F_\pm=-\frac{k\langle e,r\rangle}{Q}
       \pm\frac{w}{\sqrt Q}\sqrt{4m+48-d^2Q-k^2/Q}.
\]
On a compatible sheet modulo \(M=216\cdot13^2\), completion in \(t\) retains the shared local lift \(p^a\mapsto p^{a+v_p(M)}\) for \(p^a\Vert w\). The inverse coefficient is proportional to \(hk\bmod p^a\). The complete bound is therefore \(O_M(\tau(w)\sqrt{w(hk,w)})\), with no growing edge factor in the CRT modulus. [Composite-modulus Weil bound](https://link.springer.com/article/10.1007/s40687-025-00544-4)

The smooth part of \(F_\pm/(Mw)\) has second \(t\)-derivative \(O(YS^2/B^3)\), where \(Y=\sqrt X\). A single completion across the fan consequently uses
\[
 O\!\left(J\left(1+\frac SR\sqrt{hY/B}\right)\right)
\]
tangent blocks. The signed nonzero Fejér harmonics at each physical endpoint are bounded by this completion. With \(W=H/Y\), the full support budget, including the guard zero mode and the physical interval length, is
\[
 X^\xi J\left(
 \frac{WP^2}{B}+\frac{P^2}{K}
 +P^{3/2}\left(1+\frac SR\sqrt{KY/B}\right)
 \right).
\]
The guard value at an integer is \(1\), so literal endpoint atoms are included. The estimates hold at the two real levels on each ray of the original four-disk average. The original signed Brun coefficients enter the geometric sum unchanged, and their absolute envelope is applied after the support estimate. This gives the stated bounds for both original phases and every real start. [Vaaler’s endpoint approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

### Packing, cost, and a matching family

The two \(K\)-dependent costs balance at \(K\asymp B^{2/3}R^{1/3}S^{-2/3}Y^{-1/3}\). Their minimum scale per fan is
\[
 J B^{4/3}Y^{1/3}S^{2/3}R^{-7/3}.
\]
Dividing by the aperture gives a cost density of order \(B^{4/3}Y^{1/3}(S\rho)^{1/3}\), with \(\rho=S/R\).

For dyadic \(S,R\), all fans of a fixed edge lie within \(O(1/(SR))\) of that edge. There are \(O(S^2)\) primitive edges of this length. The measure of a union in that dyad, under a total cost budget \(O(H)\), is therefore at most
\[
 O\!\left(\min\{\rho,\ A_*^{4/3}(S\rho)^{-1/3}\}\right),
 \qquad A_*=X^{3/8}/B.
\]
Summing over dyadic \(R\) gives \(O(A_*S^{-1/4})\), and summing over \(S\ge S_0\) proves the boxed barrier. The packing bound counts the union, so overlapping copies cannot increase it. In addition, on an overlap of two charts for the same physical CRT row, the normalized endpoint phase is the parameter on the same affine lattice \(A_0+M\mathbb Zr\), modulo integers. The two chart copies therefore carry the same guard phase.

For a matching power-scale construction, take all primitive edges of length \(\asymp S=X^{1/50}\) in a fixed interior angular sector. For each edge, shift \(u\) by multiples of \(e\) until its parallel component lies in \([R,R+S)\), with \(R=X^{1/10+\eta}\) and \(0<\eta\le1/100\). Take \(J=\lfloor R/S\rfloor\). The fans are disjoint because their distances from their edges are \(O(1/(SR))\), while the edge separation is \(\gg S^{-2}\). Their aggregate aperture is \(\asymp S/R=X^{-2/25-\eta}\). Summing the budget gives \(O(Ha_vX^{-4\eta/3+\xi})\), with the other costs smaller. The example above uses \(\eta=1/200\). At this packing scale, a wedge centred at \(e\) with determinant width \(O(B/R)\) covers the full fan and has the same optimized cost order.

### Native replay

I verified 32 growing-edge matrices across two edges, the first and last cells, both phases, and both radial branches. The following constants reproduce the controls:

- Set \(N=M\), \(n=N^{12}\), \(J=N^{51}\), \(X=27N^{600}\), and \(H=9N^{400}\). Use \((e,v)=((n,2n+1),(1,2))\) or \(((2n+1,3n+2),(2,3))\), and \(u=Je-v\).
- Use primitive bottom seeds \(r_0=(5,3)\) and \((1,245)\). Their respective top seeds for phases \(73,181\) are \((2403,1437),(63,33)\) and \((13,3161),(233,57061)\).
- For the first or last cell set \(f=0\) or \(1\), \(j=f(J-1)\), and \(w=c_wN^{207}/(1+f)+\det(e,r_0)\), with \(c_w=3,2\) for the two edges. Start \(t\) at \(jw+\lfloor w/3\rfloor\), adjust to \(t\equiv\det(r_0,u)\pmod M\), and advance by \(M\) until \((t,w)=1\).
- Solve the displayed \(b\)-progression using the transformed top seed. Take the first representative at or above each of \(\pm c_bN^{237}/(1+f)\), with \(c_b=4,2\) for the two edges.

The checks give determinant \(24\), \(m\equiv\alpha\bmod216\), \(v_{13}(4m)=1\), and \(X/3\le m-H\le m\le X\). The starts \(m-H\) and \(m\) give the literal upper and lower atoms. The second edge with \(r_0=(1,245)\) also gives a full \(3^5\)-to-\(3^8\) lift. In both phases, local entries \(j=0,9\) have the same reduced \(t\bmod3^5\) but different inverse phases.

A larger total aperture would require a bound beyond these per-fan costs, such as cancellation between distinct physical rows in different edge families. No full-shell or spectral conclusion is made. Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out` for independently reconstructed native endpoints, shared prime lifts and exact exponent checks.

