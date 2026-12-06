# Fixed H91 raw split-minus gcd-intersection on a 96-index lattice

Use the literal frozen (E,S) in `cuts96.cpp`, (g=gcd(E,S)), (C=S/(657g)), and (M=65211575=25·11·13·17·29·37). This certificate concerns only indices dividing (M), not all of (C), not (H_B), and not a new H91 integer.

Let (F(T)=T^2+356T+49284), (U=D_3(T)) in the quadratic trace field, (N_i=operatorname{Norm}(D_i(U)+1)), and (V_i^-=2X_{3gi}-1), where (X_j) is the first coordinate of the literal Pell power. Let (A_i^-=gcd(N_i,V_i^-)). The exact finite result is
```text
gcd(A_i^-, A_j^-) = A_gcd(i,j)^-  for every i,j dividing M.
```

At an inert physical guard-excluded prime there is no crossing. On the other primes of the physical lower norm, the same spectral root appears at both higher indices only if it already appears at the lower index. Away from the certified guard, exact order reduction and the unit Dickson derivative preserve its depth across the coprime cut multipliers. Any genuine defect therefore uses different reciprocal-trace roots on the two exclusive sides. A shared lower root can be stripped entirely: if used by either exclusive norm it leaves at most one root for the two exclusive sides, which cannot then cross. Similarly, if both coordinates of the exclusive factor vanish modulo p, both trace roots are already assigned to that side, leaving no complementary hit.

The older lattices on 13,042,315 and 1,762,475 cover 80 distinct indices after their exact cross-join. The other 16 add 930 incomparable pairs. A crossing at two different coordinates persists to the maximal corresponding cut because membership in each exclusive branch is monotone under taking allowed multiples; the same-root lower case stays stripped. Taking all pairs of threshold directions gives 20 maximal cuts. Two are already in the old join and four lower-5 thresholds either lie in the old squarefree lattice or are dominated by the corresponding upper-5 cut. The remaining 14 appear in the receipt, covering the 96-index lattice.

For a cut (ud,vd), put (Y=D_d(U)) and expand only the smaller-degree exclusive row (f=(D_u(Y)+1)/(Y+1)) and its norm. In the (1,U) trace basis, strip all prime powers supported on the exact lower norm, two-coordinate content, or the certified guard from this anchor. Retain the complementary root by evaluating the opposite trace in the same quadratic ring modulo the actual principal ideal. The determinant (operatorname{det}(f,D_v(overline Y)+1)) cancels a multiple of (operatorname{Norm}(f)) if the second argument is changed by an element of ((f)). This preserves the retained depth. Each exact stripped gcd was already a unit before the final physical-minus intersection. Neither top norm is expanded.

The test does not infer a whole-stock conclusion from this lattice. Even the smaller fully expanded anchor is infeasible for the full top-cut family, so a separate compressed method would be required. Other frozen positives and negative gates are unaffected.

```sh
g++ -std=c++17 -O3 -fopenmp cuts96.cpp -lgmpxx -lgmp -o cuts96
OMP_NUM_THREADS=3 ./cuts96
```

Each new line in `root-receipt.txt` lists u,v,d, exact expanded anchor bit length, stripped gcd, and signed defect. Line order within parallel groups is not significant. The root replay finished successfully independently of the source worker.
