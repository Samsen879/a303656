# CORE-X142: A critical-height obstruction for congruence-generated planes

Following [X139](https://github.com/Samsen879/a303656/pull/3955), distinguish either base p=3 or p=5, write its actual power as e z² with z=p^k and e in {1,p}, and leave the other actual power as an outer shift. Let R=n−3^c−5^d. Use planes with normal (u,−v,w), where u,v>0, gcd(u,v)=1, and
     
    u ≡ 1, v ≡ 31 (mod 105)
    w ≡ 70 (mod 105) for p=3
    w ≡  0 (mod 105) for p=5.

For every n ≡ 815 (mod 840), every legal pair (c,d), and either orientation, there is no representation through any of the specified planes. This holds at arbitrary height, in particular on the critical shell, and includes R=0.

## Exact lift and obstruction

Put D=u²+v². For u a−v b=−w z, set t=v a+u b. Then

    t²=D R−w² z²,
    a=(−u w z+v t)/D, b=(v w z+u t)/D.

An integer t satisfying the first equation lifts exactly when both numerators are divisible by D. This gives the specified nonnegative coordinates when both quotients are nonnegative. The powers and target are unchanged. An equivalent one-variable restriction is obtained from any integer solution (a0,b0) of the plane equation by inserting (a,b)=(a0+v j,b0+u j), j integral, into the ternary norm. Such a solution exists for every z by gcd(u,v)=1 and has nonnegative translates because u,v>0.

Since n≡7 mod 8, odd c leaves R≡3 or 7 mod 8, outside the sum of two square residues. Hence c is even. In both orientations D≡2 mod 3, D≡2 mod 5 and D≡3 mod 7. The progression has n≡2 mod 3, n≡0 mod 5 and n≡3 mod 7.

* Distinguished 3, d≥1. Modulo 5, z=3^(c/2) is a unit, R≡−z² and w≡0. The required t²≡−2z² is a nonsquare.
* Distinguished 3, d=0 and c>0. Modulo 3, z≡0 and R≡1, giving t²≡2.
* Distinguished 3, c=d=0. Modulo 3, z=1, R≡0 and w≡1, again giving t²≡2.
* Distinguished 5, d≥1. Modulo 5, R≡−(3^(c/2))² and w≡0, including d=1 where z=1. Again the required t² is a nonsquare.
* Distinguished 5, d=0 and c>0. Modulo 3, R≡1 and w≡0, giving t²≡2.
* Distinguished 5, c=d=0. Modulo 7, z=1, R≡1 and w≡0, giving t²≡3, a nonsquare.

## Thin generator and full critical shell

Take u≡1 mod 210, v=u+30, and w=u+69 for p=3 or w=u+104 for p=5. These are explicit primitive normals since gcd(u,v)=gcd(u,30)=1. With H=floor(n^(1/4)), varying u in [H/2,H−104] gives Θ(H) normals in the shell [H/2,H] for each orientation.

The obstruction extends to a three-parameter family. Take u,v,w in [H/2,H] in the stated residue classes and impose gcd(u,v)=1. For each d coprime to 105, the number of u (or v) divisible by d is H/(210d)+O(1) by CRT. Divisors sharing a factor with 105 contribute zero. Möbius inversion therefore gives
     
    (H/210)^2 product_{ell prime, ell ∤ 105}(1−ell^(-2)) + O(H log H)

coprime pairs, and there are H/210+O(1) choices of w. Thus the excluded family has Θ(H³) primitive normals in each shell. The exclusion is pointwise and uses the restriction on t, rather than an upper bound on how many targets the planes can reach.

The progression contains actual represented integers with both exponents unbounded. For j≥1, 30²+23²+3^(12j)+5^(6j) lies in the progression, as seen modulo 8, 3, 5 and 7. The proof excludes the selected normal families and leaves other planes and A303656 open.

## Finite cross-check

An independent direct residue calculation enumerated the actual joint states (p^i mod 840, p^floor(i/2) mod 840, i mod 2) until the first repeated state. For every pair surviving the two-square residue test modulo 8, it enumerated (a,b) modulo 3, 5 and 7 satisfying the respective linear plane equation, with no use of the t identity. For each surviving power pair, at least one local norm test failed, in 91 distinct joint states for distinguished 3 and 98 for distinguished 5 (deduplicated by the two power residues and distinguished coordinate residue). The inverse formulas were also checked by substitution into both linear equations.
