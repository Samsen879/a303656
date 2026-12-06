# Independent audit of the uniform unit-only moment and slow growing rate

## Verdict and scope

**Uniform screen.** The unit-only formulation has a uniform finite-prefix bound;
it avoids the finite-z interchange issue in the earlier Markov proof.
With the height choices below it proves a slowly growing rank distortion
for the full panel of all inert primes <=(1/2)log N, using coordinate CRT
and standard prime-distribution estimates. No Weil bound is needed.

This is a separate quantitative theorem. It does not replace the exact
fixed-13-prime rank-21,281 control, and it does not settle either N90 row.

## 1. Exact one-prime probability

Let `w0=3^5+5^200`, `Delta=w-w0`, and let p>=7 be inert. Choose
`N-w0 modp^2` uniformly among the p(p-1) units. If p does not divide Delta,
there are exactly p-1 choices giving `v_p(N-w)=1`; thus the probability is
exactly 1/p. If p divides Delta the candidate remains a unit and the
probability is zero.

Let R_z be the inert primes in [7,z], put

    a_z=product_{p in R_z}(1-1/p),
    P_z=product_{p in R_z}p.

For each fixed actual label w the exact probability of surviving every
exact-v1 screen is

    a_z * product_{p|Delta,p in R_z}(1-1/p)^(-1)
      = a_z * sum_{d|P_z,d|Delta} 1/phi(d).                 (1)

This is an equality. No heuristic independence of residual factorization
is involved: only independent choices of finite CRT residues are used.

## 2. Uniform finite-prefix count

Set `A=3^18`, `B=5^9`, `S_t=3^(5+18t)+5^200`. Let G_t be the full raw grid
under this actual shift cutoff, with K_raw cells and V v-rows. For every
squarefree d|P_z, gcd(d,A)=1. For fixed v, the congruence `w(u,v)=w0 modd`
has at most one u-class modulo ord_d(A). Hence

    #{(u,v) in G_t:d|w-w0} <= K_raw/ord_d(A)+V.             (2)

For d>1, because `d | A^ord_d(A)-1`,

    ord_d(A) >= log(d+1)/log A.

Taking the exact average (1), using (2), and separating d=1 gives

    E[surviving raw cells]
       <= C_* a_z K_raw + V,                              (3)

provided

    C_*=1+log A * sum_{d>1, squarefree inert support>=7}
                          1/(phi(d) log(d+1)) <infinity.  (4)

The error V is uniform in z: the factor multiplying it cancels exactly,

    a_z * sum_{d|P_z}1/phi(d)
       =a_z*product_{p in R_z}(1+1/(p-1))=1.

This cancellation is the key improvement over a pointwise/Markov estimate.

## 3. The Euler moment is finite: self-contained bound

Define, for s>0,

    F(s)=product_{p>=7,p=3mod4}(1+p^(-s)/(p-1)).

By nonnegative termwise integration,

    sum_{d>1}1/(phi(d) log d)=integral_0^infinity (F(s)-1)ds.

Compare F(s) with

    G(s)=product_{p>=7,p=3mod4}(1-p^(-1-s))^(-1).

Each local ratio is

    (1+p^(-s)/(p-1))*(1-p^(-1-s))
      =1+p^(-s)*(1-p^(-s))/(p(p-1)).

It lies between 1 and exp(1/(p(p-1))), so

    F(s)<=exp(1/6)*G(s),

using `sum_{n>=7}1/(n(n-1))=1/6`.

Put q=1+s, and let chi_4 be the real nonprincipal character modulo 4.
Euler products give, after including p=3 harmlessly,

    G(s)^2 <= zeta(q)/L(q,chi_4) * zeta(2q).

The alternating beta series gives `L(q,chi_4)>=1-3^-q>=2/3` for q>=1;
also `zeta(2q)<=2` and `zeta(1+s)<=1+1/s`. Therefore

    F(s)<=exp(1/6)*sqrt(3)*sqrt(1+1/s).                    (5)

