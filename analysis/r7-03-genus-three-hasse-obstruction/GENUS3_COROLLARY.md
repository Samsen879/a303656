# Reusable rational-point corollary: two genus-three covers

Assume the independently certified new rank-one theorem for
\[
E_0/H:\ y^2=x^3+(11+37s)x,\qquad s^2=-11,
\]
and its saturation-safe rational-ratio classification:
for a finite nonzero point with \(x/a_0\in\mathbf Q\),
\[
x/a_0=1,\qquad a_0=(187-61s)/25.
\]
The actual rank certificate is supplied by the complete 8/4 ELS groups and the nonzero second pairing; the ratio classification is the separate p=7 formal-direction theorem.

## Theorem

For rational \(m,w\) satisfying
\[
w^2=3036m^4-6160m^2+3125,
\qquad m\in\mathbf Q^{\times2}\cup11\mathbf Q^{\times2},
\]
the only possibilities are
\[
(m,w)=(1,1),(1,-1).
\]

Consequently the smooth projective curves
\[
C_1:\ W^2=3036q^8-6160q^4+3125,
\]
\[
C_{11}:\ W^2=44450076q^8-745360q^4+3125
\]
have
\[
C_1(\mathbf Q)=\{(1,1),(1,-1),(-1,1),(-1,-1)\},
\qquad C_{11}(\mathbf Q)=\varnothing.
\]

This theorem does not assume that the original B+ theta square test holds. It is a separate rational-point classification on the two norm-selected covers.

## Proof

The forced H-square ideal descent applies to every rational point of the original quartic:
\[
\Gamma^2=(45+10s)-(44+10s)m^2,\qquad \Gamma\in H.
\]
If \(m=q^2\), set \(z=q\). If \(m=11q^2\), set \(z=sq\), so again \(z^4=m^2\). The exact map
\[
x=-(44+10s)z^2/k^2,\qquad
y=-(44+10s)z\Gamma/k^3,\qquad k=(3-s)/2,
\]
lands on \(E_0\). For finite \(q\ne0\), it is a finite point with nonzero abscissa. Its rational ratio is
\[
x/a_0=q^2\quad\hbox{or}\quad-11q^2.
\]
The ratio theorem forces it to be 1. The first case gives \(q=\pm1,m=1\); the second is impossible over \(\mathbf Q\). The original quartic then gives \(w=\pm1\).

At \(q=0\), both genus-three equations would require \(W^2=3125=5^5\), impossible over \(\mathbf Q\). The leading coefficients are \(3036\) and \(3036\cdot11^4\), neither a rational square. Hence the two points above infinity on either smooth model are conjugate over \(\mathbf Q(\sqrt{759})\), not rational. No rational point is omitted by the affine map.

Both degree-eight polynomials are squarefree. For the general form
\[
F_\epsilon(q)=3036\epsilon^4q^8-6160\epsilon^2q^4+3125
\quad(\epsilon=1,11),
\]
a nonzero derivative root satisfies
\(q^4=770/(759\epsilon^2)\), where
\(F_\epsilon(q)=275/759\ne0\); at \(q=0\), \(F_\epsilon(0)=3125\ne0\).
Thus these are indeed smooth genus-three hyperelliptic models after the standard projective completion.

The coefficients of the second curve are literal:
\(3036\cdot11^4=44450076\) and \(6160\cdot11^2=745360\).
Replacing \(m=11q^2\) with \(m^2=11q^4\) would produce a different, invalid branch.

## Controls and limitations

The four displayed points on \(C_1\) substitute exactly. The genuine point
\(m=4579/4223,w=\pm158778401/17833729\) on the original genus-one quartic lies outside both required norm squareclasses, so it is not a counterexample to this theorem.

This classifies two specific genus-three covers. It does not assert that the original genus-one quartic has only two rational points, and it does not prove A303656 in full.

