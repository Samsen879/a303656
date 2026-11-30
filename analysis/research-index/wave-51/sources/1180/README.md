# Exact convex inverse-moment refund at marker 43

The full selector replay lowers the **A303656 asymptotic zero-event upper bound to 224.883809328005 ppm overall and 227.576308591905 ppm uniformly over fixed mod-216 slices**. The worst slices remain 23 and 131. Marker 43 alone gave both reductions, using the same 21-count profiles as #1174. The replay covered all 216 slices and all 3,220,063 seed addresses per slice. [Frozen #367 replay](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py) · [Frozen #1174 refinement](https://github.com/Samsen879/a303656/blob/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43/refine.py)

| Certificate | Overall numerator | Worst-slice numerator |
|---|---:|---:|
| #367 | 224885250841757 | 227577731963248 |
| #1174 | 224883859964835 | 227576361000963 |
| Convex marker 43 | **224883809328005** | **227576308591905** |

The denominators are \(10^{18}\). The bounds apply to the limsup of the actual integer exception proportion in \(X<n\le 2X\), using the integer transfer and terminal uncertainty from #367. This replay supplies no finite \(X_0\) or zero-density conclusion. [Integer transfer](https://github.com/Samsen879/a303656/pull/212)

### Certificate

For each seed, retain the original \(ER=1,\ R\ge\ell,\ \operatorname{Var}(R)\le V\) for normalized five-row survival. For \(\ell<1\), put \(b=1+V/(1-\ell)\). The quadratic envelope has gap
\[
g(x)=Q(x)-1/x=\frac{(x-\ell)(x-b)^2}{\ell b^2x},
\qquad EQ(R)\le 1+\frac{V}{\ell b}.
\]
The function \(\psi(x)\) equal to zero for \(x\le b\) and to \(g(x)\) for \(x>b\) is convex. At \(b\) both the value and first derivative vanish, and on \(x>b\) its second derivative is \(2/(\ell b^2)-2/x^3>0\). Thus for the same literal marker-43 conditional means \(\mu_t=E(R\mid N_{43}=t)\),
\[
E(1/R)\le 1+\frac{V}{\ell b}-\frac1{43}\sum_t\psi(\mu_t).
\]
This replaces the #1174 cut. On \(\mu_t>b\), the improvement over that cut is exactly \((\mu_t-b)^3/(\ell b^3\mu_t)\). If \(\ell=1\), then \(R=1\) almost surely. The original terminal envelope is increasing in its inverse-moment input, so the tighter input passes through directly.

The replay retains the original winners, tie order, variance bounds, and integer seed multiplicities. It rounds the new seed scores upward at \(10^{20}\) and the aggregate bounds upward at \(10^{18}\). The original signed 64-bit radix overflow check also covers the added column. On seed `566731091`, the \(10^{20}\)-scaled score falls from `23274095035629925` to `23274090531659224`.

### Replay

Save the two pinned sources above as `replay.py` and `refine.py`, and the following as `convex43.py`. Run `OPENBLAS_NUM_THREADS=1 python3 -u -B convex43.py replay.py refine.py`. The optional `--check` verifies the source hashes without running the selector.

The complete script is [convex43.py](convex43.py).

The full replay exited 0. It reproduced all eight prior columns and printed these receipts.

```text
score tables sha256 53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc
2 224885250841757 227577731963248 [23, 131]
7 224883859964835 227576361000963 [23, 131]
8 224883809328005 227576308591905 [23, 131]
```

The new slice-11 numerator is `227576249265114`, down from `227576303095813`. The joint 43/127 gate remains a single-seed control and contributes nothing to the reported bounds.