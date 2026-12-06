# Fixed cardinality of original failure-prime support: unconditional eventual periodicity

This is the strongest structural conclusion of this lane. It permits the
certificate primes to vary with n and have arbitrarily large values. It is
therefore stronger than a fixed-prime-panel anti-cover.

The finite-conductor smoothing theorem is in `REDUCED_CONDUCTOR_THEOREM.md`.
The sharper Jacobsthal transport cost is independently proved/audited by the
structure agent. The simpler proven cost `4RE` can replace that refinement
throughout; it changes only the numerical height bound.

## 1. Original quantified object

For K>=0, define

\[
 F_{\le K}(n)\iff\exists P\subset\{p:p\equiv3\pmod4\},\quad |P|\le K,
\]
\[
 \forall(c,d)\in D(n),\qquad B_P(n-3^c-5^d),\qquad n>1.
\tag{1}
\]

The existential set P is finite and may depend on n. B_P includes the Q4
odd-part obstruction at every depth, in addition to odd valuations at primes in P.
The complete original menu, c=0,d=0, zero success and both labels of28 are retained.

Every member of F<=K is a genuine original counterexample. Every genuine original
counterexample belongs to some F<=K, because its finite active menu admits a finite
certificate. The required K is not known to be uniformly bounded.

**Theorem.** For every fixed K, the set of ordinary integers satisfying F<=K is
effectively eventually periodic. One can construct a finite modulus Q_K, an exact
finite residue union U_K modulo Q_K, and an explicit integer H_K, such that

\[
 \boxed{\forall n\ge H_K:\quad F_{\le K}(n)\iff n\bmod Q_K\in U_K.}
\tag{2}
\]

Every residue progression included in U_K consists entirely of genuine original
counterexamples for all its ordinary members n>1, even below H_K. The threshold
is needed only for the reverse implication in (2).

This theorem neither says U_K is empty for arbitrary K nor supplies a uniform K.
It does not prove the original conjecture.

## 2. Parameters at a finite node

At a node P use the reduced-conductor parameters N_P,C_P,D_P,L0,R,E and exact
full-cover residue set Z_P from the reduced-conductor theorem. To avoid notation
collision, Z_P is the residue SET and C_P is the c-range LENGTH here.

Let J_P be the robust-output modulus

\[
 J_P=2^{h_2+2}\prod_{p\in P}p^{h_p+1}=4RE^2N_P.
\]

Its exact base5 period is

\[
 \Delta_P=\operatorname{ord}_{J_P}(5)=4L_0RE.
\tag{3}
\]

The smoothing theorem supplies, for every integer n with n modN_P outside Z_P,
an actual nonnegative pair c,d satisfying

\[
 c\le C_P-1,\quad d\le B_P,\qquad
 \operatorname{Good}_P^*(n-3^c-5^d),
\tag{4}
\]

where one may take

\[
 B_P=D_P-1+L_0(4RE-1)
\]

unconditionally from the first explicit lifting proof. With the independently
proved Jacobsthal refinement one may take

\[
 B_P=D_P-1+L_0(4E j(R)-1).
\tag{5}
\]

No single pair is claimed to work for all n; it is chosen for the same n under
consideration. The bound is uniform in n, and the construction retains actual
integer exponents.

## 3. A forced fresh prime from a finite cyclotomic set

Suppose |P|<=K and put k=K-|P|. For an n outside Z_P, start with (4), then use
the k+1 distinct original rows

\[
 (c,d+i\Delta_P),\qquad0\le i\le k.
\tag{6}
\]

Their residuals are all Good*_P because 5^Delta=1 modJ_P. The shifts are strictly
increasing with i, hence the rows are arithmetically distinct; no collision label
is counted as an extra row. They all lie at or below the explicit bound

\[
 S(P,k)=3^{C_P-1}+5^{B_P+k\Delta_P}.
\tag{7}
\]

Thus for n>=S(P,k) they are active original rows of this exact same n. They
cannot have zero residual because Good* has finite local valuations.

Assume n has a full original certificate using a palette A with P subset A and
|A|<=K. Q4 cannot cover any row in (6), nor can any p in P have odd valuation
there. Every row must therefore be covered by a prime in A minus P, of which
there are at most k. If k=0 this is already impossible.

If k>=1, ordinary pigeonhole gives a fresh prime q in A minus P that covers
two distinct rows i<j. Then q divides both positive residuals and hence

\[
 q\mid5^{d+i\Delta_P}(5^{(j-i)\Delta_P}-1).
\]

Every q is inert and therefore q is not5. Consequently

\[
 \boxed{q\mid W(P,k):=\prod_{\ell=1}^k(5^{\ell\Delta_P}-1).}
\tag{8}
\]

W(P,k) is a specified nonzero ordinary integer, independent of n, its residue
class, and the choice of initial robust row. Thus only finitely many fresh primes
can be the next mandatory extension. This is stronger than a generic high-prime
bound and preserves the actual order couplings.

## 4. The finite tree and exact eventual periodicity

