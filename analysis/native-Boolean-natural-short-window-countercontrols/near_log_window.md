# Near-logarithmic true Boolean countercontrol, fixed W=3

## Theorem and scope

Write K=K_LR, P_3=3/4 and theta_X=8K/(3 sqrt(log X)). There are arbitrarily large X, lengths H, and two distinct numerical labels in the original native rectangle,

    s=3^c+1, t=3^c+25, t-s=24,
    2 sqrt(X)<=3^c<=X/2, 5^0,5^2<=sqrt(X),

such that

    H ~ [9/(640 K^2)] log X / sqrt(log log X).

Use the actual sample

    Omega_X={n: X<n<=X+H, n=1 (mod 4),
                 v_3(n-s),v_3(n-t) both even}.

On this sample both remainders have odd part 1 modulo 4 and are coprime. The two true Boolean indicators satisfy

    E_Omega b(n-s)=theta_X(1+o(1)),
    E_Omega b(n-t)=theta_X(1+o(1)),
    b(n-s)b(n-t)=0 identically,
    Cov_Omega(b(n-s),b(n-t))=-theta_X^2(1+o(1)),
    E_Omega[(b(n-s)-theta_X)(b(n-t)-theta_X)]
        =-theta_X^2(1+o(1)).

The number of actual true values on each side tends to infinity. Thus the construction is not merely a translated finite-support pattern. It attains the asymptotic Frechet lower bound with the stated correct marginal centers.

This is a counterexample to all-window uniform covariance bounds at the stated short scale. W=3 is fixed. It does not assert the same scale for the growing W of the separate root construction; it does not contradict dyadic or almost-all-window estimates.

## Standard analytic inputs

Only the following standard unconditioned facts are needed, in addition to elementary norm arithmetic and CRT.

1. Landau's theorem: the number B(H) of positive integers <=H that are sums of two squares is (K+o(1)) H/sqrt(log H). Balog--Wooley, author PDF, equation (1.1): https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf .
2. Linnik's theorem with the safe exponent 6: every reduced class a modulo q contains a prime <=C q^6, for an absolute effective C. Xylouris, Acta Arithmetica 150 (2011), Theorem 1.1, proves the stronger exponent 5.18: https://www.impan.pl/shop/publication/transaction/download/product/83078 . The precise record is not needed.
3. The prime number theorem in the fixed class 1 modulo 4, used to choose D~40 sqrt(log H), and in the fixed class 1 modulo 24 for the original-slice version in Section 5. Chebyshev's ordinary bound suffices for the small-prime modulus cost.

No shifted Boolean pair asymptotic or independence assumption is used.

## 1. Constructing an exactly specified norm cluster

Let H tend through positive integers. Choose the least prime D=1 (mod 4) with D>=40 sqrt(log H); then D~40 sqrt(log H), and D>27 for sufficiently large H. We shall construct N=D y^2 for an odd integer y. In the whole offset range

    -27<=u<=H-4,

we arrange the exact identity

    b(N+u)=1  iff  u=D j^2 for an integer j>=0.

All N+u are positive.

### Small-prime removal

For each inert p<=H+28, take a_p to be the smallest positive integer such that p^(2a_p)>H+28, and impose y=0 modulo p^a_p. Then p^(2a_p) divides N. If a positive u<=H has an inert prime with odd valuation, its valuation in N+u is the same, since the p-adic valuation of N is strictly larger. Thus every positive u that is not a sum of two squares is already excluded.

The logarithm of this part of the modulus is O(H). Indeed a_p<=1+log(H+28)/(2 log p), and Chebyshev gives both sum_{p<=H+28} log p=O(H) and pi(H+28) log(H+28)=O(H).

### The remaining repair set

Let R_H consist of the 27 negative offsets and all positive norm offsets u<=H-4 except those of the form D j^2. Hence

    |R_H| <= B(H)+27 = (K+o(1)) H/sqrt(log H).

For each u in R_H we choose a distinct inert prime q_u>H+28 such that

    (Du/q_u)=-1,
    q_u <= C_1 (D H^2)^6,

and impose

    D y^2+u=q_u (mod q_u^2).

This quadratic congruence is soluble. Modulo q_u its right side asks for

    y^2=-u/D,

whose Legendre symbol is (-1/q_u)(Du/q_u)=(-1)(-1)=1. The root is a unit, so it lifts to a root for the prescribed target modulo q_u^2. Consequently each repaired N+u has valuation exactly one at q_u.

### Proof of fresh polynomially bounded repair primes

Since Du is not a positive square, its quadratic character is nonprincipal. There is a reduced residue a modulo 4D|u| with

    a=3 (mod 4), (Du/a)=-1.

