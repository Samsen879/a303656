# A ramified-three obstruction for the native H91 c128 family

## Proof layers

The exclusion applies to
\[
c=\frac{128+3441k}{143+3441k},\quad k\ge0,\qquad
n=E+S(t_0+T_0j),\quad j\ge0,
\]
with the original frozen \(E,S,t_0,T_0\) and \(C=10079\cdot1439\cdot90227\). It concerns the pullback of
\[
\Phi(T)=\frac{G(T)}{10000\cdot1621C^2T^4},\qquad
G(T)=T^8+356T^6+49286T^4+356T^2+1.
\]

For \(T=T_n\) and \(X=(T+T^{-1})/2\), the exact interpolation is
\[
\rho=\frac{T+c}{cT+1},\quad s=\rho+\rho^{-1},\quad
\Delta=1-cs+c^2,\quad J=s^3-2s,\qquad
a=\frac{s-2c}{\Delta J},\quad b=a(s^2-1)-\frac{1-c^2}{\Delta}.
\]
The identities \(\rho^4=J\rho-(s^2-1)\) and \(T\rho=((s-2c)\rho-(1-c^2))/\Delta\) give \(h(\rho)=T\) for \(h(U)=aU^3+b/U\). Conjugation gives \(h(\rho^{-1})=T^{-1}\).

For a root \(z\) of \(G\), set \(u=z^2\), \(B_0=\mathbf Q(u)\) and \(E_0=\mathbf Q(\sqrt{10},z)\). The squarefree quartic fibre \(U^4-(z/a)U+b/a\) must split into conjugate factors if the pullback is a relative norm. Matching the coefficients of the two monic quadratic factors forces
\[
R(r)=r^3-4(b/a)r-u/a^2=0,\qquad r/11\in E_0^{\times2}.
\]
The biquadratic square-class kernel from \(B_0\) to \(E_0\) is \(\{1,10,u,10u\}\). At the simple place \(u=30\) above \(37\), both \(10\) and \(u\) are squares and \(R\) has exactly one simple residue root. A quadratic conjugate pair would give two roots there, so \(r\in B_0\). At \(u=6\) the unique residue root \(32\) excludes the classes \(11\) and \(110\). This leaves \(r=11\delta u\,w^2\), with \(\delta\in\{1,10\}\) and \(w\in B_0^\times\). The complete local positive controls at \(31\) and \(37\) still pass. [Frozen quartic criterion and local controls](https://github.com/Samsen879/a303656/pull/3462/files)

At \(3\), choose \(\sqrt{-11}\equiv5\bmod9\) and set \(\alpha=-178+40\sqrt{-11}\). Then \(v_3(\alpha+2)=1\) and \(v_3(\alpha-2)=0\). The quadratic \(U^2-\alpha U+1\) gives a ramified place of \(B_0\) with residue field \(\mathbf F_3\) and \(u\equiv-1\). Write \(\epsilon=1-c\) and \(N_c=2cX+1+c^2\). The identities
\[
s=2+\frac{2\epsilon^2(X-1)}{N_c},\qquad
\Delta=\frac{\epsilon^2(1+c)^2}{N_c}
\]
give \(\epsilon a\equiv1/2\) and \(b/a\equiv-1\bmod3\). The reduction of \(R\) is \(Y(Y^2+4)\), whose only root in \(\mathbf F_3\) is zero. Consequently
\[
\frac{r}{11\delta u}
 =\frac{a^{-2}}{11\delta(r^2-4b/a)}
\]
has nonsquare unit residue \(2\) after removing the square \(a^{-2}\), for either \(\delta\).

This is a **function-field obstruction**. The actual frozen integer cofactor has \(V_j\equiv2\bmod3\), and \(x^2=V_j+11\) lifts from a simple root modulo \(3\) to give a local norm with \(y=1\). The integer norm and tenth witness remain open.

## Exact cold replay

Save the two pinned inputs alongside `replay.py`. These commands only read public GitHub files. Once the files are present, `python3 -I -B replay.py` runs offline. [Original Pell source](https://github.com/Samsen879/a303656/blob/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py) · [Protected control fixture](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py)

```sh
curl -fsSLo h91_crossphase.py 'https://raw.githubusercontent.com/Samsen879/a303656/8533b1f43f34666b5a2f88700a3ab332e9ac614f/analysis/analysis/h91_kernel_gap_five_halves_wave199/h91_crossphase.py'
curl -fsSLo h91_first_joint_odd_veto.py 'https://raw.githubusercontent.com/Samsen879/a303656/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py'
python3 -I -B replay.py
```

The fixture checks the **nine** positive offsets \(0,1,5,13,16,17,18,26,29\) for \(N=5W-25\). The **47** negative gates are the sixteen \(N+j\) gates at \(j=24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44\), and the thirty-one \(2N+j\) gates at \(j=-31,-27,\ldots,89\). The literal **\(e=73\)** read is \(2N+73\equiv4259\cdot4017\pmod{4259^2}\).
