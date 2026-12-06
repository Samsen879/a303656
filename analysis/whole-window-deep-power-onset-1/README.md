# Effective whole-window onset L=1 with the complete marked deep-power tail

**The \(3^{31}\) barrier is removed.** The marked deep-power theorem holds for every \(Z\ge1\) with its original constants. It also admits a bound in terms of the actual retained depth at each prime. With that extension, the full physical replay passes at **\(L=1\)**. Using the frozen physical inputs, for every real \(X\ge 2^{2^{50}}\) the exception density on \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Moment input | Cap |
|---|---:|
| Safe \(K_{42}<2/3\) | **224.617400530436 ppm** |
| Physical \(K_{42}<277/1000\) | **224.602960745765 ppm** |

These are earlier-onset bounds with looser caps than the \(L=2\) bounds. The replay retains the full \(Q\) and \(Q_I\).

### A depth-dependent bound for the complete mixed tail

Let \(\mathcal P=\{p:7\le p\le35801,\ p\equiv3\bmod4,\ p\text{ prime}\}\). At each marked prime choose any retained depth \(e_p\ge0\) and write \(N_p=e_p+1\). Use the original marked multiplicity \(\sum_p\mathbf1_{v_p(d)\ge N_p}\), the original Gaussian weights \(1,0,4\), and the original raw-correlation weights \(4,0,24\) divided by \(\pi^2\).

For \(p\in\mathcal P\), put \(k_p=\operatorname{ord}_p3\), \(b_p=v_p(3^{k_p}-1)\), and \(u_p=p^{b_p}/k_p\). Use \(u_2=4\). With \(r=p^{-2}\), define
\[
 D_p(N)=u_p r^N
 \left[
 \frac{(6/5)N\log p+8/5}{1-r}
 +\frac{(6/5)\log p\,r}{(1-r)^2}
 \right],
 \qquad D_3(N)=\frac{1107}{400}\,3^{-2N}.
\]
If \(G\) and \(C\) denote the two complete marked tails, then
\[
 G<\frac92\sum_{p\in\mathcal P}D_p(N_p)+6D_2(N_2)+3D_3(N_3),
 \qquad
 \pi^2 C<24\sum_{p\in\mathcal P}D_p(N_p)+36D_2(N_2)+16D_3(N_3).
 \tag{1}
\]

The key is to evaluate the cofactor estimate at the **actual** order \(k=\operatorname{ord}_{p^\nu}3\). Removing the full \(p\)-power from a conductor and reducing the same collision modulo \(p^\nu\) and its coprime cofactor gives the inherited \(I(k)\) bound. In fact, fixing the other three exponent values leaves at most one class for the fourth modulo \(\operatorname{lcm}(k,\operatorname{ord}_m3)\). No product of independent prime probabilities is used. For \(p\in\mathcal P\), \(k\ge3\) and lifting gives
\[
 k=k_p p^{\max(0,\nu-b_p)},\qquad
 k^{-1}\le u_p p^{-\nu},\qquad \log k\le\nu\log p.
\]
Consequently \(I(k)<u_p p^{-\nu}((6/5)\nu\log p+8/5)\), **including \(\nu<b_p\)**. This covers even the unlifted \(11\) level. At \(2^\nu\) the same estimate follows from the exact order for \(\nu\ge4\). At \(\nu=1,2,3\) the frozen \(I(1)<41/25\) is below the same envelope. Summing the resulting geometric series gives \(D_p\). [Complete cofactor bound](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-273/sources/2138/ENERGY_COMPLETE_TAIL.md) · [Original marked theorem and weights](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-292/sources/LOW_PRIME_DEEP_TAIL.md)