Construct a rooted tree whose root is P=empty. At a node P of size less than K,
create a child P union{q} for every inert prime divisor q of W(P,K-|P|) not in P.
At size K, stop. Duplicate sets reached by different paths may be merged; this
is optional and has no mathematical role. Each child strictly increases the
number of distinct primes, every branching set is finite, and the depth is at
most K. Therefore this tree is finite.

At every node compute the finite residue set Z_P. **Do not stop merely because
Z_P is nonempty:** that node's Z_P handles some ordinary n, while its children
are needed to classify n outside those residue classes.

Set

\[
 H_K=\max_{P\text{ node}}S(P,K-|P|),\qquad
 Q_K=\operatorname{lcm}_{P\text{ node}}N_P,
\tag{9}
\]

and let U_K be the union, lifted to Q_K, of all node residue sets Z_P.

**Forward inclusion.** Take n>=H_K satisfying F<=K, and fix one actual
certificate palette A of size<=K. Start at P=empty. At any reached node P subset A,
if n lies in its Z_P, the desired union membership is proved. Otherwise (6)-(8)
force a fresh q in A minus P dividing the node's W, so the corresponding child
exists and remains a subset of A. This cannot continue more than |A| times. Once
P=A, no fresh prime exists; an outside-Z_P robust row would contradict the full
certificate. Therefore a node Z_P must be hit. This also deals with |A|<K;
one does not assume exactly K primes or pad the palette with fictitious primes.

**Reverse inclusion.** If n lies in some node's Z_P, its full original all-exponent
cover is valid by the conductor theorem. Thus its complete active menu fails,
using at most |P|<=K primes plus Q4, at every n>1 in that progression. No height
assumption is needed in this direction.

This proves (2). For actual integer endpoints L<=U with L>=H_K, membership and
counts are obtained from the literal residues with

\[
 \left\lceil\frac{L-r}{Q_K}\right\rceil\le t\le
 \left\lfloor\frac{U-r}{Q_K}\right\rfloor,
 \qquad n=r+Q_Kt,
\]

for each distinct residue r in U_K. The same-n quantifier and both physical
integer endpoints remain exact throughout.

## 5. Effective and theoretical consequences; no practical overclaim

All steps are finite algorithms: exact factorization can always be carried out
by exhaustive trial division; exact local orders and phases are finite; Jacobsthal
j(R) can be checked on one period, or replaced by the crude upper bound R; all
height comparisons are comparisons of ordinary positive integers. None of this
asserts feasible runtime for general K.

For each fixed K, existence of an original counterexample with such a certificate
is decidable in principle: if U_K is nonempty, a progression gives one; otherwise
only the literal finite interval `2<=n<H_K` remains. On that interval the complete
original menu and its finite possible prime certificates can be checked exactly.
The present work does not execute those enormous finite intervals.

If all node Z_P are empty, (2) excludes all bounded-cardinality candidate
certificates above H_K even though their primes may vary without bound. If this
happens for every fixed K, any unbounded sequence of genuine counterexamples
must have certificate-prime cardinality tending to infinity. Neither this
cardinality escape nor prime-size escape is a contradiction by itself.

The finite cardinality K is not the encoded bit length of a proof: prime values,
exponents and n were unbounded in (1). Thus the theorem is not merely the trivial
decidability of a bounded file-size proof search.

## 6. Actual K=2 tree replay

For the root, Delta_empty=4. At K=2,

\[
 W(\varnothing,2)=(5^4-1)(5^8-1)
\]

has only one inert prime divisor,3. At node {3}, Delta=72 and k=1. The complete
factorization of5^72-1 has inert support `{3,7,19,31,5167}`. After removing3,
there are exactly four children. The full tree therefore has six nodes:

\[
 \varnothing,\quad\{3\},\quad\{3,7\},\quad\{3,19\},
 \quad\{3,31\},\quad\{3,5167\}.
\]

Every node's finite Z_P is empty, verified at moduli4,8,72. This also has a short
symbolic proof: at the nontrivial leaves the only odd-prime low obstruction is
`v3=1`, and Q4-low only covers depths at most1. Choose `a in{2,4}` so that
`n-a=0 or1 mod4`. Both original rows `a,a+4` are Q4-low-good, and their difference4
forces at least one residual to be a3-unit. Thus the four literal original shifts
2,4,6,8 supply a low escape for every signed n. The two upper nodes have even
fewer low obstructions. The finite phase replay confirms the exact arithmetic;
it is not the logical source of the universal signed-n assertion.

With the generic
Jacobsthal activation bound, the largest leaf threshold is

\[
 \boxed{H_2^{\rm generic}=27+5^{3348203}.}
\]

This is an actual unbounded prime-cardinality tail statement, not a scan through
that height. The interval below it has not been scanned. A separate short
same-n gcd certificate gives a much better direct K=2 threshold3126; it is
outside this packet.

The tree theorem and the shorter K=2 witness are compatible. The latter is a
special arithmetic compression of this very low-cardinality case, not evidence
that the generic bound has comparable efficiency at larger K.
