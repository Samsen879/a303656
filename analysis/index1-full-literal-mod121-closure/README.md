# Classify and exhaust one full native mod-121 parent

**The closed 121-parent plane is exactly the set of mod-\(1331\) parents that reach \(11^7\), but the literal mod-\(121\) fibre has \(11^5=161{,}051\) genuine mod-\(1331\) parents.** There are 2,420 additional parents that reach \(11^6\). A single original-row cubic veto excludes all 2,420 at \(11^7\).

### Exact lower-digit classification

Use catalog index 1, twist \(1\), gauge \(x_2=1\), and zero-based rows and coordinates. Set \(p=11\). The literal mod-\(121\) parent has free coordinates \(h_2=(114,0,41,33,44)\). On its unit graph write
\[
h=h_2+p^2\tau,\qquad
\tau=(0,2,3,8,6)+(X,Y,0,0,0)+rK+sE+tW,
\]
where \(K=(2,7,1,0,0)\), \(E=(7,4,0,1,0)\), \(W=(1,1,0,0,1)\). These five directions form a basis over \(\mathbb F_{11}\). Each choice of the five digits specifies one distinct original-coordinate mod-\(1331\) parent.

| Capability of a mod-\(1331\) parent | Exact condition | Parent count |
|---|---|---:|
| Reaches \(11^4\) | All five digits | 161,051 |
| Reaches \(11^5\) | \(Y=2X\) | 14,641 |
| Reaches \(11^6\), rank one | \(Y=2X,\ X\ne0,\ t=3r\) or \(t=3r+6X\) | 2,420 |
| Reaches \(11^6\), rank zero | \(X=Y=0,\ t=3r\) | 121 |
| Reaches \(11^7\) | Exactly the rank-zero plane above | 121 |

Here rank refers to the divided fifth-layer head Jacobian. The last row uses the newly proved exclusion of every rank-one parent and the earlier verified positive seventh-layer counts on the plane. Combining this with the existing exclusion of all 121 plane parents gives **zero roots modulo \(11^{11}\) in the full literal mod-\(121\) fibre**. No higher digits of the closed plane were needed for the new calculation.

### Coefficient certificate

The 27 regular equations give a unique integral implicit graph. At precision \(p^7\), its residual packet in \(\tau\) is cubic because each free-coordinate change contains \(p^2\). The 56 cubic Newton nodes give the exact packet modulo \(p^7\). Its two heads, original rows \(14,15\), vanish modulo \(p^4\) throughout the chart, and its four tails vanish modulo \(p^6\).

Write \(H=F_{14}/p^4\), \(B=F_{15}/p^4\), and \(L=Y-2X\). Then
\[
(\bar H,\bar B)=\bigl(L(3X+10L),\,2L^2\bigr).
\]
On \(L=0\), the divided Jacobian has rank one for \(X\ne0\), with \(H\)-slope \(3X\) in the \(Y\)-direction and zero \(B\)-row. Put \(z=X+r+7t\). The genuine carry is \(B/p=4(z^2-X^2)\bmod p\), giving the two sixth-capable families at each nonzero \(X\). For \(X=0\), the \(B\)-carry forces \(t=3r\), and the \(H\)-carry is \((t-3r)(2t+r+9)\), which vanishes there. This is precisely the earlier plane since \(K+3W=(5,10,1,0,3)\).

On the entire fifth-capable chart, using the unreduced representative \(Y=2X\), the original row-29 identity is
\[
\boxed{\quad F_{29}\big|_{h=h_2+p^2(\tau+pv)}\equiv p^6 z^3\pmod{p^7}\quad}
\]
for every \(v\). Its coefficient check has weights \(2\) on \((X,r,s,t)\) and \(3\) on \(v\). In each rank-one sixth-capable family \(z=\pm X\ne0\), so the veto applies to every higher-digit choice. Each such parent has exactly \(p^{14}\) sixth-layer roots, from four compatible next digits and two unrestricted five-coordinate digits. Each rank-zero plane parent has \(p^{15}\) sixth-layer roots.

### Original controls and replay

The replay constructs a sixth-layer root outside the plane with free coordinates `(235, 9801, 404, 1001, 770)` and row-29 carry \(1\) at level seven. A second off-plane parent gives a fifth-layer root with free coordinates `(356, 605, 404, 1001, 891)` and row-15 carry \(10\) at level six. For both, the full original 33-row next-digit system is inconsistent.

Run `python3 -B verify.py FROZEN_DIR`. The verifier prints the complete coordinates for both controls. I ran the calculation against the local frozen evaluator and catalog. [Pinned source files](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

The exact higher plane output used above is in [#577](https://github.com/Samsen879/a303656/pull/577) and its joint closure in [#590](https://github.com/Samsen879/a303656/pull/590). The new verifier handles the entire lower-digit classification; this is one literal mod-121 parent, not the full mod-11 seed.