This is integrable near s=0. For s>=1, every nonempty supported d is >=7,
so

    F(s)-1 <=7^(1-s)*(F(1)-1),

which is integrable at infinity. Thus (4) is rigorously finite. A conservative explicit bound is C_*<121. Indeed on (0,1], use
`exp(1/6)<1.2`, `sqrt6<2.5`, so F(s)<3/sqrt(s) and the integral of F-1 is
<5. On [1,infinity), put S(s)=sum_p p^(-s)/(p-1). Then S(1)<=1/6<.2,
`integral_1^infinity S(s)ds<=1/(6log7)<.1`, and
`F(s)-1<=exp(S(1))*S(s)<1.25S(s)`, so this tail is <.125. The entire
moment sum is <6, whence `C_*<1+18log3*6<121`.

This convergence depends on using the inert half of the primes. Blindly
replacing it by all primes would produce a nonintegrable 1/s singularity.

## 4. Distinct actual ranks; no false uniqueness assumption

The geometric cutoff grid differs from a rectangle by O(t) boundary cells,
and K_raw is Theta(t^2). If two different labels coincide with u>u',v<v',
then LTE at 5 gives

    1+v_5(u-u')=200+9v.

Thus every duplicate collision involves an O(logt)-wide low-v strip, whose
size is O(tlogt). The distinct-label count K_t therefore satisfies

    K_t=(18log3/(9log5))*t^2+O(tlog(t+2)),
    K_raw/K_t ->1.

The number of surviving distinct labels is at most the number of surviving
raw cells. Thus (3), with a fixed enlarged constant, gives for all large t

    some residue choice has r_z(t)<=C a_z K_t+O(t),        (6)

uniformly in z. No factor depending on the number of divisors of P_z appears.

Mertens' theorem in the fixed progression 3 mod4 gives

    a_z asymp (log z)^(-1/2).

A primary source is K. S. Williams, "Mertens' Theorem for Arithmetic
Progressions", Journal of Number Theory 6 (1974), 353-359:
https://people.math.carleton.ca/~williams/papers/pdf/057.pdf

The constant can be bounded explicitly. Let
`B3=product_{p=3mod4}(1-p^(-2))`. Williams's mod-4 formula gives

    a_z*sqrt(log z) -> (3/2)*sqrt((pi/2)*exp(-gamma)*B3)<2.

The factor 3/2 removes p=3. The coefficient is pi/2, not its reciprocal:
from ordinary Mertens, A1*A3~2exp(-gamma)/logz, while
`L(1,chi4)=A3/(A1*B3)=pi/4`; multiplying these identities confirms it.
Thus (3), K_raw/K_t->1, and V=O(t) imply, for all sufficiently large z on
the sequence below,

    r_z(t_z)<=300 K_t/sqrt(log z).                         (7)

The numerical 300 is deliberately conservative. No explicit starting z
is claimed.

The standard Mertens-product input should be named explicitly; a bare
statement `pi(x;4,3)~x/(2logx)` does not by itself supply a bounded-error
Mertens constant without the usual additional argument.

## 5. Anchor compatibility with a uniformly controlled period

Define

    T_z=lcm_{p in R_z}ord_p(3^18).

Since each order divides p-1,

    T_z | lcm(1,2,...,floor(z)),
    log T_z <=psi(z)=(1+o(1))z.

Choose

    t_z=T_z*ceil(exp(2z)/T_z).

Then `t_z~exp(2z)`, and S_(t_z)=w0 modp for all p in the screen. Every
screen residue used in Section 1 makes both anchors units. There is no
common square factor to extract in this unit-only version.

Let K=rank(S_(t_z)). Then

    K=(18log3/(9log5)+o(1))*exp(4z),
    log K=4z+O(1).

For each z use (7) to choose one concrete finite residue vector. This
vector may change with z; (3) is already uniform, so no forbidden exchange
of an R-dependent limit is being made.

