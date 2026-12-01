I found a **genuine affine–quadratic overlap** for two literal \(T=39929C\) anchors that cannot share a determinant-one trace. The construction gives an integral triangle of companions on an entire parameter progression. Its three quadratic norms multiply to a **negative nonsquare**. The remaining square class is exactly that of the negative anchor.

### Two-anchor construction

Use the primitive anchors \(\alpha_0,\alpha_1\) from rows \((644,20267)\) and \((695,564)\), with norms \(m_0>0>m_1\). Write \(M_i=|m_i|\) and \(\rho_i=-a_i/b_i\bmod M_i\) for \(\alpha_i=a_i+b_i\sqrt T\). The replay checks that \(\rho_0\not\equiv\pm\rho_1\bmod\gcd(M_0,M_1)\), so neither conjugation allows the earlier common determinant-one trace.

Let \(L=\operatorname{lcm}(M_0,M_1)\), take \(t\in L\mathbb Z\), and use centers
\[
(c_0,c_1,c_2)=(\rho_0,\rho_1,\rho_0+M_0)
\]
with anchor labels \(0,1,0\). Write \(\eta_i=t-c_i+\sqrt T\) and \(f_i=(t-c_i)^2-T\). Subscripts on \(\alpha_i,m_i\) below follow those labels. The affine companions and directed quadratic companions are
\[
\lambda_i=\frac{\bar\eta_i}{\bar\alpha_i},
\qquad
\beta_{ij}=\frac{\bar\eta_i\eta_j}{\bar\alpha_i}
\quad(ij=01,12,20).
\]
They are integral in \(\mathbb Z[\sqrt T]\). In the quotient by \((\bar\alpha_i)\), evaluation sends \(\sqrt T\) to \(-\rho_i\), and \(\bar\eta_i\) evaluates to \(0\).

The overlap is explicit:
\[
N\lambda_i=\frac{f_i}{m_i},\qquad
N\beta_{ij}=\frac{f_i f_j}{m_i}=m_j N\lambda_i N\lambda_j .
\]
Each quadratic companion shares one irreducible norm factor with each adjacent edge and with its corresponding affine companions. The three quadratic traces have distinct factor pairs. Their cycle gives
\[
\prod_{ij}N\beta_{ij}=\frac{(f_0f_1f_2)^2}{m_0^2m_1}.
\]
Since \(|m_1|\) is nonsquare, this is a negative nonsquare for **every** integer \(t\in L\mathbb Z\). Multiplying by \(m_1\) closes the square relation with positive sign.

### Exact scope of the overlap

For nonsquare \(T\), a quadratic \(U(t)\in\mathbb Q[t]\) has reducible \(U(t)^2-T\) exactly when, up to overall sign,
\[
U(t)=\frac{(t-a)(t-c)-Tb^2}{b(a-c)}
\quad\text{with }a,c,b\in\mathbb Q,\quad b(a-c)\ne0 .
\]
Indeed, a degree-two root of \(U^2-T\) generates \(\mathbb Q(\sqrt T)\). Choose it as \(a+b\sqrt T\) on \(U=\sqrt T\). The other root on that branch is \(c-b\sqrt T\), because their sum is rational. Comparing coefficients gives the displayed form. Its norm factors are the two distinct irreducible quadratics centered at \(a,c\).

Thus split quadratic overlaps with fixed \(|b|\) are graph edges, and affine norms can supply the vertices. Formal square relations require even incidence at every irreducible factor. The remaining constant parity is that of the anchor labels. It cannot give a negative square for these two anchors, whose absolute classes are independent.

At the actual specialization \(t=0\), the three vertex norms have private nonsquare blocks of **592, 597, and 601 bits** relative to one another and the anchors. The eight generators consisting of the two anchors, three affine companions, and three quadratic companions therefore have rank **5** in absolute square classes. Their three relation generators are exactly the three displayed affine–quadratic identities, all with positive sign. All tested norms are coprime to literal \(C\). **The original \(C\) remains UNKNOWN.**


`python3 -I -B check.py` independently verifies the specialization. This does not factor C.
