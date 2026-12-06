# Collision content of rotated primitive isotropic witnesses

The algebra applies over odd composite moduli with unit-norm-denominator rational rotations, including every truncated prime-power component. This follows the slice obstruction in [#1181](https://github.com/Samsen879/a303656/pull/1181). It supplies no nontrivial factor of the literal cofactor C.

**For two rational rotations of the original three-square witness, the common HNF content is exactly one linear projection of that witness.** A third rotated witness can increase the valuation at a detected prime, but it cannot introduce prime support absent from all three pairwise collisions. On literal \(C\), this rules out the entire family of relative rotations about a coordinate axis with invertible quaternion norm and unit rotation parameter. The explicit mixed-axis triple below also returned no factor. \(C\) remains **UNKNOWN**.

### Exact collision formulas

Let \(N\) be odd, let \(v\) be a primitive ternary vector with \(v\cdot v=N\), and let \(v_i=q_i vq_i^{-1}\), where each quaternion \(q_i\) has norm coprime to \(N\). Rational coordinates are reduced modulo \(N\) using their unit denominators. Write \(\bar q_iq_j=a_{ij}+U_{ij}\) and \(s_{ij}=U_{ij}\cdot v\). Then
\[
\begin{aligned}
\gcd(N,\text{all }2\times2\text{ minors of }[v_i,v_j])&=\gcd(N,s_{ij}),\\
\gcd(N,v_i\cdot v_j)&=\gcd(N,s_{ij}^2),\\
\gcd(N,\det[v_i,v_j,v_k])&=\gcd(N,s_{ij}s_{ik}s_{jk}).
\end{aligned}
\]

For the pair formula, undo the first rotation and write \(q=a+U\), \(w=qvq^{-1}\), \(s=U\cdot v\). Modulo \(N\), \(v^2=0\), so \(vqv=-2sv\) and \(vw=-2svq^{-1}\). Right multiplication by \(q^{-1}\) preserves coordinate content, hence the scalar and vector parts of \(vw\) jointly generate \((s)\). The scalar part is \(-2s^2/N(q)\). At a prime dividing \(s\), it vanishes one or more digits deeper than \(s\), until the modulus is exhausted. At a prime where \(s\) is a unit, a vanishing cross product would make the primitive isotropic vectors proportional and force their dot product to vanish. Thus the vector part alone has the asserted content.

For the triple formula, work over each \(\mathbb Z/p^e\mathbb Z\) dividing \(N\). Complete one primitive isotropic vector to a hyperbolic pair and a perpendicular vector of norm \(-1\). In this basis the isotropic equation is \(2AB=D^2\), and every primitive point is a unit multiple of \((h^2,k^2/2,hk)\) with \((h,k)\) primitive. The pairwise minors have the content of \(h_i k_j-h_j k_i\). The determinant of three such columns is, up to a unit, the product of the three brackets. This proves the equality at full truncated prime-power depth.

On literal \(C\), all three coordinates of the reconstructed \(v\) are units. For an axial relative quaternion \(a+b e_j\) of invertible norm, the pair content therefore equals \(\gcd(C,b)\). A unit \(b\) gives no block. A nonunit \(b\) supplies the block directly, before forming either witness or taking an HNF.

**A quaternion norm that is a unit does not make its axis a norm-one direction.** If \(v\cdot U\equiv0\bmod d\) and \(U\cdot U\) is a unit, the perpendicular-plane argument gives a square root of \(-U\cdot U\) modulo \(d\). It gives a square root of \(-1\) when \(U\cdot U\) is a unit square. The negative control below detects the inert prime \(7\) using an axis of norm \(5\).


Run `python3 -I -S -B verify.py` for the literal three-witness control and exact composite-modulus checks at 27, 125, 243 and 35.
