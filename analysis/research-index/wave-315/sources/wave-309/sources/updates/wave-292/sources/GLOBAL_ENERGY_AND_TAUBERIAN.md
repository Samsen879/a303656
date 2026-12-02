# A new full-conductor correlation interface

This note supplies a self-contained prime correlation theorem and its complete-cofactor Tauberian transfer. It is independent of the primitive shared-clock branch in #2281. The whole-window conclusion still requires the separate numerical certificate and the inherited physical finite-window bridges.

## 1. Exact coset formula

Let p be prime, and let A,B be multiplicative subgroups of F_p^* of cardinalities a,b. Put D=AB, h=|D|, and let rho be the collision probability of independent uniform A+B. Thus rho is the squared counting L2 norm of the additive convolution of the two uniform probability vectors. For a D-coset C put

    n_A(C)=#{x in A : x-1 in C},
    n_B(C)=#{x in B : x-1 in C}.

Then

    rho = 1/(ab) + [1/(abh)] sum_{C in F_p^*/D} n_A(C)n_B(C).    (1)

Indeed, the zero difference contributes 1/(ab). For each nonzero difference d, let R_A(d)=#{(x,y) in A^2:x-y=d}; this equals the number of x in A with x-1 in dA. In each fixed D-coset, the map d -> (dA,dB) has every fiber of size |A intersect B|=ab/h and maps onto all pairs of an A-coset and B-coset inside that D-coset. This proves (1) after summing nonzero differences. In particular,

    rho <= 1/(ab) + 1/h,
    rho <= 1/(ab) + N_b/(b h),                                  (2)

where N_b is an upper bound for |B intersect (1+C)| over all D-cosets C. The larger axis can be used in (2): henceforth rename axes so a<=b. Then b<=h<=ab<=b^2.

## 2. Elementary asymmetric intersection estimate

Let B,D be multiplicative subgroups of cardinalities b,h with B subset D. Suppose

    b >= 10^9,  b<=h<=b^2,  4(bh)^2 <= p^3.                      (3)

For every nonzero coset C of D,

    |B intersect (1+C)| < (12/5)(bh)^(1/3).                      (4)

### General auxiliary-polynomial lemma

Positive integers A,B0,C0,M suffice if

    A<=b, AB0<=h, A-1+b(B0-1)<p, M<p,
    AB0 C0 > M A + M(M-1)/2.                                   (5)

Under these conditions the intersection has cardinality at most

    [A-1+b(B0-1)+h(C0-1)]/M.                                   (6)

To prove this, take a polynomial over F_p

    Psi(x)=sum_{i<A,j<B0,k<C0} lambda_ijk x^(i+bj)(x-1)^(hk).

For an intersection point, x^b=1 and (x-1)^h=c, where c is fixed and nonzero for the coset. After multiplying the m-th formal derivative by x^m(x-1)^m, substitution of these two identities leaves a polynomial in x of degree at most A-1+m. Requiring all its coefficients to vanish gives at most A+m homogeneous linear equations. For m=0,...,M-1, the number of equations is at most MA+M(M-1)/2. Therefore (5) provides a nonzero coefficient vector.

The resulting Psi is not the zero polynomial. Choose the least k with a nonzero coefficient polynomial F_k(x)=sum lambda_ijk x^(i+bj). It has at most AB0 distinct exponents, all below p; distinctness follows from A<=b. If Psi were zero, F_k would be divisible by (x-1)^h. A nonzero polynomial with t distinct exponents below p cannot have multiplicity >=t at x=1: its first t formal derivatives form the falling-factorial Vandermonde matrix, whose determinant is the product of the nonzero exponent differences. Since AB0<=h, this is a contradiction.

At each intersection point all first M derivatives vanish, so its multiplicity is at least M; M<p ensures the required factorials are nonzero. Comparing the total degree gives (6).

### Explicit rounding for (4)

Put z=(bh)^(1/3) and choose

    A=floor(4z/5), M=floor(8z/5), B0=floor(h/A),
    C0=floor([MA+M(M-1)/2]/(AB0))+1.

Then z>=10^6 and

    .799999z <= A <= .8z,
    1.599999z <= M <= 1.6z,
    A/h <= .8*b^(-1/3) <= 1/1250.

A<=b and AB0<=h are immediate. Also

    D0:=A-1+b(B0-1)
       < z^3/A + A < (4/3)z^2.

From (3), z^2<=p/4^(1/3)<2p/3. Hence D0<8p/9<p, and M<p as well. The last inequality in (5) follows from the definition of C0.

Finally, (6) and the floor defining C0 give

    N <= D0/M + h/B0 + h(M-1)/(2AB0)
      < z/[.799999*1.599999] + .501
         + (1.6z)/(1-.0008)
      < 2.383z < 2.4z.

All displayed decimal constants here are exact terminating rational numbers. Their inequalities are checked by the accompanying rational verifier; none is a floating-point proof input.

## 3. The complementary finite-field range costs only 3/p

