# Track joint pivot Taylor carries through a three-digit deficit

A three-digit deficit can be counted by a linear, quadratic, and cubic coefficient packet in the two released pivot coordinates and the free coordinates. The first cross-pivot coefficient comes from the **quadratic Taylor term after eliminating both pivots jointly**.

### Joint transfer theorem

Let \(F=(F_1,F_2)\) and \(G\) be integral polynomials in free coordinates \(x\) and two pivot coordinates \(z\). On a fixed residue branch assume \(M=F_z\) is invertible modulo \(p\), for \(p\) odd. Use \(w=F\) as the two pivot coordinates. The unit minor gives a unique inverse \(z=\zeta(x,w)\) on the branch at every required precision.

Set \(k=\ell+3\), where \(\ell\ge1\), and impose
\[
F_i\equiv0\pmod{p^{\ell_i}},\qquad
G\equiv t\pmod{p^k},\qquad \ell\le\ell_i\le k.
\]
Fix an old free residue \(x=x_0\bmod p^\ell\) within a branch of depth at most \(\ell\). Evaluate the following jets at \((x_0,\zeta(x_0,0))\), with a specified representative of \(x_0\). Write \(g_0=G(x_0,\zeta(x_0,0))\). The old residue contributes only if \(t\equiv g_0\bmod p^\ell\). Put \(e=(t-g_0)/p^\ell\bmod p^3\).

Write the increments of \((x,w)\) as \(p^\ell D=p^\ell(u,c)\), with \(c_i\equiv0\bmod p^{\ell_i-\ell}\). Let \(H_{j,F}\) denote the degree-\(j\) Taylor term of \(F\), componentwise, and let \(B_{2,F}(V,W)=H_{2,F}(V+W)-H_{2,F}(V)-H_{2,F}(W)\). Define
\[
\begin{aligned}
V&=(u,M^{-1}(c-F_xu)),\\
W&=(0,-M^{-1}H_{2,F}(V)),\qquad h=G_zM^{-1},\\
L(D)&=DG\,V,\\
Q(D)&=H_{2,G}(V)-hH_{2,F}(V),\\
C(D)&=H_{3,G}(V)+B_{2,G}(V,W)
       -h\bigl(H_{3,F}(V)+B_{2,F}(V,W)\bigr).
\end{aligned}
\]
The exact test on \(D\bmod p^3\) is
\[
\boxed{L(D)+p^\ell Q(D)+p^{2\ell}C(D)\equiv e\pmod{p^3}.}
\]

Indeed, the first- and second-order original-coordinate increments are \(p^\ell V\) and \(p^{2\ell}W\). At third order the pivot correction is
\(-M^{-1}(H_{3,F}(V)+B_{2,F}(V,W))\). Substituting these three increments into \(G\) gives the packet. Terms of degree four and higher vanish since \(4\ell\ge k\). Thus the cubic term can contribute at \(\ell=1\), the quadratic term at \(\ell=1,2\), and the linear term suffices at \(\ell\ge3\).

For the two pivot directions \(V_i=(0,M^{-1}e_i)\), the coefficient of \(c_1c_2\) in \(Q\) is
\[
B_{2,G}(V_1,V_2)-hB_{2,F}(V_1,V_2).
\]
In the original target equation it appears at weight \(p^{\ell_1+\ell_2}\). This coefficient is unchanged by replacing \(G\) by \(G-\lambda F\) for a constant row \(\lambda\). The linear dependence on the released pivots changes under that replacement.

### Exact digit count and compression

Write \(D=D_0+pD_1+p^2D_2\) with fixed field representatives. Let \(E_j\) be the space of digits permitted at position \(j\), so pivot \(i\) is available there exactly when \(j\ge\ell_i-\ell\). Define
\[
A_0=L(D_0)+p^\ell Q(D_0)+p^{2\ell}C(D_0),\qquad
A_1=L(D_1)+p^\ell B_Q(D_0,D_1).
\]
Then the three exact tests are
\[
A_0\equiv e\pmod p,\qquad
A_1\equiv(e-A_0)/p\pmod p,\qquad
L(D_2)\equiv(e-A_0-pA_1)/p^2\pmod p.
\]
Each division is made after the preceding test passes. Each successful digit tuple corresponds to one original-coordinate residue on the branch.

A unit coefficient of \(L\) on \(E_0\) solves one coordinate at all three digits, giving \(p^{\sum_j\dim E_j-3}\) solutions per accepted old residue. If the first unit only becomes available at a later digit, enumerate the earlier passing prefixes and solve one coordinate at each subsequent digit. Even with \(L\equiv0\) on \(E_2\), the last carry can retain a unit: for a first digit with \(A_0\equiv e\bmod p^2\), the linear form on \(D_1\) is then \(L/p+\mathbf1_{\ell=1}B_Q(D_0,\cdot)\bmod p\), restricted to \(E_1\).

### Literal mixed-precision check at \(p=11\)

On \(x,y,z_1,z_2\equiv0\bmod p\), take
\[
F_1=(1+z_2)z_1+x,\qquad F_2=z_2,
\qquad (\ell_1,\ell_2,k)=(1,2,4).
\]
The pivot minor is a unit. With \(w_i=F_i\), the inverse is \(z_1=(w_1-x)/(1+w_2)\). Even the **linear** output \(G=z_1+x\) acquires the cross term
\[
G\equiv w_1-(w_1-x)w_2\pmod{p^4}.
\]
At \(x=0\), \(G=p\), and \(w_2=p^2b\), the required first pivot value is \(w_1=p+p^3b\). For \(b=1\), the literal choice \(z_1=11,\ z_2=121\) gives \(G=11\) and \(F_1=1342\).

The cross term can also change the fiber size. With the same pivots take \(G=z_1z_2+px^2\) and \(t=p^3\tau\). Writing \(x=pa,\ w_1=pc,\ w_2=p^2b\), the final digit is
\[
(c-a)b+a^2=\tau\bmod p.
\]
For \(b\ne0\), each \(a,b\) fixes one \(c\), giving \(p(p-1)\) field triples. For \(b=0\), there are \(p(1+\chi(\tau))\). The literal field counts at \(p=11\) are **121 for \(\tau=0\), 132 for \(\tau=1\), and 110 for \(\tau=2\)**. Each contributes \(11^8\) original residues modulo \(11^4\) from the unused digits and free \(y\). The nonsquare target \(2\cdot11^3\) is attained at \((x,y,z_1,z_2)=(0,0,22,121)\). On the exact slice \(F_1=F_2=0\), the output is \(px^2\), so that target has no solutions there.

Independently replay the exact normalized control at 11 with `python3 -I -S -B verify.py`.
