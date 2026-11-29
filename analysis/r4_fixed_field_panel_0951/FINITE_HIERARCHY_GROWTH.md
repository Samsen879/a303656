# Fixed finite Kummer fields suffice for the growing-panel theorem

## 1. Precise theorem and quantifier order

Fix the literal phase

    S(u,v)=3^(5+18u)+5^(200+9v), u,v>=0.

Rank its distinct integer values increasingly. For an integer n, write

    I(n)={(u,v):S(u,v)<n},
    H(n)=least rank whose positive residual n-S(u,v) is a sum of two integer squares,
    P_rho(n)={p prime:p=3 mod4, p<=rho*log n}.

A sum of two squares here need not be primitive. Define

    s0=1/sqrt((18log3)(9log5)),
    rho_*=(208-59s0)/215.

**Theorem.** For every fixed real `0<rho<rho_*`, there exist a fixed nonnegative integer R and a fixed positive constant C, followed by an infinite sequence of pairs `(N_j^+,N_j^-)` tending to infinity, such that:

1. `I(N_j^+)=I(N_j^-)`;
2. `P_rho(N_j^+)=P_rho(N_j^-)` as literal sets of prime columns;
3. every exact valuation `v_p(N_j^+-S(u,v))` and `v_p(N_j^--S(u,v))` agrees on this common domain and common prime set;
4. both targets have positive two-square witnesses, with `H(N_j^+)=1` and `H(N_j^-)=K_j`;
5. for either target and all sufficiently large j,

       K_j-1 >= (1/(2C))*(log N_j/loglog N_j)*sqrt(logloglog N_j).

The order is

    forall fixed rho < rho_*, exists fixed R,C, exists infinitely many pairs.

In particular, R and the number field below are chosen BEFORE the target height grows. No Chebotarev statement for an infinite extension, and no estimate uniform in a growing number-field degree, is used.

Two explicit sufficient choices are:

| observed rho | fixed R | field degree | C | eventual rank-separation coefficient |
|---|---:|---:|---:|---:|
|19/20=0.95|0|216|60,000|1/120,000|
|951/1000=0.951|1|5,832|60,000|1/120,000|

The main-table choices use the screen7 corollary in Section8.1 and `SCREEN_SEVEN_CERTIFICATE.md`. The general construction below first proves the independently closed screen12 version, which gives C=100000 and coefficient1/200000 at both cutoffs. The earlier elementary screen300 gives a further fallback with C=3,000,000 and coefficient1/6,000,000; it does not require finite interval integration. The exact Euler-moment certificate is explained in `EULER_MOMENT_CERTIFICATE.md`.

This is a theorem about constructed varying targets and their complete ordinary **phase** domains. It does not identify the original `N0=3^540+5^270+7986363`, solve its rank7/14 cases, or produce a norm-free target in its fixed570-row window. Both targets in this theorem do have a phase norm. The numerical constants below are sufficient construction parameters, not sharp barriers for the original conjecture.

## 2. Finite zero-label-avoiding sets

Put `A0=3^5*5^7`. For inert primes p other than3, use the following conditions:

- Q: both3 and5 are quadratic residues modulo p;
- C0: A0 is not a cube modulo p;
- F_r, r>=0: both3 and5 are `3^r`-th powers, while A0 is a `3^(r+1)`-th power but not a `3^(r+2)`-th power.

For fixed R, let `Z_R=Q union C0 union F_0 union ... union F_R`.

Every p in Z_R avoids every zero phase label. The Q case follows because -1 is nonsquare. In all other cases use the literal identity

    S(u,v)=0 modp  =>  A0=(-5^(23+v)*3^(-2u))^9 modp.

This already implies A0 is a cube. If both bases are `3^r`-th powers, the expression in parentheses is also a `3^r`-th power: -1 is such a power because3^r is odd. Hence A0 must be a `3^(r+2)`-th power, contradicting F_r.

This argument proves the finite sets are sufficient without using the complete zero-label classifier or the exact density97/312. As usual, the assertion that all residuals are p-units additionally requires choosing the target residue `N=0 modp`.