At \(3^\nu\), the eventual 3-coordinate vanishes. Expose both 5-exponents first. Their equality modulo \(3^\nu\) has probability \(1/(2\cdot3^{\nu-1})\). Conditional on those values and one 3-exponent, the other 3-exponent is uniform on its orbit modulo the whole coprime cofactor \(m\). Thus
\[
 \rho(3^\nu m)\le
 \frac{1}{2\cdot3^{\nu-1}\operatorname{ord}_m3},
 \qquad (m,6)=1.
\]
The complete cofactor sum costs \(I(1)<41/25\). The geometric factor is \((3/2)/(1-1/9)=27/16\), giving \(D_3\). This product bound is attained at the actual mixed conductors \(15\) and \(63\), with collisions \(1/8\) and \(1/36\). The exact \(11\)-level control is \(\rho(77)=403/27000<1/30\), where the two 3-orders are \(5\) and \(6\). Restoring the 2- and 3-primary reciprocal weights gives (1).

Taking \(e_p=v_p(q_Z)\), \(q_Z=\operatorname{lcm}(1,\ldots,\lfloor Z\rfloor)\), gives \(p^{N_p}>Z\) and \(N_p\log p\le\log Z+\log p\). The exact lifting sums in the verifier below now yield, for every real \(Z\ge1\),
\[
 G<\frac{(335694/5)\log Z+331072717/400}{Z^2},
 \qquad
 C<\frac{(1790496/5)\log Z+110359023/25}{\pi^2Z^2}.
\]
Both imply the old published bounds. These are eventual-law estimates. In the physical bridge they enter **after** smooth truncation. The finite-prefix, nonzero rough-gap, and equal-value diagonal terms remain separate.

### Physical transfer at \(L=1\)

Freeze \(Z=2^{48}\), \(H_3=3900^2\), \(H_5=2300^2\), and retain \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) and the original inert \(Q_I\). The first omitted orders show that every marked depth in \(Q\) equals its depth in \(q_Z\) at this point. In particular \(v_5(Q)=20\), \(v_{17}(Q)=11\). The depth-dependent verifier gives \(\pi^2 Z^2 C<242608\), more than a factor 67 below the old explicit allowance at this \(Z\). The whole-window invoice conservatively uses the original coefficient formula, whose domain is now proved.

The remaining finite low-tail argument uses the actual primary depths. Its relative-kernel excess sums to less than \((1914\cdot3/8+4)/Z<1000/Z\). The frozen weight’s low period divides \(Q\), and both finite axis lengths clear the original floor and transient margins. Here \(\log Z>33\) clears the Euler domain, the lattice slack exceeds \(17{,}000{,}000{,}000{,}000\), and the coefficient-7 diagonal check passes at \(c\ge2^{49}\) using \(\log(2^{49})<35\). The signed terminal cutoff is \(2^{48}=Z\), so its remaining reciprocal mass is bounded by \(K/(Z\log Z)<47/500\), where \(K=.334H_3^2+.49H_5^2\). Both shifted endpoints \(X-\sigma,2X-\sigma\) retain the same literal label multiset. Since \(\sigma\) is integral, their floor difference is exactly the original denominator for every real \(X\). [Raw finite bridge](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-308/sources/proofs/WEIGHTED_RAW_BRIDGE_CANDIDATE.md) · [Signed terminal and physical transfer](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-309/README.md)

The assembled replay exited successfully.

| Check | Exact result |
|---|---:|
| Complete atanh / power tail ceilings, \(10^{-24}\) | 1169808622668 / 1167406573217 |
| Charged complete tail, \(10^{-24}\) | 1169808622669 |
| Direct signed scan, safe / physical, \(10^{-18}\) | 16479531711 / 10623079372 |
| Once-rounded window payment, safe / physical, \(10^{-18}\) | 415815524026 / 401375739355 |

The final numerators add `224201585006408` and two reserve units to the once-rounded payments.


This is an effective density bound, not a pointwise resolution. The previous later-onset bounds remain tighter. The old L=1 obstruction uses the old domain restriction and does not apply to this tail formula.

## Replay

The base source and prerequisites are pinned in the drivers. Use the `analysis/research-index` tree at the Wave 314 index head linked above. The physical Euler domain at this point also follows from the general two-class BMOR constant 1/840: `2/(840*33)+5/Z < 1/10000`; no sharper small-class slope input is needed there.

```sh
python3 -B verify_deep_power.py
python3 -B replay_L1.py replay_L2.py /path/to/analysis/research-index
sha256sum -c SHA256SUMS
```

