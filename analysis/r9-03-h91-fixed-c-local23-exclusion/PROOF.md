# R9-03: the actual c=85/86 cubic gate is globally empty

This theorem concerns the fixed chart, not the integer cofactor.

## Theorem

Let gamma=39480499+2496966 sqrt(250), let n be any positive integer divisible by 24, and let X_n be the rational coefficient of gamma^n. Define c=85/86 and the original rational coefficients

    s=(2(1+c^2)X_n+4c)/(2cX_n+1+c^2),
    D=1-cs+c^2,
    a=(s-2c)/(D(s^3-2s)),
    b=a(s^2-1)-(1-c^2)/D.

Let B0=Q[xi]/(M), where M(T)=T^4+356T^3+49286T^2+356T+1. Then

    R(Y)=Y^3-4(b/a)Y-xi/a^2

is irreducible in B0[Y]. In particular no q,w in B0 and delta in {1,10} satisfy R(q)=0 and q=11xi delta w^2.

Consequently the theorem applies to every original frozen n=E+S(t0+T0u), u>=0: the literal E and S both vanish modulo 24. No change to n, its labels, the original cofactor, 9 positive/47 negative conditions, or e=73 is made.

## Proof

1. In (Z/23Z)[sqrt(250)], gamma=(10,17). Direct repeated multiplication gives gamma^12=(-1,0), gamma^24=(1,0). Thus X_n=1 modulo 23 whenever 24 divides n. The order is exactly 24 because gamma^8=(11,11) is not 1 and gamma^12=-1; these exclude maximal proper divisors 8 and 12.

2. At c=85/86 modulo 23, the values are

    c=5, 2cX+1+c^2=13, s=2, D=16, s^3-2s=4,
    a=20, b=4.

All required denominators are units. In ordinary rational arithmetic at X=1, a=43 and b=-42, whose reductions are precisely 20 and 4.

3. The quartic M has a simple 23-adic root xi_23 congruent to 2, because M(2)=0 and M'(2)=2 modulo 23. Hensel's lemma gives an embedding B0 -> Q_23, xi -> xi_23. (M is irreducible over Q: if s0^2=-11 then xi+xi^-1=-178+40s0, and the discriminant of the quadratic for xi has norm 2428800000, squareclass 3795, hence is not a square in Q(s0).)

4. Under this embedding, the monic polynomial R is integral over Z_23 and reduces to

    f(Y)=Y^3+13Y+10.

The following exact certificate establishes that f has no root in F_23:

    Y^23-Y = -11Y^2+5Y-11 (mod f,23),
    (-Y-9)f + (2Y^2-2Y-2)(-11Y^2+5Y-11) = 1 (mod23).

Thus gcd(f,Y^23-Y)=1. A cubic without a linear factor is irreducible.

5. If R had a root q in B0, its image in Q_23 would lie in Z_23 because it is a root of a monic integral polynomial. Reducing it would give a root of f, a contradiction. Hence R has no B0 root and, being cubic, is irreducible.

This also excludes R-roots in E0=B0(sqrt(xi),sqrt(10)): a root would generate a degree-3 B0 subextension of an extension of degree dividing 4, impossible by the tower law. Thus the exclusion can be fed directly into the general quadratic-norm criterion without relying on the previous two-class sharpening or local root uniqueness.

## Scope

The conclusion is exact and covers every positive original frozen index, not only a finite sample and not only a generic variable X. It closes the actual c=85/86 one-variable function family at its global-root gate. The proof uses a nonexistence certificate in one completion to prove a global nonexistence result. It does not mistake local solvability for a global solution.

The target integer V is obtained by specializing U at a K-valued point rho_n. A function-field nonnorm can specialize to a norm. Therefore no implication to V being a nonnorm is asserted; the tenth original Gaussian norm remains unknown.