The conditions are disjoint. Q occurs at p=2 mod3, since an inert p with p=1 mod3 has `(3/p)=-1`. The other conditions require p=1 mod3. C0 prescribes failure at the cube level. The F_r prescribe distinct exact depths for the3-power class of A0.

Power classes are understood in the finite cyclic group: an element is a `3^h`-th power iff its discrete logarithm is divisible by `3^min(h,v3(p-1))`. In particular F_r forces `p=1 mod3^(r+2)`. If the3-primary order were smaller, the two power classes in its definition would coincide.

## 3. Fixed fields, their degrees, and the four-element fresh event

For fixed R>=0, set

    n_R=3^(R+2),
    K_R=Q(zeta_(n_R)),
    L_R=K_R(3^(1/3^R), A0^(1/n_R)),
    E_R=L_R(i,sqrt5).

When R=0, the first radical is the rational number3 and adds no extension.

### 3.1 The class of3 has full order

In `K_R^*/K_R^(n_R)`, the class of3 has order n_R. If its order were smaller, there would exist x in K_R with

    x^n_R=3^(n_R/3).

Then `(x^3/3)^(n_R/3)=1`. The cube map `mu_(n_R) -> mu_(n_R/3)` is surjective, so multiplying x by a suitable root of unity already in K_R would give a cube root of3 in K_R. That is impossible: `Q(cuberoot3)/Q` is not Galois, while every subfield of the abelian extension K_R/Q is Galois.

The root-of-unity adjustment is necessary; omitting it leaves a gap in this otherwise short argument.

### 3.2 Kummer independence and the exact degree

The radicals correspond to the Kummer classes of `3^9` and A0. In a relation

    (3^9)^a * A0^b in K_R^(n_R),

a normalized valuation at a prime of K_R over5 forces `n_R | 7b`, hence `n_R | b`, because5 is unramified in K_R. The remaining relation forces `n_R | 9a`, by the full order of3. Thus the generated Kummer group is exactly

    C_(3^R) x C_(3^(R+2)).

Kummer theory gives `[L_R:K_R]=3^(2R+2)`.

The rational radical field has degree at most this product, and its compositum with K_R attains this degree over K_R. It follows that its rational degree is exactly the product and that it is linearly disjoint from K_R. Therefore cyclotomic automorphisms really do extend by fixing the chosen positive radicals; this is not assumed without a degree check.

Complex conjugation inverts the odd-order Kummer translation group V. Its commutators with V contain all of V, since -2 is invertible on V. The quotient by V is abelian, so `[Gal(L_R/Q),Gal(L_R/Q)]=V`, and the maximal abelian subfield of L_R is precisely K_R.

The intersection with `Q(i,sqrt5)` is consequently contained in K_R. Its degree divides gcd(phi(n_R),4)=2. The unique quadratic subfield of K_R is `Q(sqrt(-3))`, whereas the quadratic subfields of `Q(i,sqrt5)` are `Q(i),Q(sqrt5),Q(sqrt(-5))`. Hence the intersection is Q. Therefore

    [E_R:Q]=4*phi(n_R)*3^(2R+2)=216*27^R.

### 3.3 Counting the fresh event F_R

The event forces p=1 mod n_R, so its cyclotomic Frobenius is the identity. Its translation on `3^(1/3^R)` is zero. Its translation on `A0^(1/n_R)` is one of

    3^(R+1), 2*3^(R+1).

The i sign is -1; the sqrt5 sign is unrestricted. There are exactly FOUR elements in this event. Requiring3 to be a3^R-th power is enough here: the A0 condition, and the fact that7 is invertible modulo3^R, then force5 to be a3^R-th power as well.

The event is conjugacy invariant. Cyclotomic conjugation scales both translations by a unit and permutes the two displayed nonzero values. Translation conjugation changes a translation coordinate by `(1-u)` times a quantity; here u=1 modulo the required power. The quadratic signs are central.

Consequently fixed-field natural-density Chebotarev gives

    density(F_R)=4/(216*27^R)=1/(54*27^R).