If the quadratic character equals the character modulo 4, the two conditions agree; otherwise the two nontrivial quadratic characters are independent. This also covers the negative offsets.

Fix an auxiliary prime R in (4H+200,8H+400), using Bertrand's postulate. Then R is coprime to 4D|u|. Choose b in the integer interval (H+28,R) which differs modulo R from every previously selected q. There are more such choices than the total number of previous repairs, which is at most H+27. CRT gives a reduced class modulo (4D|u|)R combining a and b. Linnik supplies a prime q in this class with q<=C((4D|u|)R)^6<=C_1(D H^2)^6. Its residue b ensures q>H+28 and that q is new. This proves all requirements with a common absolute polynomial bound.

### CRT and its cost

Combine y=1 modulo 2, the small-prime divisibility conditions, and one lifted root modulo q_u^2 for every repair. Let L_H be the product modulus and y_0 its residue. All moduli are coprime. The polynomial bound gives

    log q_u <= (12+o(1)) log H,
    log L_H <= (24K+o(1)) H sqrt(log H).

Any y=y_0+L_H v has all the required exclusions. On the other hand, D is a sum of two squares, so every

    N+D j^2=D(y^2+j^2)

is a true sum of two squares. Therefore the exact norm-cluster identity follows, with no assertion about any untested offset outside the specified finite range.

## 2. Height calibration

Set A=16K^2/9. Choose the first positive y in its CRT class with

    y >= D^(-1/2) exp(A D H/2).

This is close to the desired height because

    (A D H/2)/(H sqrt(log H)) -> 320K^2/9 > 24K.

For the strict inequality it is enough that K>=3/4 (already supplied by the p=3 Euler factor), since 320K/9>=80/3>24. Thus the target divided by L_H tends to infinity exponentially, and

    log N = A D H + o(1).

Since D~40 sqrt(log H), this gives

    H ~ [9/(640K^2)] log N / sqrt(log log N).

## 3. Exact low-prime sampling and Boolean moments

Before translation use labels 4 and 28 on the interval (N,N+H]. Define Omega by n=1 modulo 4 and both 3-adic valuations even.

The gap is 24, whose 3-adic valuation is one. Hence both valuations are even exactly when neither remainder is divisible by 3: if they are divisible by 3, at least one has valuation exactly one. Consequently

    C_H=|Omega|=H/6+O(1).

Also N is divisible by a high even power of 3 and N=1 modulo 4. The true points on the first side are n=N+4+D j^2, with D j^2<=H-4; on the second they are n=N+28+D j^2, with D j^2<=H-28. The sampling requirements are exactly

    j even and 3 does not divide j.

Writing J_1=floor(sqrt((H-4)/D)) and J_2=floor(sqrt((H-28)/D)), the exact positive counts are

    m_i=floor(J_i/2)-floor(J_i/6)
       =(1/3) sqrt(H/D)+O(1).

The supports are disjoint: simultaneous positivity would require D(j_1^2-j_2^2)=24, impossible for the prime D>27. Moreover, both remainders are odd and are units at 3, so their gcd, which divides 24, is one.

Therefore

    E b_i=m_i/C_H=(2+o(1))/sqrt(DH),
    E b_1 b_2=0,
    Cov(b_1,b_2)=-m_1m_2/C_H^2=-(4+o(1))/(DH).

The height calibration gives

    theta_N=8K/(3 sqrt(log N))=(2+o(1))/sqrt(DH).

This proves both the marginal calibration and the sharp negative covariance, including the same conclusion for centering at theta_N rather than the exact finite means.

## 4. Native rectangle embedding

Choose c to be the largest odd integer at most (3/4) log_3 N and put k=3^c-3, X=N+k. Translate n by k. Then k=0 modulo 4, and labels 4,28 become 3^c+1,3^c+25. Both lie in the native rectangle for sufficiently large H, X/N->1, and all remainders, actual low-prime conditions, support identities, and coprimality are preserved. Also theta_X/theta_N->1.

This completes the claimed infinite true-integer countercontrol.

## 5. Stronger transplantation to the original mod-216 slices 71 and 179

The same construction and the same leading window constant hold separately on each of the **single fixed progressions** n=71 (mod 216) and n=179 (mod 216). Here all low gates at W=3 are automatic; no extra selection within the progression is needed.

Choose instead the least prime

    D=1 (mod 24), D>=160 sqrt(log H),