For all B,D and every D-coset, multiplicative-character expansion gives

    N_b <= bh*(p-2)/(p-1)^2 + sqrt(p) < bh/p+sqrt(p).             (7)

To see the normalization explicitly, expand the two indicators as averages of characters trivial on the respective subgroup, extending every character by zero at zero. The all-trivial pair contributes (p-2)/[(p-1)^2/(bh)]. Every other Jacobi sum has absolute value at most sqrt(p); the sum of the absolute values of its prefactors is less than 1. The Jacobi estimate follows from the Gauss identity J(chi,psi)=tau(chi)tau(psi)/tau(chi psi) when all three characters are nontrivial, |tau(chi)|=sqrt(p) by additive orthogonality, and the elementary value of modulus 1 in the remaining nontrivial cases.

When bh>p^(3/2)/2, (7) and (2) imply

    rho < 1/(ab)+3/p.

Combining this with (4), for every prime p and actual subgroups with max(a,b)>=10^9,

    rho(p) <= 1/[a(p)b(p)] + (12/5)/[bmax(p)h(p)]^(2/3) + 3/p, (8)

where bmax=max(a,b), h=lcm(a,b). This is valid for the actual <3>,<5> orbits. No primitive-frequency restriction or equidistribution hypothesis occurs in (8).

## 4. Positive full-cofactor transfer

Let P0=2 times the inert primes through 35801. Define

    J(x)=sum_{(m,P0)=1} (1/m) min(x, 1/ord_m(3)).

The inherited cofactor theorem from #2284 says, for 0<x<=1/35801,

    J(x) < r0*x*[a0*log(1/x)+b0],
    r0=15/37, a0=297/250, b0=86/125.                            (9)

J is increasing and subadditive, directly from min(x+y,c)<=min(x,c)+min(y,c). If p is unretained, projection of the same actual two-exponent collision to p and its complete cofactor m gives

    rho(p^nu m) <= min(rho(p),1/ord_m(3)) for (p,m)=1.

Summing all nu>=1 and enlarging the positive cofactor set gives an upper charge J(rho(p))/(p-1). Applying (8), subadditivity and (9) gives separate diagonal, asymmetric, and 3/p charges. Every mixed conductor is covered. Repeated prime powers in the cofactor are retained.

The new 3/p charge can safely be paid as 9/Z, three times #2284's 3/Z payment for 1/p, because J(3x)<=3J(x). A smaller charge needs its own analytic derivation. The diagonal 1/(ab) is a separate term; it cannot be silently replaced by 1/p because ab can be smaller than p.

Conductors omitted only through too-high powers of retained primes are still covered by #2284's independent all-prime-power argument. That term must be added unchanged unless separately improved.

## 5. Exact two-CDF Frechet--Tauberian integral

Fix integer Z,H3,H5 with log Z>=40, min(H3,H5)>=10^6 and max(H3,H5)>=10^9, and Q a finite common multiple of q_Z,L3(H3),L5(H5). Use the inherited constants

    A3=167/500, A5=49/100,
    B3=3339/10000, B5=4891/10000,
    ell=9999/10000, C=391/100,
    KZ=Z*(10001/10000)/[(Z-1)log Z], H=max(H3,H5).

For q>=0 define

    u3(q)=max(H3,sqrt((q+B3 H3^2)/A3)),
    u5(q)=max(H5,sqrt((q+B5 H5^2)/A5)),
    b(q)=max(u3(q),u5(q)),
    h(q)=max(b(q),(q/C)^(2/3)),
    Phi(x)=r0*x*[a0*log(1/x)+b0].

Then the complete unretained-prime charge from (8) is bounded by

    9/Z + KZ * integral_0^infinity
      { Phi(1/[u3(q)u5(q)])
        + Phi((12/5)/[b(q)h(q)]^(2/3)) }
      dq/(ell Z+q).                                           (10)

The all-retained-prime high-power term described in Section 4 completes the full mixed tail.

### Why (10) is a rigorous correlation bound

The retained-LCM subtraction gives base-order log-mass CDFs

    M3(t)=A3*t^2-B3*H3^2, M5(t)=A5*t^2-B5*H5^2,

above the corresponding retained threshold; below that threshold there are no unretained primes. Positive prime packing converts each to a reciprocal CDF KZ log(1+Mj(t)/(ell Z)).

For bmax(p), both order conditions apply, so its log-mass CDF is bounded by min(M3(t),M5(t)). For h(p), the elementary rank-two theorem in RANK_TWO_PACKING.md gives C*t^(3/2). Moreover h(p)>=bmax(p), so the reciprocal CDF for h can be intersected with the bmax CDF. The inverse envelopes in the q coordinate are exactly u3,u5,b,h above, including any initial atom at the retained thresholds.

For g(x,y)=Phi(c/(xy)^alpha), direct differentiation gives

    g_xy = r0*c*(xy)^(-alpha-1)*alpha^2
             *[a0 log((xy)^alpha/c)+b0-2a0].                    (11)

