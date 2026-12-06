# H91 variable-depth finite valuation certificate

On the signed window \(\boldsymbol{[-10^{12},10^{12}]}\), exactly **1,761,211,993,416** indices pass literal valuation parity at every prime in the frozen H91 panel. The window is more than 3,000 times wider than the #3089 window. The variable-depth rule first gave a certified interval of width **30**, then direct valuation checks reduced the uncertainty to **zero**. [Frozen panel](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/verify.py) · [Pinned #3089 replay](https://github.com/Samsen879/a303656/tree/3d7853489a2eca4ddbd705894323ea560426ac4f/analysis/h91_literal_boundary_parity_shifts)

### Variable-depth certificate

For each frozen root, start at its exact first lift \(C_2\), a class modulo \(pT\). At depth \(e\), let \(C_e=[a:m]\), where \(m=Tp^{e-1}\). On an inclusive signed window \([L,U]\), its exact occupancy is
\[
\left\lfloor\frac{U-a}{m}\right\rfloor-
\left\lfloor\frac{L-1-a}{m}\right\rfloor.
\]

- **Zero indices:** close the branch.
- **One index:** retain it as unresolved, or resolve its valuation by modular Pell evaluation at that index.
- **Two or more indices:** compute the unique next lift \(C_{e+1}=[b:pm]\). Every index in \(C_e\setminus C_{e+1}\) has exact depth \(e\). Continue only on \(C_{e+1}\).

The first-lift unit slope persists at higher depths. In the quadratic ring, raising \(1+pA\) to \(p^{e-1}\) gives \(1+p^eA\bmod p^{e+1}\). The next-digit dependence is therefore affine with the same nonzero slope modulo \(p\), including for negative progression indices.

This rule reaches an empty or singleton class by the first \(e\ge2\) with \(Tp^{e-1}\ge U-L+1\). Thus **every finite signed window has at most 221 unresolved indices before singleton resolution**, one per frozen root address. If a precision budget stops an earlier lift, retain that exact class and charge its clipped occupancy instead. An odd shell is the signed indicator \([a:m]-[b:pm]\), so it remains compatible with generalized CRT.

Let \(A\) be the depth-two optimistic pass set, \(F\) the union of established odd shells, and \(U_*\) the union of unresolved locations. The rigorous count interval is
\[
\bigl[\,|A\setminus(F\cup U_*)|,\ |A\setminus F|\,\bigr].
\]
Count physical indices once even when several primes report the same location.

### Wide-window replay

| Stage | Exact result |
|---|---:|
| Depth-two pass count by signed sparse CRT | 1,761,212,070,084 |
| Established odd-shell indices that pass depth two | 76,645 |
| Relevant unresolved singletons | 30 |
| Certified interval before singleton resolution | \([1,761,211,993,409,\ 1,761,211,993,439]\) |
| Singleton checks | 23 odd, 7 even |
| **Final literal count** | **1,761,211,993,416** |

The rule stopped at 35 singleton classes, 28 at depth three and seven at depth four. Five were already excluded. Two direct native controls for the remaining points are
\[
\begin{aligned}
W(Z(-334286176457))&\equiv1405\cdot1439^4\pmod{1439^5},\\
W(Z(603838264712))&\equiv8573\cdot15959^3\pmod{15959^4}.
\end{aligned}
\]
The first has even valuation four at \(1439\). The second has odd valuation three at \(15959\).

## Replay

Run `python3 -I -B replay.py SOURCE_1434_DIR SOURCE_3074_REPLAY SOURCE_3087_REPLAY` using the [pinned #3074 package](https://github.com/Samsen879/a303656/tree/cc5d51c83ec93b5742b30dbdb23f61cc3e8d31cf/analysis/h91_frozen_full_signed_window) and [pinned #3087 package](https://github.com/Samsen879/a303656/tree/49b636f4ecf29a4345a6c44a9f54ee54a5df1482/analysis/h91_literal_finite_parity). The two source files and their input files are hashed before use. The verifier computes the optimistic integer count in both component orders; a sparse union removes physical sites only once. No claim for primes outside the finite panel.