so D~160 sqrt(log H), and calibrate the height with A=4K^2/9. The CRT construction of the exact support b(N+u)=1 iff u=D j^2 is unchanged. Since y is odd and divisible by a sufficiently high power of 3, one has

    N=D y^2=81 (mod 216).

The target logarithmic height divided by H sqrt(log H) is again A D/(2sqrt(log H)) ->320K^2/9, so the proof that it exceeds the CRT cost is literally the same. In particular,

    H ~ [9/(640K^2)] log N / sqrt(log log N).

Now choose c to be the largest **even** integer at most (3/4)log_3 N. Then c>=4 eventually, k=3^c-3=78 (mod 216), and the native labels are s=3^c+1 and t=3^c+25. The two desired progressions translate back to base progressions n=209 and 101 modulo 216, respectively.

For the true first-side sites n=N+4+D j^2 and true second-side sites n=N+28+D j^2 the required congruences are:

| Native n mod 216 | First-side D j^2 mod 216 | Second-side D j^2 mod 216 |
| --- | --- | --- |
| 71 | 124 | 100 |
| 179 | 16 | 208 |

Every entry has exactly four roots j modulo 216. To see this, D=1 modulo 24 implies D=1 modulo 8 and that D is a square unit modulo 27. Modulo 27 the targets are 16 or 19, both nonzero squares (4^2 and 10^2); hence there are exactly two roots. Modulo 8 the targets are 4 or 0, each with exactly two roots. CRT gives four roots modulo 216.

Consequently, in either fixed progression,

    C_H=H/216+O(1),
    m_i=(1/54)sqrt(H/D)+O(1), i=1,2,
    E b_i=(4+o(1))/sqrt(DH).

The exact finite counts can differ by O(1). With A=4K^2/9 the original center satisfies

    theta_X=8K/(3 sqrt(log X))=(4+o(1))/sqrt(DH).

The supports are disjoint as before because D does not divide 24. The remainder residues are 205 and 181 in slice 71, and 97 and 73 in slice 179; all are 1 modulo 4 and units at 3. Thus all W=3 even-valuation conditions, the odd-part condition, and coprimality hold at every sampled integer.

This proves on each of the original fixed slices

    E b_1 ~ E b_2 ~ theta_X,
    E b_1 b_2=0,
    Cov(b_1,b_2)/theta_X^2 -> -1,
    E[(b_1-theta_X)(b_2-theta_X)]/theta_X^2 -> -1,

with the same near-logarithmic window length and with the number of true points on each side tending to infinity. The two-slice result can be obtained from the same sequence of N,H,D and native labels; it is not necessary to change the construction between slices.

## 6. Quantitative abundance at every sufficiently large dyadic scale

The exceptional windows need not occur on just one sparsely selected sequence of outer scales. Put

    kappa=9/(640K^2),
    delta=1/2-27/(80K)>1/20.

For **every sufficiently large real Y**, set

    H=floor(kappa log Y/sqrt(log log Y))

and choose D as in Section 5, then construct the same scalar CRT class y_0 modulo Q_H. One has, uniformly as Y tends to infinity,

    (4K^2/9)DH/log Y -> 1,
    log Q_H/log Y <=27/(80K)+o(1).

Take every y in this CRT class in the real interval

    sqrt(Y/D)<=y<=sqrt(3Y/(2D)).

The number of such y is at least

    Y^(delta-o(1)) >= Y^(1/20)

for all sufficiently large Y. The strict inequality delta>1/20 follows from K>3/4, already from the p=3 and p=7 Euler factors. Each N=D y^2 lies in [Y,3Y/2] and gives the same exact norm-cluster pattern.

Choose **one common even c** as the largest even integer at most (3/4)log_3 Y, and put k=3^c-3. All corresponding starts X=N+k lie in [Y,2Y] for sufficiently large Y. The same two numerical native labels 3^c+1,3^c+25 and the same H work for every such start. The fixed residue N=81 modulo 216 is common to all the anchors, so both slice counts and both true-support counts are exactly the same finite integers throughout the family. Only theta_X varies, by a relative O(1/log Y), and all the calibrated covariance limits therefore hold uniformly over these starts.

The windows are disjoint: consecutive permitted y differ by at least Q_H>=1, so their N differences are at least 2sqrt(DY), which is much larger than H. Thus each sufficiently large dyadic scale contains at least Y^(1/20) disjoint, actual, calibrated negative-covariance windows, for the same pair of native labels, simultaneously on both slices 71 and 179.

This abundance statement still does not refute an almost-all-window result. The particular family constructed here has at most O(sqrt Y) starts, so the union of its intervals has size O(Hsqrt Y)=o(Y). No upper bound for all exceptional windows is asserted.
