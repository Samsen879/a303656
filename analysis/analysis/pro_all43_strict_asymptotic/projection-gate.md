 of the actual native projections

A selected seed has k>=1095. An active mod-7 target would remove exactly
one third of the 315 x 5 exponent box, leaving at most 1050 points, so
every winner is mod-7 silent.

On the u mod 9 coordinate, target 19 is either silent or removes exactly
one of the nine residues. Hence there are precisely ten possible masks
z: the all-one vector and the nine one-zero vectors. Target 31 is either
silent or removes one u residue r modulo 15, giving 16 states. The 11/71
targets are their 781 literal pairs (a,b).

For u=0,...,314 define

    N_(a,b)(u mod 35)
       = #{v=0,...,4 : label_11(u,v)!=a, label_71(u,v)!=b},

    W_(z,r,a,b)(u)
       = z(u mod 9) N_(a,b)(u mod 35)
           *1[r is silent or u mod 15 != r].

Then k=sum_u W(u). For p in {43,127,271}, the true two-axis orders are
(21,7), (63,7), (15,3). Each first order divides 315, and each second
order is coprime to the old v order 5. Therefore the exact native hit count
in the extended box is

    H_p(t)=sum_{u=0}^{314} W(u)
             *#{v mod b_p : label_p(u,v)=t},
    sum_t H_p(t)=k*b_p.

This follows from the bijection v mod (5*b_p) -> (v mod 5,v mod b_p),
not from an assumption that prime labels are independent. All three rows
retain their shared u coordinate.

The independent implementation enumerates these 10*16*781 states per
phase, keeps k>=1095, and deduplicates only the feature tuples

    (k, sum H_43^2, max H_43,
        sum H_127^2, max H_127,
        sum H_271^2, max H_271).

The 36 phase totals are exactly the 1,337,344 features in #1529. Deduplication
is harmless because the gate is pointwise and physical multiplicities are
counted separately by the independent full chooser implementation.

## A conservative gate using only integer arithmetic

Set G=10^9 and D=G^2. For the selected three rows use their exact energies
sum H_p(t)^2/(k*b_p)^2; for the other four use the prior descending-fill
capacity energy. Let E_i be the upward G-grid integer energy. Rounding
the old prior energy first at 10^-18 and then at 10^-9 gives the same
ceil as rounding directly at 10^-9, so this covers the old internal rounding.

For every nonempty subset S of the seven rows set

    w_S=product_{i in S} (p_i-2)^(-1),
    W_S=ceil(G*w_S).

All 127 coefficients are positive. The old paired collision bound is no
larger than its corresponding single-row minimum. With
A0=product p(p-2)/(p-1)^2<1, the old V is bounded by

    V <= A0*(1+sum_S w_S min_i e_i)-1
      <= sum_S w_S min_i e_i - (1-A0)
      <= [sum_S W_S min_i E_i - floor(D*(1-A0))]/D.

The last numerator is an exact int64 value v. Dropping A0 from its
positive sum deliberately weakens the variance bound, avoiding any large
rational or floating multiplication.

For the peak terms take P_i=floor(G*peak_i), with exact projected peaks
at the three selected rows and the old prior peaks at the remaining four.
With U_G=ceil(G*product p/(p-1)), the old support satisfies

    ell <= U_G*(G-sum P_i)/D = l/D.

The code proves the following strict integer inequalities on every feature:

| Phase parity | ell gate | b=1+V/(1-ell) gate |
|---|---|---|
| c+d even | ell < 479/500 | b < 251/250 |
| c+d odd | ell < 467/500 | b < 401/400 |

The b gates are just 250*v < D-l or 400*v < D-l. The ell comparison uses
the integer threshold floor(D*L); it never multiplies an int64 array by
500. Before each potentially large integer multiplication the code asserts
a sufficient bound below 2^63. The only floating arithmetic prints diagnostic
values after the exact inequalities are already verified.

