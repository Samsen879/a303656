**The new certificate excludes 4,452 values of \(B\) for every primitive \(A\)** in both literal H91 blocks and every ninth slice. The earlier 384-per-\(A\) result remains exactly the two cylinders \(B/A=2,1/2\bmod d/221\), both included in the new count.

### Shared comparison and exact depth

For \((a,b)=(1,1),(1,2),(2,1)\), put \(X=D_{amh}(T)\), \(Y=D_{11bh}(-356-T)\), and \(Q(X,Y)=X^2+XY+Y^2-3\). The common comparison factors as
\[
D_9(X)-D_9(Y)
=(X-Y)\,Q(X,Y)\,Q(D_3(X),D_3(Y)).
\]
If \(aA+\epsilon bB=0\bmod d/h\), then \(W=x^ay^{\epsilon b}\) satisfies \(W^{9h}=1\) through the original cap. The original cube anchor makes \(W^h\) have order dividing three when \(a+\epsilon b\equiv0\bmod3\), and exact order nine otherwise.

At the assigned trace, only the factor corresponding to the exact order \(1,3,\) or \(9\) contributes, and LTE preserves its depth. The opposite relative sign fails on the retained stock, and at the swapped trace the private orders remain incompatible. All **42 factor gcds** with the complete literal signed period are 1. The largest norm is **1,033,539 bits**.

| Prohibited \(B/A\bmod d/h\) | Free-coordinate masks \(h\) | Forbidden \(B\) per slope |
|---|---|---:|
| \(1,-2,-1/2\) | \(221,611,629\) | 1,292 |
| \(-1,2,1/2\) | \(221\) | 192 |

For a fixed slope, the mask intersections give \(192+552+576-12-16-1+1=1,292\). Distinct slopes are disjoint on a retained stock prime. The 4,452-value exclusion is therefore exact as a formal fibre count, and those values are forbidden for the actual logarithms. The formal fraction is below \(2^{-740}\). It gives no distribution estimate for actual signed-support primes.

### Proposed limits of the expanded model (separate from the exact replay)

One normalized cylinder with mask \(h\) removes at most \(\varphi(h)\) values per primitive \(A\). A uniform fraction \(\delta\) therefore requires \(\sum_i\varphi(h_i)\ge\delta\varphi(d)\), even when certificates share moduli.

In the expanded primitive-real-norm model with \(ma\ne11b\), certifying the whole cylinder in a fixed allowed ninth phase requires the primitive constituent at order \(h\), \(3h\), or \(9h\). Its bit length exceeds \(150\varphi(h)\). Under the existing \(2^{20}\)-bit limit, a one-percent formal fibre cut would require at least \(\lceil\varphi(d)/699000\rceil\) individual nonresonant cylinder instances, a **735-bit count**. A mask such as \(h=d/13\) would give a much larger cut, but needs a new signed-period certificate for its enormous primitive constituents. This bound leaves other resultant models open.

At the signed depth-one native prime \(8566145281\), the assigned-trace controls at \(h=29\) give projected orders 1, 3, and 9, with exactly the corresponding factor having depth one. The swapped trace is a unit in every control. The native folds differ from the literal full-block folds. The nine positives, 47 negative gates, and literal \(e=73\) replayed. **\(H_B\) remains unknown.**