Both kernels in (10) have alpha=1 or 2/3. On their entire domain, the effective reciprocal K=(xy)^alpha/c is much larger than 35801, so (11) is positive; g decreases in both arguments and vanishes at infinity. Therefore

    g(x,y)=integral_x^infinity integral_y^infinity g_uv(u,v)du dv.

Tonelli bounds the real joint CDF by the smaller of its two marginal upper CDFs. That smaller-CDF measure is exactly the pushforward of

    KZ*dq/(ell Z+q)

under the respective inverse envelopes. This proves (10). This is an upper bound valid under arbitrary actual correlation, not an independence assumption and not a claim that the extremal coupling is realized by primes.

For the asymmetric term, the inverse envelopes grow as b(q)~q^(1/2) and h(q)~q^(2/3), so its diagonal kernel has exponent (2/3)(1/2+2/3)=7/9. This explains the possible improvement from the older 3/4 scale. The actual finite-Z conclusion comes from the full integral and certified constants, not from this asymptotic observation.

## 6. What the new theorem does not by itself certify

Formula (10) is a complete mixed-tail bound. It does not include the finite-exponent comparison, adaptive weight, repeated-label diagonal in the physical window, or either physical endpoint. An s=67 whole-window theorem requires inserting a certified numerical upper bound for (10) into the inherited finite-window inequality and separately retaining all of those charges and the denominator floor(2X)-floor(X).

## 7. A closed rational certificate at the proposed s=67 parameters

The new tail already passes without using the retained-LCM subtraction in the new two-CDF integral. This gives a much shorter independent certificate.

Fix

    Z=19*2^61=43811017175060185088,
    H3=38000^2, H5=35000^2,
    Q=lcm(q_Z,L3(H3),L5(H5)).

Write E=ell Z, H=max(H3,H5), Hmin=min(H3,H5). The max-order CDF is bounded by KZ*log(1+A3*t^2/E), and the joint-subgroup CDF by KZ*log(1+C*t^(3/2)/E). Drop their retained subtractions and use the quantile lower bounds

    b(q)>=max(H,sqrt(q/A3)),
    h(q)>=max(H,(q/C)^(2/3)).

For the asymmetric term, put alpha=7/9 and

    C0=(12/5)*(A3^3*C^4/E^7)^(1/9),
    B0=a0*log(1/C0)+b0,
    rho0=(12/5)/H^(4/3).

After q=Et, its local upper bound x satisfies

    x<=min(rho0,C0*t^(-alpha)),  C0<=rho0<1/35801.

For every t>0,

    Phi(x) <= r0*C0*t^(-alpha)
              *[B0+a0*alpha*max(log t,0)].                      (12)

For t>=1 this follows by monotonicity. For t<1, put u=C0*t^(-alpha). If u<=rho0, then Phi(u)<=r0*u*B0 because log t<=0. If u>rho0, then log(1/rho0)<=log(1/C0), so Phi(rho0)<=r0*rho0*B0<=r0*u*B0. This proves the clamp inequality without evaluating Phi outside its monotone domain.

Now

    integral_0^infinity t^(-alpha)/(1+t) dt = pi/sin(pi*alpha),
    integral_1^infinity t^(-alpha)*log(t)/(1+t) dt <= 1/alpha^2.

The elementary inequalities pi<22/7 and sin(2pi/9)>16/25 give pi/sin(7pi/9)<275/56. Consequently the asymmetric contribution is less than

    KZ*r0*C0*[B0*(275/56)+a0/alpha].                             (13)

For the diagonal, a(p)b(p)>=Hmin*bmax(p). Put

    Cd=sqrt(A3)/(Hmin*sqrt(E)), Bd=a0*log(1/Cd)+b0.

The same argument with alpha=1/2 and cap 1/(Hmin*H) gives a diagonal contribution below

    KZ*r0*Cd*[Bd*(22/7)+2*a0].                                  (14)

Finally add the safe 9/Z prime baseline and the inherited complete retained-prime-power term

    (53/10)*r0*[a0 log H3+b0]/[H3 sqrt(Z) log Z].                 (15)

`verify_closed_tail.py` certifies (13)--(15) with independent, deliberately coarse rational enclosures. Their sum is strictly less than

    88555988293445259349602761634970469482108659 /
    30052920499728634936568053760000000000000000000000000000000
      < 3/10^15.

The first rational is itself an upper bound, not an equality for the true tail. Its decimal display is 2.946668304474598e-15. The proof and verifier therefore give the complete mixed-conductor inequality

    sum_{(d,P0)=1, d∤Q} rho(d)/d < 3/10^15.                     (16)

This uses full order LCMs in Q. A first-power-only modulus would not justify (15) as stated. Full Q obeys the same safe size bound log Q<=1.001Z+A3H3^2+A5H5^2 and has the same prime support used for Q_I; the separate physical-window audit must explicitly use that choice.
