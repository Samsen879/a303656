# Shared 457-adic rotations at ordinary height

**A shared-factor construction gives \(\Omega(\log\log K)\) distinct primitive rotations on each #93 edge at ordinary height, with \(K=90L+O(1)\). It also gives a sharp obstruction to turning those rotations into a growing critical mesh with one carrier.** On the same infinite family, any fixed carrier, with arbitrary size and phase and chosen separately on each edge, gives at most two critical phases from the shared bank. The finite replay below has one critical phase on each edge at the same target.

### The common quadratic defect

Use the [public #93 lift](https://github.com/Samsen879/a303656/pull/93/files), take \(P=h+Vt\), \(t=(5y^2-hy+5+3h-E)/10\), \(Q_1=P+1+3i\), \(Q_2=P+3-y-(1+3y)i\), with \(A=9^L\), \(B=25^L\), \(D=12B-3A\), \(E=A+10B\), \(h=D-5\), and \(V=-3+i\). Put \(F=B-2A\), \(f_j=\bar VQ_j\), \(\Delta=h^2+20E\), and \(\alpha=\Delta-100+20(h+10)i\). The two quadratics have the exact identities
\[
\begin{aligned}
20f_1&=(10y-h)^2-(h+10+10i)^2+40F,\\
20f_2&=(10y-h+10i)^2-(h+10)^2+40F.
\end{aligned}
\]
For any Gaussian prime power \(\pi^e\) above a split rational prime \(p\ne2,5\), these give the following classification:
\[
\begin{aligned}
\pi^e\mid Q_1,\ \pi^e\mid Q_2
&\iff \pi^e\mid F,\quad \pi^e\mid y+1+i,\\
\pi^e\mid Q_1,\ \bar\pi^e\mid Q_2
&\iff \pi^e\mid F,\quad \pi^e\mid 5y-D-5i.
\end{aligned}
\]
Indeed, the differences \(f_2-f_1\) and \(f_1-\bar f_2\) are \(10i(y+1+i)\) and \(2i(5y-D-5i)\), respectively. Substituting the resulting linear congruence into \(f_1\) gives \(2F\) in either case. Thus the branch controls the orientation at the **actual** endpoints, including at prime powers.

### Growing primitive banks and the carrier cap

Take \(p=457\), \(\pi=21+4i\), and \(g=25/9\) in the \(p\)-adic units. Exact reduction gives
\[
g^3\equiv2+69p,\qquad g^{228}\equiv1+151p\pmod{p^2}.
\]
For each \(e\ge1\), there is one class of \(s\bmod p^{e-1}\) satisfying \(g^{3+228s}\equiv2\bmod p^e\). It follows by successive binomial lifting, and exactly one lift modulo \(p^e\) solves the next level. Choose \(p^e\le s<2p^e\) in the class and outside that lift. Then \(L=3+228s\asymp p^e\) and \(v_p(F)=e\). The same-orientation branch puts \(\pi^e\) on both endpoints with a single congruence on \(y\). Here \(p\nmid DE\), since \(D\equiv E\equiv21A\bmod p\).

To preserve primitivity, choose \(m\asymp\log e\) small enough that \(mM\le e\), where \(M=\operatorname{lcm}(1,\ldots,4m+1)\), and switch the powers \(0,M,\ldots,(m-1)M\). The elementary bound \(M\le 2^{4(4m+1)}\) follows by bounding each dyadic lcm quotient by the corresponding central binomial coefficient.

- At every odd \(\ell\le4m\) dividing \(DE\), the norm-one rotation \(\bar\pi/\pi\bmod\ell\) has order dividing \(\ell-1\) or \(\ell+1\). All selected switches are therefore the identity there, and the raw chords are primitive.
- At any larger \(\ell\mid DE\), a nonidentity switch can make a chord vanish for at most two residues of \(y\bmod\ell\). A coordinate of the rotated chord has nonzero quadratic coefficient because its leading Gaussian coefficient is \((\omega-1)V/2\), with \(V\) a unit modulo \(\ell\). Across both edges at most \(4m<\ell\) residues are excluded. Parity follows from \(10\mid y\) and the odd switch norms.

The CRT period is at most \(10p^e\operatorname{rad}(DE)=O(p^eB^2)\). This is exponentially smaller than the #93 parameter window \([13Y/16,7Y/8)\), with \(Y=2^{K/4}\) and \(K\) a multiple of four within \(O(1)\) of \(90L\). The usual expansion \(S=(5/2)y^4+O(By^3)\) gives \(2^K\le S<2^{K+1}\) and \((25B)^{16}\le n\le A^{32}\) for sufficiently large \(L\).

The resulting \(2m\) numerical \(q\)'s can all be distinct. For different nonnegative exponents \(k\), their polynomials in \(y\) have different quartic coefficients \((5/2)(1-\Re((\bar\pi/\pi)^k))\). At equal \(k>0\) the two edges differ in the cubic coefficient since \(Q_2-Q_1=iV(y+1+i)\) and \((\bar\pi/\pi)^k\) is nonreal. At \(k=0\) the two raw \(q\)'s are \(5\) and \(5(1+y^2)\). Excluding the \(O(m^2)\) roots of these differences still leaves a CRT representative in the window.

**The critical-band obstruction is independent of carrier size.** On either edge, a fixed carrier translates all switch phases by the same angle. For \(0\le k,k'\le e\) with \(k\ne k'\), their circular separation is at least \(2p^{-e/2}\). This follows because \(\operatorname{Im}(\pi^{|k-k'|})\) is a nonzero integer. Even allowing the enlarged signed menu \(-e\le k\le e\) gives separation at least \(2p^{-e}\asymp K^{-1}\). At the actual height,
\[
q/S=1+D_j/S-\sqrt{1+2D_j/S}\cos\phi
\]
puts the critical band in two arcs of width \(O(K^{-2})\). Each arc therefore holds at most one switch phase per carrier. A growing critical count from this bank requires a growing number of carrier phases. More generally, the same argument applies to an oriented box of split switches of total norm \(U=o(K^4)\), since cancelling the common factors gives phase separation at least \(2/\sqrt U\).

### Native positive and negative replay

At \(L=3,\ K=300,\ y=30742894854893509959140\), the split carriers \(6795-2i\) and \(16974-5i\) give two different primitive critical seeds at one ordinary-height target. Switching the shared \(21+4i\) into either carrier still gives an integral primitive chord on that same target, and both chords leave the critical band.

Run `python3 verify.py` without optimization for the finite replay. The construction does not assert an unbounded number of critical phases from one carrier, or a representation for a prescribed target.
