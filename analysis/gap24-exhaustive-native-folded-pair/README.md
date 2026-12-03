# An exhaustive finite native folded Gap-24 norm-pair imbalance

The exhaustive phase‑\(181\) group at
\[
(m,n)=(291618792831781,\ 291821490249733)
\]
has a nonzero folded incidence at fixed \(B_0=289,\ r=83\). With the original signed Brun products,
\[
\Gamma_{372}(m,n)=-\frac{9595768}{109278125},
\qquad
\Gamma_{206}(m,n)=0.
\]
This includes **every native high-top row and true anchor label** at the two norms.

| Norm | Top \((Q,u)\) | Bottom \((z,w)\) | True anchor | Quotient cell |
|---|---|---|---:|---:|
| \(291618792831781\) | \((130259,42776)\) | \((16223890,5327794)\) | 17 | 3031 |
| \(291821490249733\) | \((177779,124856)\) | \((13978442,9817202)\) | 13 | 2659 |

The signed label weights are \(3766/23375\) and \(-2548/4675\). The pair misses both midpoint conditions. The lag \(3031-2659=372\) is the only positive lag in the group. Both rational endpoint clips retain positive overlap, so the nonzero coefficient survives the physical cuts.

**Scope.** This is a finite native arithmetic fixture with \(v=17,\ X=17^{12},\ H=100\cdot17^8\), and the actual split-prime dyad \(\{13,17\}\) given by \(X^b=17^{4/5}\). Its \(\beta=1/12\) is outside the asymptotic range \(\beta<1/87\). The conclusion is exact for this group and gives no asymptotic folded-edge or full-pool bound.

### Completeness certificate

I recovered the rows in two independent ways. The first certifies the four norm factorizations, enumerates every signed Gaussian representation of \(m,m+24\), and inverts the norm map. The second scans every top in the prescribed residue classes and checks both signs of
\[
(\rho\cdot(z,w))^2=A(m+12-A)-36,\qquad A=\|\rho\|^2.
\]
Both recover exactly the rows in the table. The replay uses the pinned Brun routine with the stated finite \(v\) and bins. [Pinned native weight and row conventions](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/verify.py)

## Offline replay

Save the immutable weight constructor from `INPUTS.txt` at the listed path. From that directory run `python3 -I -B /path/to/replay.py`. The script checks the prime powers, both exhaustive row recovery methods, exact weights, and both rational clips. This finite fixture deliberately does not satisfy the small-beta asymptotic hypotheses.
