**The raw-square improvement certifies an earlier onset at \(X\ge2^{75\cdot2^{69}}\)** with a strict cap of **224.202368538923 ppm** on the actual whole-window exception fraction. This reduces the previous certified value of \(\log_2 X\) by \(9/89\), about **10.1%**. The gain comes from the complete-to-literal conductor comparison. No omitted-projection refund is used.

At \(X=2^{2^{75}}\), the raw bound drops from \(8.9429860\times10^{-16}\) to \(8.1555284\times10^{-16}\). That is enough to remove the old **zero-signed-payment obstruction** for this budget. The actual signed payment still leaves the full \(s=75\) gate above the target.

### A single bound for the signed overlap

Let \(C=\log X\), \(q=\operatorname{lcm}(1,\ldots,Z)\), and let \(T_Z\) be N1’s upper bound for the full omitted-conductor tail of the complete orbit law:
\[
T_Z=\frac{24\mathcal B_E(Z)+3936/(25Z)}{\pi^2}.
\]
Keep the original positive divisor weights \(4/\pi^2\) for odd moduli, \(24/\pi^2\) for multiples of four, and zero otherwise. On omitted \(C^2\)-smooth moduli, regard the complete probabilities \(P_d\) and literal prefix errors \(\mu_d-P_d\) as vectors in the direct sum with those weights. The exact expansion is
\[
\|\mu\|^2=\|P\|^2+2\langle P,\mu-P\rangle+\|\mu-P\|^2.
\]
Bounding the signed overlap once gives \(\|\mu\|^2\le(\sqrt{T_Z}+\sqrt E)^2\), where \(E\) bounds the weighted squared prefix error. This replaces the old \(1.01T_Z\) and \(101\)-fold prefix payment. It requires no assumption on the sign of the overlap.

There is also a smaller mass for the prefix error. Put
\[
S_y=\frac{891}{500}\left(2\log C+\frac1{4\log C}\right).
\]
The total \(C^2\)-smooth reciprocal mass in the normalized weights \(1,0,6\) is at most \(2S_y\). Every \(d\le Z\) already divides \(q\), so the omitted mass excludes at least
\[
H_Z-\tfrac12H_{\lfloor Z/2\rfloor}
+\tfrac32H_{\lfloor Z/4\rfloor}>2\log Z-\tfrac94.
\]
The exact cyclic-prefix estimate, including the \(3\)- and \(5\)-adic transients, therefore gives
\[
E(C,Z)=\frac4{\pi^2}\left[
 \frac{50}{9C}\left(2S_y-2\log Z+\frac94\right)
 +\frac{1475}{324C^2}\,2S_y\right].
\]
For the transient term I use the full smooth mass. Its normalized squared valuation moments are at most \(1\) and \(3/8\), giving \(1475/324=2(10/9)^2+2(3/8)(5/3)^2\). Thus the usable replacement in the N1 physical gate is
\[
\boxed{\displaystyle
 R_{\rm raw}(C,Z)
 \le (\sqrt{T_Z}+\sqrt{E(C,Z)})^2
 +\frac{(208/3)(1+2\log C)+512}{C}.}
\]
The last two payments are the original rough-divisor and equal-label bounds. The full \(\Phi\), shifted-correlation errors, and lattice endpoint errors remain separate. For fixed \(Z\) and \(C\ge\max(140,2Z)\), the displayed \(C\)-dependent terms decrease, so the calculation applies on the whole real half-line. [N1 complete tail and literal-prefix inputs](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached archive) · [Physical second-moment bridge](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/inner_projection_proof.md` in the attached archive)

### Exact gate and its remaining limit

For the signed term, I reran the disjoint two-prime extension sieve with the lower log cutoff \(50.8\). Its rational sum certifies \(W_{\rm low}>31/2\) throughout that range. The calculation uses the same core enumeration and band partition as before, with only the lower log cutoff changed. The gate uses the audited \(K_{11}<15/2\). [Signed inert norm](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/INERT_SIGNED_PROJECTION.md` in the attached archive) · [Audited \(K_{11}\) input](https://github.com/Samsen879/a303656/pull/2138) (`candidates/RECTANGLE_CUBE_INDEPENDENT_AUDIT.md` in the attached archive)

| \(x=\log_2 X_0\) | \(w\) | Payment ticks | Result against 784,431,391 ticks |
|---|---:|---:|---|
| \(2^{75}\) | \(0.1735\) | 862,623,018 | Fails with the signed term |
| \(149\cdot2^{68}\) | \(0.172\) | 786,716,743 | Fails at this grid point |
| \(75\cdot2^{69}\) | \(0.172\) | **783,532,513** | **Passes** |

At \(x=2^{75}\), removing just the signed term gives **775,076,160 ticks**, below the available budget. The old bare-budget obstruction therefore does not carry over to the new inequality. The signed estimate used here still does not certify that onset.

The changed raw calculation and the full gate can be replayed as follows, using the short-mass certificate above.



The new bound improves the literal raw tail while retaining the complete-orbit tail estimate itself. Reaching \(s=75\) still needs a smaller full payment. No GitHub changes were made.

Run `python3 verify_short_mass.py` and `python3 verify_gate.py`. The two-prime lower mass is monotone as Z grows, and uses the same disjoint enumeration as #2181. In the omitted reciprocal-mass bound use `H_k>log(k+1)` for positive terms and `H_k≤1+log k` for the subtracted term. This is an earlier true-window bound, not a pure s=75 or pointwise conjecture result.
