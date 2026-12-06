# Exact local Steinberg operator limitation for the original divisor event

This is a separate extension audit. It does not alter the frozen v^21
continuous-support theorem, and it is NOT an every-physical-window
counterexample or a sign claim about the full automorphic trace.

## Statement

Let p>=5 be prime with p=1 modulo4, G=SL2(F_p), and let pi be its unitary
permutation representation on V=C[P1(F_p)], with counting inner product.
For g=[[a,b],[c,d]], define

    D(g)=1_(abcd=0),
    G_p=2(2p-1)/[p(p+1)],
    K_p=(1/|G|) sum_(g in G)(D(g)-G_p) pi(g).

Write A={0,infinity}, let 1 be the constant vector, and put

    u=1_A-2/(p+1)*1,
    v(x)=Legendre(x) for x in F_p^*, v(0)=v(infinity)=0.

Then K_p is self-adjoint and has the exact spectrum

    2(p-2)/[p(p+1)]   on u,
    -2/[p(p+1)]      on v,
    0                on their orthogonal complement.

Both displayed nonzero eigenvalues have multiplicity1; zero has multiplicity
p-1 on the full p+1 dimensional space. In particular

    ||K_p||=2(p-2)/[p(p+1)] ~2/p.                          (1)

The zero-sum subspace V0 is the p-dimensional Steinberg representation:
G is two-transitive on P1(F_p), so the permutation commutant has dimension2
and the orthogonal complement of constants is irreducible. Both u and v
belong to V0. Thus(1) is an actual Steinberg-component limitation.

## 1. Exact four-coset decomposition

Let B be the stabilizer of infinity, T the diagonal torus, and

    w=[[0,-1],[1,0]], N=T union wT.

Here |G|=p(p^2-1), |B|=p(p-1), |N|=2(p-1). The four entry-zero
conditions are the four cosets B,wB,Bw,wBw. Each g with exactly one
zero entry is counted once. A diagonal or antidiagonal matrix has two
zero entries and is counted twice. These are the only possible overlaps:
a matrix of determinant1 cannot have a zero row or column. Consequently

    D=1_B+1_(wB)+1_(Bw)+1_(wBw)-1_N.                       (2)

Equivalently D indicates that gA meets A, and(2) is the elementary identity
1_(|gA intersect A|>0)=|gA intersect A|-1_(gA=A).

Let P_B and P_N denote uniform averaging projections over the subgroups.
Since w^2=-I acts trivially on P1, W=pi(w) is a self-adjoint involution.
Taking the normalized representation sum of(2) gives EXACTLY

    T_D=(1/(p+1))(I+W)P_B(I+W)
                   -2/[p(p+1)]P_N.                       (3)

On constants, the first term is4/(p+1) and the second2/[p(p+1)],
so the constant eigenvalue is G_p. This also independently proves the
finite density |D|/|G|=G_p. Thus K_p=T_D-G_p P_G, where P_G is
projection onto constants. The centered operator kills constants exactly.

## 2. Restriction to the Steinberg space

B has precisely two orbits on P1: {infinity} and F_p. Therefore on V0,
P_B is the rank-one orthogonal projection onto

    f_infinity=delta_infinity-1/(p+1)*1,
    ||f_infinity||^2=p/(p+1).

Since W f_infinity=f_0, equation(3)'s first numerator is the rank-one
operator

    (I+W)P_B(I+W)=u u^*/||f_infinity||^2  on V0.

Furthermore

    ||u||^2=2(p-1)/(p+1),

so its nonzero eigenvalue before the1/(p+1) prefactor is2(p-1)/p.

The torus acts on F_p^* by square multiplication, and w acts by x -> -1/x.
Because p=1 modulo4, -1 is a square. Thus N has precisely the three orbits

    {0,infinity}, nonzero squares, nonzero nonsquares.

