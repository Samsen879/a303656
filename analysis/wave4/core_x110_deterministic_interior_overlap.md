# CORE-X110. Parallel row translations and three-cell certificates

Let R(c,d)=n−3^c−5^d. Fix an inert prime p other than 3, and use only nonnegative exponents for physical cells. A shift (h,t) acts on the two powers by A=3^h and B=5^t in the unit group modulo any power of p. The formulas allow signed shifts when the required exponents exist.

## A fixed shift across moving rows

If p divides both R(c,d) and R(c+h,d+t), put X=3^c and Y=5^d modulo p. Then X+Y=n and AX+BY=n.

* For A≠B, the unique possible pair is X=n(1−B)/(A−B), Y=n(A−1)/(A−B). Thus all starting cells form at most one pair of congruence classes modulo ord_p(3), ord_p(5), whatever the factorization of those orders. When it exists, this class gives both divisibilities. The same inversion applies modulo p^k when A−B is a unit.
* For A=B, the necessary and sufficient additional condition on a witnessed starting cell is (A−1)n=0 modulo p.

In particular, with p∤n a witnessed nonstationary shift has A≠B and neither coefficient equals 1. A second translated row with the same displacement must already start in the same p-order phase. Equivalently, subtract the two systems for the starts. The determinant A−B forces equality of both starting powers.

## Three consecutive cells

For R_j=R(c+jh,d+jt), the exact recurrence for nonnegative h,t is

    R_2 − (A+B)R_1 + AB R_0 = n(1−A)(1−B).

For signed shifts this identity holds in the localized ring with 3 and 5 inverted. In particular, given p^k|R_0,R_1, the third divisibility p^k|R_2 is equivalent to p^k|n(1−A)(1−B). In the nonstationary case with p∤n and p|R_0,R_1, this yields v_p(R_2)=0. If A=B=1 modulo p, exact odd valuations still require checking the lifted residuals.

A second derivation modulo p uses successive power differences. If all three residuals vanish, X(A−1)+Y(B−1)=0 and XA(A−1)+YB(B−1)=0. For A≠B these imply A=B=1, a contradiction. For A=B the first equality becomes n(A−1)=0.

## Physical barrier to closure by three-cell diagonal certificates

Take any n≡1 modulo 3. The even powers of 5 modulo 27 run through all nine units congruent to 1 modulo 3: 25 has order 9 and 25≡1 modulo 3. Choose e even in [0,16] with 5^e≡n−9 modulo 27. At the same n use the cells

    c even, 4≤c≤floor(log_3(n/4)),
    d≡e mod 18, 0≤d≤floor(log_5(n/4)).

All residuals are at least n/2. The grid has (1/(36 log(3) log(5))) (log n)^2 + O(log n) cells, uniformly over the nine choices of e. Here v_3(R)=2 exactly. Both shifts are squares, so for p≡3 mod 4 dividing n, their sum is nonzero modulo p (both are units for p≠3 and −1 is a nonsquare). Thus every inert witness on the grid has p≠3 and p∤n.

Consider a closure mechanism that certifies these cells by putting each into a three-cell run inside the grid, with consecutive rows in the even-row indexing (h=2) and any column step t divisible by 18, including t=0 or negative t. A run must share one inert witness across its three cells. Here A=9, so p≠2 implies A≠1 modulo p. The recurrence and the two-cell criterion show that no run qualifies, even at the level of divisibility. The obstruction permits the prime, column displacement, and starting cell to vary freely from run to run. It leaves open closure using individual certificates, pairs, other row displacements, or a mix of those methods.

## Sharpness for two-cell transfers

For p=43, ord_43(9)=ord_43(25)=21. At (c,d)=(4,0),(6,54),(8,108), the shifts 3^c+5^d modulo 43² are 82, 1329, 459. Hence n≡39 mod 43² gives valuations 1,1,0, respectively. Intersect with n≡10 mod 27, which gives e=0. The three residues persist with c translated by 1806i and d by 5418j for any nonnegative i,j, by Euler's theorem modulo 43². All triples with 8+1806i≤floor(log_3(n/4)) and 108+5418j≤floor(log_5(n/4)) are physical simultaneously. The first pair has exact odd inert valuations throughout this growing translated family. The third cell may have other witnesses.

The independent checks were the difference-elimination derivation, direct residue checks at p=7,19,43,127, all nine target phases modulo 27, and direct evaluation of the three shifts modulo 43². These checks concern the stated mechanism. They yield neither a mandatory norm nor a full-menu counterexample.