The quadratic part has density1/8 by the two progressions11 and59 modulo60. The cube-failure part has density1/6: in `Q(i,sqrt5,zeta3,A0^(1/3))`, of degree24, it consists of four elements. Thus

    delta_R := density(Z_R)
       =7/24+sum_(r=0)^R 1/(54*27^r)
       =97/312 - 1/(1404*27^R).

For a lower F_r inside E_R, the event has `4*27^(R-r)` elements. The total inside count therefore obeys `a_0=67`, `a_R=27*a_(R-1)+4`. Exact abstract-group checks for R=0,1,2 give67/216,1813/5832,48955/157464. These checks are in `kummer_hierarchy_group.py`; they do not replace the field-degree proof.

Only the finite density delta_R is used from now on. The number97/312 can be read simply as the limit of an explicitly known rational sequence; no theorem assigning it to an infinite set is needed for the growth construction.

Ramification is confined to2,3,5. The prime3 is treated separately: every phase label is a unit modulo3. The prime5 is not inert. These finite exceptions do not affect a prime-density coefficient.

### 3.4 A smaller and simpler algebraic input for the0.95 theorem

The degree216 common field is convenient but is not required for R=0. One may handle Q by the two ordinary progressions11 and59 modulo60, C0 in

    Q(i,zeta3,A0^(1/3)), degree12,

and F0 in

    Q(i,zeta9,A0^(1/9)), degree108.

For each of these Kummer extensions, the A0 class has its full required order immediately from the valuation7 at a prime over5. The binomials have discriminants supported at3 and5, so their splitting fields are unramified at2. Consequently adjoining i doubles their degrees. The C0 event has two elements out of12; F0 has two elements out of108. The two APs contribute1/8, giving the same

    1/8+1/6+1/54=67/216.

This proves the most robust0.95 density using a degree108 field and two elementary arithmetic progressions. It does not need the class-of3 full-order argument, the maximal abelian subfield calculation, or the intersection with Q(sqrt5). Those steps remain correct and are useful for the single-field presentation and the stronger R>=1 hierarchy, but they are not prerequisites for the R=0 result.

More generally one can omit sqrt5 from E_R and handle Q separately, reducing the largest Kummer field degree to108*27^R. Its fresh event has two elements. The degree216*27^R presentation above simply packages every condition into one field.

In this smaller-field route, even the semidirect splitting section and maximal abelian subfield calculation are unnecessary for the density. The field L_R is the splitting field of the two odd binomials; their discriminants are supported at3 and5, so L_R is unramified at2 and adjoining i doubles its degree. Every fresh event lies above the identity cyclotomic Frobenius and is counted directly in the Kummer kernel. Conjugation by an arbitrary Galois element scales the radical translations by its cyclotomic unit, regardless of how that element lifts; hence the two-element event is conjugacy stable. The full-order class of3 and the valuation-at5 independence still prove the kernel size for R>=1. This gives an alternative complete proof with fewer algebraic interfaces, while the single-field proof above remains independently valid.

## 4. Uniform prefix screening and the improved constant12

Here the two anchors are the first label `S0=S(0,0)` and `S*=S(t,0)`. Put `A=3^18` for this section. For inert7<=p<=z, choose `N-S0 modp^2` uniformly among units. A row w with p not dividing w-S0 is excluded to exact valuation one with probability1/p; a row congruent to S0 modulo p remains a unit. Independence is only between freely chosen finite CRT residues.

Writing `a_z=product_(7<=p<=z,p=3mod4)(1-1/p)` and `P_z` for the squarefree product, a row's exact survival probability is

    a_z * sum_(d|P_z,d|w-S0) 1/phi(d).

In the complete raw prefix under S(t,0), let K_raw be the row count and V the number of v-rows. For each d and each v, the congruence has at most one u-class modulo ord_d(A), hence at most

    K_raw/ord_d(A)+V

solutions in total. Since `ord_d(A)>=log(d+1)/log A` for d>1,

    expected survivors <= C_* a_z K_raw + V,

where

    C_*=1+log A*sum_(d>1, squarefree inert support>=7) 1/(phi(d)log(d+1)) <121.

