# CORE-X75 — Varying quotients on quadratic sublifts

Write N(z)=z*z̄ for the Gaussian norm. PR #3903 studies centered remainders, which can stay constant when the quotient changes. Here the quotient itself varies. The result gives an exact criterion on a quadratic sublift and an obstruction on the ambient affine lift for any fixed finite menu.

## Exact criterion

Let B and h be integers, K a positive integer which is a sum of two squares, and m a positive integer. Take actual targets

    q(t)=h+mt,  n(t)=B+K q(t)^2.

For a fixed shift S=3^c+5^d, c,d>=0, put D=(B-S)/K. The following are equivalent:

1. D is a rational square, with zero allowed.
2. n(t)-S is a Gaussian integer norm for every sufficiently large integer t.
3. n(t)-S is a Gaussian integer norm for every sufficiently large t in some infinite arithmetic progression of t.

Moreover, if no shift in a fixed finite menu meets condition 1, there is a whole infinite arithmetic progression of t on which every menu residual is positive and fails the two-squares test. The blocking progression can be taken inside any prescribed infinite arithmetic progression of t.

For 1, write K=N(u+iv) and D=w^2 with w rational. Then

    n(t)-S = N((u+iv)(q(t)+iw)).

This is an integer and a rational Gaussian norm. Clearing denominators shows that every prime p≡3 mod 4 occurs to even valuation in a positive value, because p divides a sum of two integer squares only if it divides both coordinates. The two-squares theorem then gives an integral representation. If the residual is zero use the coordinates (0,0). If w is integral the displayed product already provides integer coordinates.

For the converse, restrict t at the outset to the prescribed progression and absorb it into h and m. Write D=a/b in lowest terms with b positive. A nonsquare D is nonzero. There are infinitely many primes p≡3 mod 4 with (-D/p)=1. If -D is a rational square, every inert prime outside the numerator and denominator suffices. Otherwise the square class of -D is neither 1 nor -1. The quadratic characters for -D and -1 on units modulo a common conductor are distinct and nontrivial. By quadratic reciprocity these are the characters giving the two Legendre symbols away from the conductor. Distinct nontrivial quadratic characters have joint image {±1}², so Dirichlet's theorem gives infinitely many primes in a unit class with values (+1,-1), respectively.

Choose such a p avoiding 2abKm. The polynomial b q(t)^2+a has a root mod p, with derivative 2bm q(t) nonzero there. Exactly one of the p lifts of this root modulo p² has value zero modulo p². Choose another lift. Then v_p(n(t)-S)=1 throughout its t-class modulo p². This proves the converse. For a finite menu use a distinct p per shift and combine the prescribed t-classes by CRT. Since n(t) tends to infinity in the resulting progression, discard the initial terms until all residuals are positive. This proof uses the classical theorems of quadratic reciprocity and Dirichlet on primes in arithmetic progressions, with no distribution hypothesis.

## An integral quotient inside an exact lift

Fix the actual affine progression n=20+72j, j>=0, and its sublift

    n(t)=11+9(2t+1)^2=20+72[t(t+1)/2],  t>=0.

The auxiliary offset 11 is outside the shift menu. The possible powers of 3 below 11 are 1, 3, 9 and the possible powers of 5 are 1, 5. Yet for S=2=3^0+5^0 the legal residual is

    n(t)-2 = 9[(2t+1)^2+1]
           = N(3[(2t+1)+i]).

The varying quotient is a Gaussian norm independently of the first factor 9. Thus the inert signatures are separately trivial. The witness is (a,b,c,d)=(6t+3,3,0,0) for the full parameter progression. With K=9 and B=11, the criterion identifies precisely the uniform shifts S=2 and S=10. Indeed a rational square (11-S)/9 requires 11-S to be a nonnegative integer square, leaving candidates 11,10,7,2, of which only 10 and 2 are legal.

More generally, given an actual affine lift n≡n0 (mod M), a legal S, K=N(z)>0 and integers h,w with S+K(h²+w²)≡n0 (mod M), set B=S+Kw² and q=h+Mt. Then the whole quadratic sublift belongs to the actual lift and has the explicit legal witness z(q+iw). The condition can be checked at a single residue class before constructing any targets.

## Boundary of the bridge

On the ambient affine progression n=n0+Mj, every fixed finite list of shifts can be blocked simultaneously on an infinite subprogression. Choose distinct p≡3 mod 4 avoiding M, one per shift S, and impose n0+Mj-S≡p (mod p²) before applying CRT. This also forces the quotient to carry that odd inert valuation in every positive integral factorization whose first factor has even p-valuation, including every first factor which is a Gaussian norm. Positivity and removal of the zero cases follow by increasing j. This affine observation concerns a fixed menu. It gives no control of where the first blocking point falls in a truncated lift or of shifts entering the menu at larger n.

The quadratic construction represents every parameter t in the displayed family, but selects only O(sqrt(X)) offset indices j<=X in the example. It supplies no coverage theorem for an entire affine progression of n or for the full menu of A303656.
