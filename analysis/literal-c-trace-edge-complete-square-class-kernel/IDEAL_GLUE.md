# Common determinant trace and ideal gluing

**Two anchors do share square-class support by construction.** For literal \(T=39929C\), the anchors \((663,13336)\) and \((727,19215)\) admit a common trace at determinant \(1\). Their primitive companion norms have opposite signs and a **1,013-bit common factor**. The shared factor cancels in their quotient, leaving the square class of the anchor-norm ratio. That ratio does not give a norm-\(-1\) element.

The ideal-intersection calculation gives two further exact results:

- At determinant \(1\), the 14 primitive anchors have exactly **three compatible pairs**, up to simultaneous conjugation. The pairs are disjoint, so no triple glues.
- To glue all 14, the least positive determinant is **\(11940925841831587860\)**. Every allowable determinant is even, regardless of how the anchors are conjugated. In particular, no divisor of the odd residual \(r\) suffices.

### Ideal intersection and the sign obstruction

For a primitive anchor \(\alpha_i=a_i+b_i\sqrt T\) of norm \(m_i\), put \(M_i=|m_i|\) and \(\rho_i=-a_i/b_i\bmod M_i\). The inverse exists because \(\gcd(b_i,m_i)=1\). In \(\mathbb Z[\sqrt T]\), the ideal \((\bar\alpha_i)\) is the kernel of evaluation at \(\sqrt T=-\rho_i\). Both ideals have index \(M_i\), so this identification also holds in the nonmaximal order.

After choosing conjugations \(\epsilon_i=\pm1\), a common element \(x+k\sqrt T\) must satisfy \(x\equiv k\epsilon_i\rho_i\bmod M_i\). Put \(g_{ij}=\gcd(M_i,M_j)\). Generalized CRT gives the exact determinant condition
\[
k_0\mid k,\qquad
k_0=\operatorname{lcm}_{i<j}
\frac{g_{ij}}{\gcd(g_{ij},\epsilon_i\rho_i-\epsilon_j\rho_j)}.
\]
The intersection has lattice basis \((L,0),(x_0,k_0)\), where \(L=\operatorname{lcm}_i M_i\) and \(x_0\) is the least CRT representative at \(k_0\). The compulsory even factor already follows from \((644,20267)\) and \((727,19215)\): both moduli are divisible by \(8\), with roots \(7\) and \(5\bmod8\). Neither relative sign permits odd \(k\).

For a glued element \(\xi=x+k\sqrt T\), the companion \(\beta_i=\xi/\bar\alpha_i\) lies in the order and has determinant \(k\) against its anchor. Its norm is \(F/m_i\), where \(F=x^2-Tk^2\). Thus two companion norms have gcd \(|F|/\operatorname{lcm}(M_i,M_j)\), and their quotient has square class \(m_j/m_i\). This is actual shared endpoint support.

There is also a **formal obstruction for arbitrary nonconstant rational affine trace parameters** in this construction. Write a companion norm as \(k_i^2(u_i(t)^2-T)/m_i\), with \(u_i(t)=a_i't+b_i'\) and \(a_i'\ne0\). The monic irreducible quadratic associated to \(u_i(t)^2-T\) coincides with another one exactly when their affine traces agree up to sign. A square-magnitude product in \(\mathbb Q(t)\) must therefore use each such class to even parity. The remaining constant square class comes from the anchor norms, whose absolute classes are independent. Hence these affine identities cannot generate \(-1\).

For the actual integer specializations, I checked the least CRT representative of each of the three unit-determinant pairs and the unique minimum-determinant glue of all 14, up to conjugation. Each of their four \(F\)'s has a private nonsquare factor relative to the anchors and the other three values. All four are coprime to literal \(C\). Thus there is no negative-square relation in these specialized groups either. **Literal \(C\) remains UNKNOWN.**


Run `python3 -I check_glue.py` with the standard library for the complete CRT determinant replay, verified four common representatives, and exact independent square classes. This is the literal finite family and affine formal obstruction described above, not a broader C verdict.