Its invariant space is spanned orthogonally by1,u,v. Accordingly P_N
on V0 is projection onto span{u,v}. Formula(3) now gives on u

    2(p-1)/[p(p+1)] - 2/[p(p+1)]
       =2(p-2)/[p(p+1)],

and on v gives -2/[p(p+1)]. On their orthogonal complement both terms
vanish. This proves the entire claimed spectrum symbolically for every
such prime, without extrapolating from finite matrices.

For completeness, self-adjointness also follows immediately from
D(g^(-1))=D(g); inversion just interchanges/signs the four entries.

## 3. The original Brun normalization does not remove the obstruction

For the exact original local factors

    y_p=(p+1)/(2p-1), c_p=(p-2)/(2p-1), q_p=1-2/p,

one has the identities

    ||K_p||/G_p = c_p,
    y_p ||K_p||/q_p = 2/(2p-1).                            (4)

Thus the centered original local factor -y_p(D-G_p), even after dividing
by its ordinary positive mean q_p, has operator norm asymptotic to1/p.
There is no uniform bound O(p^(-2)) for this full local operator. Indeed
p^2||K_p||=2p(p-2)/(p+1) tends to infinity, and u is an explicit extremizer.
The negative eigenvalue is genuinely of order p^(-2), but it cannot bound
the positive rank-one direction u. Estimating only that negative direction
would omit an actual Steinberg vector.

For left/right translates D'(g)=D(h1 g h2), where the transformations
preserve the determinant quadric, the corresponding centered operator
is multiplied on the left and right by unitary permutation operators.
If h1,h2 lie in GL2 rather than SL2, use the same permutation representation
of PGL2; determinant preservation ensures the change of variables still
permutes SL2. Its singular/operator norm is unchanged. Thus the Gaussian-
basis left/right formulation of the original local divisor event has the
same limitation.

## 4. Direct identification with the actual determinant24 norm event

This is not merely a similar four-zero event. Choose i in F_p with i^2=-1.
For the ORIGINAL matrix

    M=[[x+u,y+v],[v-y,x-u]], det M=24,

put

    L=[[1,i],[1,-i]], R=[[1,1],[i,-i]].

Direct multiplication gives

    (1/2) L M R = [[u+iv,x-iy],[x+iy,u-iv]].               (5)

Its determinant is (u^2+v^2)-(x^2+y^2)=-24, and the product of its four
entries is exactly m(m+24). Multiplying its first row by(-24)^(-1), which
exists for every relevant p>=5, changes the determinant to1 and preserves
all zero entries. Thus the original local norm-divisibility event is
EXACTLY D on SL2 in these coordinates.

For an original determinant24 HNF H and variable rho in SL2, substituting
M=H rho (or the corresponding opposite convention) into(5) gives an
invertible left/right change of variables whose determinants multiply to1.
The preceding unitary PGL2 argument therefore transfers the exact operator
norm to the actual original local source coordinates. This verification
uses the original norm halves, with no change to the local y_p or c_p.

## 5. Precise scope and next use

This exact calculation rules out a proposed UNIFORM extra local p^(-1)
gain obtained merely by replacing the centered D operator's norm with
O(p^(-2)) on the entire nonconstant permutation/Steinberg component.
It identifies both an explicit positive extremizing vector and a smaller
negative direction in the original finite local geometry.

It does not show that u occurs with the necessary source/target coupling
in every global automorphic representation, does not estimate the physical
radial multiplier, does not establish a negative total trace, and does not
produce an every-window counterexample. It therefore belongs in the
handoff as an ACTUAL LOCAL OPERATOR LIMITATION only. A later global argument
may still exploit additional structure excluding or cancelling the u
direction, or obtain gains after coupling levels and spectral parameters.

The root independently enumerated the full permutation matrices at
p=5,13,17,29,37 and found the same spectrum and exact D counts. This
symbolic audit was derived independently through subgroup projections;
the finite computations are controls, not the proof of the general formula.
