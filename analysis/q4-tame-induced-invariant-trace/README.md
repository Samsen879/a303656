Under the stated parabolic direct-image hypothesis, the no-factor-of-four comparison is valid for both Frobenius conventions. At either end of \(t=\lambda^2u^4\), the final twist \((1)\) multiplies the geometric Frobenius trace by \(1009^{-1}\) and the arithmetic Frobenius trace by \(1009\). The full-invariant comparison also holds in characteristic two. The generalized eigenvalue-one comparison used before horizontal subtraction can fail there.

### Native comparison and Tate convention

Write \(r=1/t\) and \(s=1/u\). For \(\lambda=1,11\), the equation \(s^4=\lambda^2r\) is Eisenstein over \(\mathbb F_{1009}((r))\). The extension has ramification degree four and residue degree one. It is tame and cyclic since \(540^2=-1\) in \(\mathbb F_{1009}\). The sheaf input is the prior descent identification of the scalar-extended coefficient with \(\pi_*\mathcal V\) for the actual parabolic sheaf \(\mathcal V\). With that identification, the generic local representation downstairs is \(\operatorname{Ind}_H^D V\), where \(H\subset D\) is the upstairs decomposition group. [SGA 4, VIII §5](https://grothendiecksga.com/read/sga4/en/VIII-5.html)

Let \(I\) be downstairs inertia. Since the residue degree is one, \(D=HI\). In the induced-function model, evaluation at \(1\) gives
\[
(\operatorname{Ind}_H^D V)^I \simeq V^{H\cap I}.
\]
The inverse sends \(v\) to the function \(f(hi)=h v\). This is well-defined exactly because \(v\) is fixed by \(H\cap I\). A representative of the downstairs Frobenius residue class can be **chosen** in \(H\). Evaluation intertwines that representative and its inverse. Other lifts give the same operators on full inertia invariants.

For the characteristic-zero unipotent comparison, after common wild invariants the cyclic shift \(T\) satisfies \(T^4=M^{\oplus4}\), with \(M\) the upstairs tame generator. On the downstairs generalized \(1\)-space, \(T\) is the unique unipotent fourth root of \(T^4\). Evaluation therefore identifies that space with the upstairs generalized \(1\)-space of \(M\). This step is stronger than the fixed-vector argument and uses division by four.

Arithmetic Frobenius acts on the \(2\)-power roots of unity by raising them to the \(p\)-th power. Geometric Frobenius is its inverse. These roots are unramified at the trait, so the twist commutes with taking inertia invariants. Thus a twist \((m)\) multiplies the trace of the \(n\)-th geometric Frobenius power on **both** sides by \(p^{-mn}\), and of the arithmetic power by \(p^{mn}\). For the native coefficient with its existing horizontal normalization, the final \((1)\) is applied once. Passing between Frobenius conventions means inverting the operator before taking its trace. [Deligne, *Weil I*, §§1.15 and 2.2](https://arxiv.org/abs/1807.10810)

### Counterexamples at the two boundaries

- **Residue degree two.** Take the unramified quadratic extension of \(\mathbb F_p((r))\) and an upstairs unramified line with geometric Frobenius \(3\). Downstairs the entire induced representation is inertia-fixed, with Frobenius matrix \(\left(\begin{smallmatrix}0&3\\1&0\end{smallmatrix}\right)\). With twist \((1)\), the upstairs trace is \(3/p^2\). The downstairs first trace is \(0\) and its second-power trace is \(6/p^2\). In general the residue-degree-\(f\) cycle gives trace zero for \(f\nmid n\), and \(f\) times the upstairs trace of power \(n/f\) for \(f\mid n\), with the same twist on both sides.
- **Characteristic two.** Keep the literal tame quartic geometry and induce a trivial \(\mathbb F_2\)-line. The downstairs tame action is the four-cycle \(C\), so \((C-1)^4=0\). Frobenius is the identity because \(p\equiv1\pmod4\). The generalized \(1\)-space has downstairs dimension four and trace \(0\), versus upstairs dimension one and trace \(1\). The full fixed space downstairs is still the diagonal line and has trace \(1\), as the induced-function proof requires.

### Exact matrix test

Take the upstairs matrices \(M=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) and \(F_g=\operatorname{diag}(3,3p)\). The relation \(F_gMF_g^{-1}=M^{1/p}\) gives geometric Frobenius. On the four induced sheets its blocks are \(F_gM^{252j}\), \(0\le j<4\), since \(\sigma^jF_g=F_g\sigma^{pj}\). The fixed space is one-dimensional, and the matrix test gives the twisted geometric and arithmetic traces \(3/1009\) and \(1009/3\).


Run `python3 -IB verify.py`. This verifies only the stated finite controls and does not enlarge the native project's proven coverage.