A short uniform proof of convergence is to integrate the Euler product

    F(s)=product_(p>=7,p=3mod4)(1+p^(-s)/(p-1)).

One has `F(s)<=exp(1/6)*sqrt(3)*sqrt(1+1/s)` for0<s<=1, by comparison with the Euler products for zeta(1+s) and L(1+s,chi4). Thus the integral of F(s)-1 on(0,1] is less than5. For s>=1, use `F(s)-1<=exp(1/6)*sum_p p^(-s)/(p-1)`; its integrated tail is less than1/8. The total moment is less than6, giving C_*<121. The V error stays uniform because

    a_z*sum_(d|P_z)1/phi(d)=1.

Mertens' theorem in the fixed progression3 mod4 gives `a_z*sqrt(log z)->c<2`. Its constant is `(3/2)*sqrt((pi/2)*exp(-gamma)*product_(p=3mod4)(1-p^-2))`. No field degree grows in this analytic input.

The raw prefix count is `(18log3/(9log5))*t^2+O(t)`. Duplicate actual labels affect only O(tlog t) cells. Indeed, a collision with u>u' and v<v' forces

    1+v5(u-u')=200+9v

by LTE, so all but at most one occurrence in a duplicate class lie in an O(log t)-wide low-v strip. Thus the distinct rank K satisfies

    K=(18log3/(9log5))*t^2+O(tlog(t+2)),

and K_raw/K tends to1.

Choose

    T_z=lcm_(7<=p<=z,p=3mod4) ord_p(3^18),
    t_z=T_z*ceil(exp(2z)/T_z).

Since `log T_z<=psi(z)=(1+o(1))z`, one has `t_z~exp(2z)`. The two anchors agree modulo every screening prime and therefore are both units under every chosen screen residue. Their rank satisfies

    log K=4z+O(1), log S*=O(sqrt K).

The preceding elementary estimates already give the fallback constant300. The stronger result retains the exact order for d=7,11,19 in the same averaging argument. Put

    I=integral_0^infinity(F(s)-1)ds
     =sum_(d>1,squarefree inert support>=7)1/(phi(d)log d).

The independent standard-library directed-integer calculation in `euler_moment_fixedpoint.py` proves

    I <=40387704093358937867790778769/79228162514264337593543950336
      <13/25.

It bounds the Euler product using finite zeta and beta sums and exact product tails, then takes a left Riemann sum on1472 rational points. Its only transcendental evaluations are positively bounded Taylor series with outward integer rounding. A separate mpmath.iv implementation with different truncations also passes the bound. The complete derivation and reproduction instructions are in `EULER_MOMENT_CERTIFICATE.md`.

The exact orders of3^18 modulo7,11,19 are1,5,1. Replacing the three log estimates by these orders and using elementary rational log bounds gives

    C_ord :=sum_d1/(phi(d)ord_d(3^18))
      <1+(99/5)*(13/25)-9203/3600
       =157313/18000<9.

The same Mertens constant satisfies the sharper bound

    c^2<11520/6517<16/9,

using gamma>11/20, exp(11/20)>19/11, pi<22/7, and the factors at3,7,11. All auxiliary inequalities are checked with exact fractions in `screen_constant_rational.py`.

Combining C_ord<9, c<4/3, K_raw/K->1 and V*sqrt(log z)/K->0 gives, for all sufficiently large z, a finite residue choice with at most

    r <=12 K/sqrt(log z)

surviving earlier distinct labels. This constant is fixed before any target-height parameter is chosen. Both inequalities C_ord<9 and c<4/3 are strict, so their product has room for the vanishing raw/distinct-row and V errors. The number12 is not inferred by rounding a limiting product upward without controlling these errors.

## 5. Full-menu precision cost from a fixed finite density

Let `X=log H`, and observe all inert primes p<=rho X. The number J(H) of phase labels below H is at most

    Jhat(H)=s0^2 X^2+O(X).

At each p in Z_R, choose N=0 modulo p. This fixes valuation zero on the entire infinite phase with precision one. At every other prime, let e be the least exponent satisfying

    (p-2)*p^(e-1)>Jhat(H).

Jointly choose a residue class modulo p^e from the union of the p-2 allowed base residues modulo p. This union has at least `(p-2)*p^(e-1)` classes, more than the number of forbidden labels, so one can avoid every label below H modulo p^e. The base residue is chosen as part of this joint choice; the bound would not justify first fixing an arbitrary allowed base residue. The common congruence then fixes every exact valuation; both anchor residuals remain units.

Ignoring a total o(X) cost from p=O(X^(2/3)), the remaining nonzero-avoiding primes require precision three below s0X and precision two above it. Natural density for this one fixed field, followed by partial summation, gives

    log M <=(mu_R(rho)+o(1))X,
    mu_R(rho)=(1-delta_R)*rho+(1/2-delta_R)*s0,  rho>=s0.

The same linear expression is a valid upper bound when0<rho<s0, since it overestimates the corresponding piecewise cost.

At2 impose N=1 mod4, so both norm right-hand sides are1 mod4. At3 impose N=0 mod3. At the screening primes p<=z, retain the selected residue modulo p^2 and choose a higher lift avoiding all labels below H. Taking `p^(e-2)>Jhat(H)` suffices. Its total override cost is

    O(pi(z)log Jhat(H)+theta(z))=O(z^2/log z)=o(X)

on the height sequence below. It preserves all earlier exact-v1 exclusions. No frozen-screen error is treated as uniform without this bound.

## 6. Choosing R and C in the correct order

For a fixed rho<rho_*, set

    mu_*(rho)=(215rho+59s0)/312,
    g=2/3-mu_*(rho)>0.

The finite-level cost differs from this rational-limit cost by exactly

    mu_R(rho)-mu_*(rho)=(rho+s0)/(1404*27^R).

First choose a FIXED R making this less than g/2. Then choose a FIXED `C>24/g`. Define the growing target height by

    X=C*K*log K/sqrt(log z), H=exp X.

The resulting exponent satisfies

    theta=mu_R(rho)+12/C<2/3.

This proves the quantified parameter selection without taking a prime-density limit through an infinite field tower. Both anchors satisfy S*<H/2 eventually.

Assign each of the r surviving earlier labels a distinct new inert prime q_i in[X,2X], not dividing its difference from S*. The observed cutoff is below X for the present sufficient rho range. The prime pool has size `(1/2+o(1))*X/log X`; the demand is at most `(12/C+o(1))*X/log X`. The parameter choice gives12/C<1/3, and any one difference has only `O(sqrt K/log X)=o(X/log X)` prime factors in this interval. Greedy assignment is valid.

For Q=product q_i,

    log Q <=r log(2X) <=(12/C+o(1))*X.

Neither the constant12 nor the screen itself changes when C changes. For the elementary fallback, replace12 by300 and choose C>600/g; every subsequent argument is identical.

## 7. The unit-circle box bridge and exact odd valuations

The classical prime-modulus Weil bound, elementary stationary phase at higher prime powers, CRT, and Fourier completion give the following uniform estimate. Let m=4 times a product of powers of inert odd primes, A a unit at every odd prime, and A=1 mod4. In every translated T-by-T integer box,

    Z_m(A)=rho(m)*T^2/m^2+E_m,
    rho(m)=2m*product_(p odd,p|m)(1+1/p),
    |E_m| << 2^omega(m_odd)*tau(m)
             *(sqrt(m)log^2m + T/sqrt(m)logm).

For clarity, the complete Fourier estimate used is

    |C_m(h,k;A)| <=4*2^omega(m_odd)*sqrt(m)*gcd(h,k,m)^(1/2).

The mod4 factor4 is required; using2 is false at frequency(2,2), A=1, where the complete sum equals-8. At odd prime level the primitive-frequency sum is a Kloosterman sum with two nonzero parameters, since p=3 mod4 makes h^2+k^2 nonzero for a nonzero frequency. At higher powers, remove the common frequency power and use stationary phase. In Fourier completion the zero frequency must be removed before the divisor-weighted L1 bound. These are the exact scope conditions of the independently audited circle lemma.

Partition[H/2,H] at all phase shifts below H, and at all literal cutoff thresholds exp(p/rho). There are O(X^2) phase endpoints; the threshold p interval has bounded length rho log2, so only O_rho(1) further endpoints occur. A common gap of length `g_H >> H/X^2` remains. Inside this gap choose a closed subinterval J_H of length exactly `c_0 H/X^2`, for one sufficiently small fixed positive c_0, staying away from both gap endpoints. Both norm boxes below are fitted into this same J_H. This extra choice gives both the required lower width and the upper separation `|N_j^+-N_j^-|=O(N_j/log^2 N_j)`; a lower bound for the largest gap alone would not give the latter.

For each anchor separately choose a positive-coordinate square box of side `T=floor(c sqrt H/X^2)` such that every resulting norm plus its anchor lies in J_H. One may start x near the square root of an interior point minus the anchor, and y near1. The norm variation is `O(Tsqrt H+T^2)<|J_H|` for a sufficiently small fixed c relative to c_0; rounding errors O(sqrt H) are negligible. The two anchors use different translated boxes. The counting estimate is uniform under these translations.

For the negative anchor S*, combine the panel residue modulo M and the conditions `N=S_i mod q_i`. The resulting circle congruence has modulus `m_-=MQ<=H^(theta+o(1))`, with a unit right-hand side. The assigned difference condition ensures this at every q_i.

Bad points with `q_i^2 | N-S_i` satisfy one circle congruence modulo m_-q_i, still with unit right-hand side. Its main term is exactly1/q_i of the base main term. Hence the number of good points is at least

    rho(m_-)*T^2/m_-^2*(1-sum_i1/q_i)
       -|E_(m_-)|-sum_i|E_(m_-q_i)|.

Here sum_i1/q_i<=r/X=o(1). All factors2^omega, tau, r, q_i and powers of log m are H^o(1). The main term is at least `H^(1-theta+o(1))` and the leading error at most `H^(theta/2+o(1))`. Since theta<2/3, the main term wins. The T/sqrt(m) error is harmless relative to the main term because theta<1. Thus a good point exists, and every assigned earlier row has exact valuation one at its q_i. All earlier screen exclusions were preserved modulo p^2.

For S0, apply its own circle count modulo M in its own box. Its exponent mu_R<2/3 suffices; no auxiliary exclusions are needed. In particular an elementary one-coordinate M-step argument is not invoked when M may exceed sqrt H.

The two resulting targets lie in the same gap, have the same full ordinary phase domain, and share every exact observed valuation. The prime-cutoff endpoints make their literal prime-column sets equal. The positive anchor gives minimum1, and all earlier negative-anchor rows were excluded while S* is a norm, giving minimum K.

## 8. Rank scale and explicit screen12 choices

Since log N=X+O(1), log X/log K tends to1, and loglog X=log z+O(1),

    K=(1/C+o(1))*(log N/loglog N)*sqrt(logloglog N).

Subtracting1 and keeping half the leading coefficient gives the theorem's1/(2C).

The positive series for log((1+x)/(1-x)) yields

    log3>88583/80640  (five terms at x=1/2),
    log5>12838630564/7979586615  (seven terms at x=2/3).

Exact arithmetic gives

    162*(88583/80640)*(12838630564/7979586615)*591^2-10000^2
       =65018096199157/10030456800>0.

Therefore s0<591/10000.

For R=0, delta0=67/216, rho=19/20, C=100,000:

    theta < (149/216)*(19/20)+(41/216)*(591/10000)+12/100000
          =7199951/10800000
          =2/3-49/10800000.

For R=1, delta1=1813/5832, rho=951/1000, the same C gives:

    theta < (4019/5832)*(951/1000)+(1103/5832)*(591/10000)+12/100000
          =64799269/97200000
          =2/3-731/97200000.

The finite R=1 sufficiency has a particularly short explanation: S=0 forces A0 to be a ninth power; if both bases are cubes it forces A0 to be a27th power. Thus F1 is a valid extra zero-avoiding event without invoking the complete classifier.

For the displayed sufficient-cost inequality with its frozen precision budget, R=1 is also the first hierarchy level that passes at rho=0.951. The elementary upper bounds log3<11/10 and log5<17/10 imply s0>57/1000, since

    162*(11/10)*(17/10)*(57/1000)^2=49212603/50000000<1.

Consequently

    mu_0(951/1000)
      >(149/216)*(951/1000)+(41/216)*(57/1000)
       =2/3+1/6000.

Level0 therefore cannot satisfy this particular sufficient inequality, even if the auxiliary cost12/C were removed. Here mu_0 is an upper bound for the modulus cost, not a lower bound for every construction: its failing the gate does not prove that all degree216 methods fail. A better choice of nonzero holes or precision could improve the cost. This is only a negative control for the frozen budget, not an impossibility theorem.

These strict margins are small and asymptotic. No explicit practical starting N or efficient large-target search is asserted. The larger cutoff now retains the previous displayed rank coefficient1/200000, because the independent Euler-moment certificate reduces the screen constant from300 to12.

If one omits that finite integer integration, the elementary fallback screen300 with C=3,000,000 still gives the two strict gaps53/2160000 and107/3888000, respectively, and rank coefficient1/6,000,000. This remains a valid separate theorem rather than being silently replaced by the numerical certificate.

### 8.1 Final stronger corollary: screen7 and coefficient1/120000

The fixed finite order correction in `SCREEN_SEVEN_CERTIFICATE.md` strengthens the same uniform prefix screen to `r<=7K/sqrt(log z)`. Its consumer enumerates83,905 squarefree inert-supported d<=1,000,000 and certifies exact multiplicative orders, rather than upper exponents. The complete correction exceeds6. It already includes d=7,11,19; the earlier three-prime correction is not subtracted again.

Together with the directed Euler bound I<51/100, it gives

    C_ord<1+(99/5)*(51/100)-6=2549/500,
    C_ord*c<2549/375<7.

Consequently every occurrence of the auxiliary cost12/C in the construction may be replaced by7/C. All field, precision, unit-circle, ordinary-domain and literal-cutoff arguments stay the same. At C=60000 the two exact sufficient instances are

|rho|R|theta upper|gap below2/3|eventual rank coefficient|
|---|---:|---:|---:|---:|
|19/20|0|1439983/2160000|17/2160000|1/120000|
|951/1000|1|12959789/19440000|211/19440000|1/120000|

These are the final strongest explicit instances in the main table. The finite correction cutoff1,000,000 is fixed once and for all; it does not grow with z, H, the target, or the Kummer level. The independent screen12 and elementary screen300 arguments remain valid fallbacks.

## 9. Standard inputs, project audit files, and scope

The standard mathematical inputs are Kummer theory, fixed-field natural-density Chebotarev, fixed-progression PNT and Mertens, and the classical prime Weil Kloosterman bound. Higher-prime-power stationary phase and the exact valuation removal are included in the circle audit. No GRH, Artin primitive-root conjecture, factorization independence, or uniform effective Chebotarev estimate is assumed.

Primary sources checked:

- J.S. Milne, Class Field Theory, VII.A Theorem A.3 and V.3.23/V.3.26(d): https://www.jmilne.org/math/CourseNotes/CFT.pdf .
- A.V. Sutherland, MIT18.785 Lecture28, Theorem28.9 and Remark28.12: https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf .
- K.S. Williams, Mertens' Theorem for Arithmetic Progressions, J.Number Theory6(1974),353–359: https://people.math.carleton.ca/~williams/papers/pdf/057.pdf .

The exact circle proof and primary Weil source are supplied by the independent Weil audit in this research bundle. The earlier project file `UNIFORM_SCREENING_RATE_AUDIT.md` contains the predecessor uniform-prefix proof; its constants and C-dependence have been rechecked above.

The complete zero-label set can separately be shown to have density97/312 by the disjoint-layer union and an arithmetic-progression tail. This theorem does not need that statement: every chosen construction uses one fixed Z_R and one fixed E_R throughout the height limit.
