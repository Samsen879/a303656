**A literal catalog index-22 mod-\(11^3\) fibre has \(11^{11}\) roots mod \(11^5\), \(11^{14}\) roots mod \(11^6\), and no roots mod \(11^7\).** Inside it, a two-coordinate slice gives a native mixed-precision Smith example. Its two divided pivots leave \(11^3\) candidates. A remaining original row consumes one discarded digit, leaving exactly \(11^2\) solutions. The canonical pivot representative itself fails.

### Native mixed-precision slice

Set \(p=11\). Use catalog index 22, twist \(1\), gauge \(x_0=1\), and zero-based coordinates and rows. The rank-25 unit graph has free coordinates \(25,\ldots,31\) and residual rows \(14,15,26,27,28,29,30,31\). The replay pins and verifies an original sixth-layer point \(X_6\), and the full fibre in this result is \(X_3=X_6\bmod p^3\). Write \(h_0\) for the seven free coordinates of \(X_6\). [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Take the slice with free coordinates
\[
h=h_0+p^3\bigl(y_1e_{26}+(p+y_2)(e_{25}+5e_{26})\bigr),
\qquad y_1,y_2\bmod p^3.
\]
The raw graph is affine mod \(p^6\) because the physical weights are both three. Its divided pivot rows are
\[
F_{14}/p^4=64y_1+88y_2\bmod p^2,\qquad
F_{15}/p^5=5y_2\bmod p.
\]
After unit normalization they are \(y_1+7py_2\) and \(y_2\), on the box of depths \((2,1)\). The correction \(H=(7py_2,0)\) factors through that box and is strictly contracting. Thus the pivot residue is \((0,0)\), and its actual candidates are \(y_1=p^2z_1,\ y_2=pz_2\), with \(z_1\bmod p\) and \(z_2\bmod p^2\).

The remaining raw rows vanish on this fibre except for
\[
F_{27}=8p^5(1+z_2)\pmod{p^6}.
\]
Their affine image has size \(p\), so exactly \(p^2\) of the \(p^3\) pivot candidates are full solutions. Evaluating only the canonical pivot representative would miss every solution. The matched controls \(y=(0,-p)\) and \(y=(0,0)\) agree in original coordinates mod \(p^4\). The former is \(X_6\). The latter has no sixth-layer child. In the full original digit system, the replay constructs a left annihilator with row-27 coefficient \(1\) and carry \(8\).

### Exact larger-fibre count and obstruction

On the entire literal \(X_3\) fibre, write the seven free coordinates as \(h_0+p^3t\). Modulo \(p^6\) its residual is \(p^4At\). The first four rows of \(A\bmod p^2\), in order \(14,15,26,27\), are
\[
\begin{pmatrix}
10&64&104&84&46&55&37\\
55&0&110&33&55&66&55\\
97&40&25&31&65&87&108\\
66&72&33&53&32&24&107
\end{pmatrix},
\]
and the other four are zero. The clipped Smith exponents are \((0,0,0,1,2,2,2,2)\), so the residual image mod \(p^2\) has size \(p^7\). This leaves \(p^{21-7}=p^{14}\) sixth-layer points. Mod \(p^5\) the image has size \(p^3\) in a domain of size \(p^{14}\), giving \(p^{11}\) fifth-layer points.

At level seven the original row 29 is **\(4p^6\bmod p^7\) throughout the same graph**. The graph has degree at most two in \(t\) at this precision, since each free displacement is a multiple of \(p^3\). The 36 degree-two Newton nodes have unit factorials and certify the constant identity. Original Jacobian row 29 is zero mod \(p\), so the obstruction also persists under every top original digit. This closes the specified mod-\(p^3\) fibre.


### Replay

Run `python -B index22_smith_fibre.py`. The parent fibre is fixed modulo 11^3; no whole index-22 claim is made.
