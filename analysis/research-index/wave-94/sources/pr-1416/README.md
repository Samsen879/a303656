# Exact finite-panel local admissibility density through inert p≤12000

For the literal frozen H91 \(+25\) family, the set of integer indices \(k\ge0\) that pass the primitive square-direction test at **every inert prime \(p\le12000\)** has exact positive natural density
\[
\boxed{\mathcal D=0.9180345398083322\ldots}
\]
The exact rational is given by the product below. The exhaustive panel contains 730 inert primes, of which 27 ever divide the Gram determinant. Their periods form 25 coprime groups. Two pairs share periods, and their obstruction events are mutually exclusive within each pair. [Frozen plane and Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Exact density and period dependencies

Let \(T_p\) be the order modulo \(p\) of the frozen Pell step \(\varepsilon^{2M}\). Let \(S_p\subseteq\mathbb Z/T_p\mathbb Z\) be the indices where \(W(Z_k)\equiv0\pmod p\). I enumerated each full orbit through its first return. For every nonempty \(S_p\), the step \(\varepsilon^{2MT_p}\) has depth one and the determinant carry is transverse at every address in \(S_p\).

On an address \(k=s+T_pj\), the all-depth law gives \(v_p(W)=1+v_p(j-\kappa)\). The conditional fraction with odd determinant valuation is therefore \(p/(p+1)\). These are precisely the excluded indices on that address. If \(W\) is a unit, the binary form is nondegenerate modulo \(p\) and represents \(1\): after diagonalizing, the two scaled-square sets of size \((p+1)/2\) intersect after translating one by \(1\). The resulting solution with square coordinate \(1\) lifts by its unit derivative.

The only shared-period groups are:

| Period | Prime | Determinant-root residues |
|---:|---:|---|
| 1973 | 3947 | \(423,558\) |
| 1973 | 11839 | \(995,1959\) |
| 2993 | 5987 | \(995,1212\) |
| 2993 | 11971 | \(583,1624\) |

Within each shared group the root sets are disjoint, so the excluded densities **add**. Across groups, the integers \(T\prod_{p:T_p=T}p\) are pairwise coprime. This is the CRT certificate for independence, including when the valuation depth is increased. The exact density is
\[
\boxed{\displaystyle
\mathcal D=\prod_{T}
\left(1-\sum_{p:T_p=T}\frac{|S_p|p}{T(p+1)}\right),
}
\]
where the replay below computes every factor from the frozen data.

For the natural-density limit, truncate each address test after \(L\) index digits. Each truncated group is periodic, and the CRT applies to its modulus \(T\prod_{p:T_p=T}p^L\). The upper density of the union of undecided addresses is at most \(\sum_p |S_p|/(T_pp^L)\), which tends to zero. This justifies passing from periodic counts to exact valuation parity.

There is also an explicit progression that passes the entire panel without valuation lifting. Every \(S_p\) omits \(0\), so all multiples of \(\operatorname{lcm}_{S_p\ne\varnothing}T_p\) have determinant prime to every prime in the panel. The result concerns only this finite panel. Its surviving indices may still fail at larger primes or lack an integer square direction.

## Replay

I ran the following certificate against the frozen evaluator. It prints `730 25 27`, the exact rational density, and its decimal approximation. Run it from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run `python3 -I -B verify.py` from this directory. The 91.8% figure is only for this finite inert panel; it is not actual integer representability.
