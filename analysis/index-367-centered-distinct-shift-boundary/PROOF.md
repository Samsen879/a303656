# Exact centered off-diagonal with grouped numerical shifts

This is a finite certificate and a shared-height cancellation.
#197 supplies literal shifted raw prefixes, #1156 uses physical
centering, and #1632 keeps actual entering heights in a reference
profile. The new cancellation below is on the **distinct-value
centered** block. It also gives an exact countercontrol to
interchanging the raw, projected and centered diagonals.

## Exact finite decomposition

On Omega=(X,2X] intersect Z (optionally in a fixed slice), use the
actual cells a at the chosen profile modulus and let N_a be their
literal nonempty sizes. For a target slice use a refining modulus.
Let m_s count the original distinct exponent pairs with shift s.
Set R_s(n)=r_2(n-s), with r_2 negative zero and r_2(0)=1. The Gaussian
sum is sum_s m_s R_s. Grouping preserves m_s^2 on the common-value
diagonal, including two different labels with the same shift.

For a cell write T_s=sum R_s and C_st=sum R_s R_t, with both sums
over the actual targets in that cell.
The actual centered covariance is C_st-T_s T_t/N_a. Thus the
distinct-value block of the square is the sum of this expression
with ordered s != t, each weighted by m_s m_t, over all cells.
Dividing by the exact N=|Omega| and by any common square of a label
normalizing factor gives the corresponding normalized moment.

Choose nonnegative per-cell means K_s(a), such as pi times the
Gaussian kernel at a-s. Define the physical entry counts

    A_s = #{n in the cell: n >= s}.
    A_st = A_max(s,t).

In a full congruence cell at modulus q, the second endpoint in
A_s is floor((2X-a)/q); subtract
floor((max(floor(X),s-1)-a)/q) and take the positive part.
The zero residual is therefore counted exactly. Define

    e_s = T_s - K_s A_s
    E_st = C_st - K_s K_t A_st
    H_st = K_s K_t (A_st - A_s A_t/N_a).

Then the exact centered covariance in the cell is

    E_st + H_st
         - (K_s A_s e_t + K_t A_t e_s + e_s e_t)/N_a.

In particular the shifted error and the two first-moment errors
must be contracted as signed quantities on **s != t**. The
off-diagonal does not include a second payment of the grouped
diagonal. In the unrestricted whole window the raw C_st sum for
s<t uses the two positive prefixes at 2X-t and X-t, plus
1_{X<t<=2X} r_2(t-s), as in #197. In a target slice the prefixes
also carry its literal congruence restrictions and the endpoint
atom must be in the slice.

## Shared-height cancellation and endpoint update

Write theta_s=A_s/N_a. Because the entry sets are nested, for s<=t

    H_st = N_a K_s K_t theta_t (1-theta_s).

This is nonnegative. It vanishes when either label is present
throughout the cell or absent throughout it. Thus only two
distinct, partially entering shifts in the same physical cell can
contribute to the truly centered off-diagonal height correction.
In particular one entering numerical shift, regardless of its
multiplicity, has no off-diagonal height charge. The exact debit
removed with the grouped diagonal is

    sum_a sum_s m_s^2 N_a K_s(a)^2 theta_s (1-theta_s).

The raw clock diagonal uses theta_s, while the projected clock
diagonal uses theta_s^2. Neither alone is the centered diagonal.
Since theta_t <= theta_s, a cell's ordered off-diagonal height
charge is at most N_a/4 times

    (sum_{s partial} m_s K_s)^2 - sum_{s partial} m_s^2 K_s^2.

This gives a literal-fibre, distinct-shift refinement of the
height variance in #1632, without a finite-to-eventual phase
replacement or an incomplete-turn approximation.

An atom n appended to a cell of size N_a>0 changes the centered
matrix of responses by

    N_a/(N_a+1) * (R_s(n)-mean_s)*(R_t(n)-mean_t),

with the means before appending. This follows by expanding
C_st-T_s T_t/N_a. Its removal is the negative of the reverse
update. After grouping, the off-diagonal update is this scalar
times (sum_s m_s d_s)^2 - sum_s m_s^2 d_s^2, where d_s is the
displayed difference. This handles both endpoint atoms with exact
signs; if they share a cell, perform the removal then the
addition using their respective actual means.

## New native controls

Use all original native 3/5 labels and q=5 at X=55/4, 14, 111/4
and 28. For the reference clock in this check use the normalized
mod-5 norm kernel without the common pi scale. The numerical shift
28 has the two separate labels (1,2),(3,0).

At X=14, the physical window is 14<n<=28. The centered reference
off-diagonal height amount is 96/25, while its centered group
diagonal is 874/75. The common 28 group contributes 216/25 to that
diagonal alone. Subtracting the *raw* reference diagonal from the
centered reference square would report -7301/75 instead of +96/25.
For the actual Gaussian responses at the same window, the
distinct-value centered moment before common normalization is
-1072/3; the same-value 28 group's centered diagonal is 8/3.
Using m_s in place of m_s^2 leaves a spurious 4/3 in the off-diagonal.

The first window move removes 14 and includes 28. The second
removes 28 and includes 56. The checker verifies both changes in
all covariance entries and evaluates the raw zero atom for the
native pair 26,28. At X=14 its raw product is exactly r_2(2)=4,
entirely at n=28. When X reaches 28 the shifted column can have
positive actual variance even though its clock height variance
is zero. The proof does not drop the actual variance.

This is a finite identity, an improved boundary charge, and a
bounded native control. The actual centered shifted-error sum is
still unpriced. Neither a finite onset nor a new #367 cap follows.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

With --source-dir DIR, the checker authenticates the staged
immutable source blobs named in ANCHORS.json before the arithmetic.
No historical numerical engine is rerun.
