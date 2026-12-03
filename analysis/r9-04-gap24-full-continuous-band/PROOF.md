# R9-04 independent audit: the actual CM contraction pays the remaining continuous support


## Verdict

**ACCEPT**, with the scope stated below, the R9 continuous-spectrum estimate

\[
 \sum_{d\le D}\sum_{a\mid d}|\mathcal C_{d,a}(Z,H)|
 \ll a_v\sqrt H\,D(1+\log D)^{13}
       [1+\log(2+DX/H)]^{17}.                              \tag{A}
\]

Here \(a\) is the product of the primes at which the actual positive
rank-one local direction is used. All other active primes use the exact
negative normalizer remainder. The original Brun scalar \(B_d\), all sixty
determinant-24 HNFs, each native phase separately, and the literal two
radial endpoints are retained. The same estimate applies after restriction
to the old double-high central-type projector, since that projector is a
contraction commuting with the relevant finite deck operators.

For \(D=v^{29}\), \(v=\lfloor X^{1/128}\rfloor\), and \(H=CX^{2/3}\),
the exponent is

\[
 \tfrac13+\tfrac{29}{128}=\tfrac{215}{384}
   =\tfrac23-\tfrac{41}{384}.
\]

Thus the **entire original continuous part** of the bounded real band is
\(o(Ha_v)\), and in particular so is its remaining double-high part.
This does **not** estimate the real discrete spectrum, give an explicit
usable onset, or prove the original Boolean lower bound.

The positive finite extremizer is not annihilated. What changes is its
actual CM source-target contraction. Replacing its operator norm by
\(O(p^{-2})\) remains false.

## 1. Independent check of the inherited analytic input

The only nontrivial analytic input from R8 is, at a fixed Gaussian CM
point \(z=i\) or \(z=Hi\),

\[
 \sum_{\mathfrak a}\int_T^{2T}
 |E_{\mathfrak a}^{N}(z,\tfrac12+it)|^2\,dt
 \ll \frac{T}{N}[1+\log(2+NT)]^{17},\qquad T\ge2.          \tag{1}
\]

The following checks found no mathematical defect.

* The unit-width cusp normalization is \(N^{-s}\) times the oriented
  primitive-row sum. Its global sign quotient is imposed once, by a
  factor \(1/2\) in the squared counting norm. There is no additional
  local sign quotient at every split prime.
* At a point represented by a Gaussian lattice of index \(b\), the
  exact line-character Parseval coefficient is
  \(b/(2N\varphi(N))\). The mask frame has squared bound
  \(b\varphi(N)\). Their product is \(b^2/(2N)\).
* Both the original and the finite-Fourier transformed masks have that
  same frame bound. The arithmetic progression
  \(n\equiv|\beta|^2\pmod{bN}\) belongs to the original Gaussian
  residue vector. Applying frame Bessel before the spectral mean
  retains it for both approximate-functional-equation terms.
* The progression mean bound is obtained by integrating each
  off-diagonal exponential and using
  \(1/\log(n/m)\le L/(n-m)\). At length \(L\asymp bNT\)
  its cost is \(T\log(bNT)\), not \(NT\).
* The moving Mellin weights are controlled by Minkowski and the
  elementary uniform gamma bound. Imaginary shifts only translate
  the spectral integration interval, where the progression bound is
  uniform. No physical starting point is averaged.
* The two completed Epstein poles have Gaussian-decaying residues.
  The reciprocal Dirichlet bound used by R8 is at height \(|u|\ge2\),
  so the possible real exceptional zero is outside the disk.
* The primitive coefficient frame, pole signs and gamma factors are
  compatible with the stated total logarithmic exponent 17.

This audit uses the same standard all-modulus zero-free input as R8;
it is not a new proof of that external theorem. The R8 pointwise
positive-box estimate
\[
 |B_d|\le C_B a_v7^{\omega(d)}                              \tag{2}
\]
is also retained. Its centering identity and local ratio
\[
 \frac{p(7p+1)}{(2p-1)(p-2)}\le20/3<7
\]
were checked algebraically; the inequality is equivalent to
\((p-5)(19p-8)\ge0\). Neither (1) nor (2) is counted as an R9 discovery.

## 2. Exact operator decomposition, including its remainder

Let \(D(g)\) be the original local event in Gaussian coordinates,
\(D(g)=1_{g_{11}g_{12}g_{21}g_{22}=0}\). Write \(A\) for the
constant projector, \(P_B\) for Borel averaging, \(P_N\) for averaging
over the split torus normalizer, and \(W\) for the Weyl action.
The exact four-coset identity gives

\[
 K_{D-G_p}=\frac{(I+W)(P_B-A)(I+W)}{p+1}
             -\frac{2(P_N-A)}{p(p+1)}.
\]

The normalized positive-line projector is

\[
 P_+=\frac{p}{2(p-1)}(I+W)(P_B-A)(I+W).
\]

Its range lies in \(P_N-A\). Hence
\(P_-=P_N-A-P_+\) is an orthogonal projector and

\[
 K_{D-G_p}=\lambda_+(p)P_+-\lambda_0(p)P_-,
\quad
 \lambda_+(p)=\frac{2(p-2)}{p(p+1)},\quad
 \lambda_0(p)=\frac2{p(p+1)}.                              \tag{3}
\]

The remainder contains both the smaller negative Steinberg line and
the non-Steinberg normalizer-fixed vectors. No such part is discarded.
The positive eigenvalue is asymptotic to \(2/p\); this is exactly the
extremizer obstruction of the previous round.

In the local primitive-row cusp permutation module, the Steinberg
representation has multiplicity one: the module is
\(\operatorname{Ind}_{U}^{G}1\), and the mean-zero projective-line
representation has a one-dimensional \(U\)-fixed subspace. Thus the
positive projector is a single actual normalized row vector, tensored
with the other prime factors. This is the point needed for the CM
contraction; treating an arbitrary regular representation as if it
had multiplicity one would be incorrect.

## 3. The sixty HNF lattices form one fixed closed family

For \(H=\left(\begin{smallmatrix}a&b\\0&e\end{smallmatrix}\right)\),
\(ae=24,\ 0\le b<e\), define

\[
 L_H=e\mathbf Z+(b+ai)\mathbf Z.
\]

These are all \(\sigma_1(24)=60\) sublattices of index 24 in
\(\mathbf Z[i]\). Their row codec is
\[
 (c,d)\longmapsto (bc+ed)+iac.
\]

Let \(p\equiv1\pmod4\), \(p\ge5\), and choose
\(\pi\in\mathbf Z[i]\) of norm \(p\). Put
\[
 L_{H'}=\{\beta\in\mathbf Z[i]:\pi\beta\in L_H\}.
\]

Every \(L_H\) contains \(24\mathbf Z[i]\), and multiplication by
\(\pi\) is invertible modulo 24. Therefore this construction permutes
the sixty lattices and preserves index 24. Multiplication by \(\pi\)
from the coordinate lattice \(H'\) into \(H\) is an integral matrix
\(A_{H,\pi}\) of determinant \(p\). It is invertible on primitive
row labels modulo every \(m\) prime to \(p\).

This fixed direct sum has dimension 60 in its HNF index regardless
of the number of split primes. There is **no factor \(60^{\omega(a)}\)**.
The Gaussian normalizing factor is \(24^s\) for every HNF, so the
permutation has no unequal analytic weights.

### Primitivity, not merely norm divisibility

For \(\alpha=\pi\beta\in L_H\), with \(\beta\in L_{H'}\),
\[
 \alpha\text{ is primitive in }L_H
 \iff
 \beta\text{ is primitive in }L_{H'}
 \text{ and }\bar\pi\nmid\beta.                            \tag{4}
\]

At an integer prime different from \(p\), the coordinate determinant
\(p\) preserves primitive content. At \(p\), if
\(\beta=\bar\pi\gamma\), then \(p\gamma\in L_H\). Since \(p\) is
invertible on \(\mathbf Z[i]/L_H\), this is equivalent to
\(\gamma\in L_H\). It is precisely the forbidden integer content
\(\alpha\in pL_H\). This proves both implications in (4).

The independence of the sixty lattices cannot be replaced by stability
of each lattice. For example, \(\pi=2+i\) maps the preimage of
\(L_{(1,0,24)}\) to \(L_{(2,1,12)}\), not to itself. The finite
replay catches this proposed shortcut.

## 4. Exact primitive Gaussian vector recurrence

At lower principal level \(m\), let \(F(s)\) be the vector of primitive
row Eisenstein values, using \(i\) alone or the complete sixty-point
family. Let \(F_+\) and \(F_-\) restrict the Gaussian rows to
divisibility by \(\pi\) and \(\bar\pi\), respectively. Let \(U,V\)
be the unitary lattice/residue permutations induced by multiplication
by \(\pi,\bar\pi\). Equation (4) gives, first in absolute convergence,
\[
 F_+=rU(F-F_-),\qquad F_-=rV(F-F_+),\qquad r=p^{-s}.       \tag{5}
\]

The permutations commute, and \(UV\) is scalar multiplication by
\(p\) on the lower-level residue coordinate, with the HNF index
restored. Solving the two linear equations yields
\[
 F_{\rm iso}
 =[r(U+V)-2r^2UV](I-r^2UV)^{-1}F.                         \tag{6}
\]

These identities continue meromorphically. On \(\Re s=1/2\), the
inverse in (6) exists and has norm at most \((1-1/p)^{-1}\);
there is no use of an unproved zero-free denominator.
Consequently
\[
 \|F_{\rm iso}\|
 \le\frac{2/\sqrt p+2/p}{1-1/p}\|F\|
 =\frac2{\sqrt p-1}\|F\|.                                \tag{7}
\]

The finite replay compares exact coefficients at each integer norm,
at all sixty HNFs and the full lower residue modulus 216. Omitting
the \(\bar\pi\) exclusion in (5) introduces false primitive terms
already at norm \(p^2\). This is an explicit negative control.

## 5. The actual normalized positive-line contraction

On primitive nonzero local rows modulo \(p\), set
\[
 q_{H,p}(w)=
 \frac{1_{|\operatorname{codec}_H(w)|^2=0}-2/(p+1)}
      {\eta_p},
 \qquad
 \eta_p^2=\frac{2(p-1)^2}{p+1}.
\]

There are \(2(p-1)\) norm-zero primitive rows, so this is a unit
mean-zero vector in the counting inner product. The exact contraction
from level \(mp\) to \(m\) is
\[
 J_{H,p}E^{mp}(Hi,s)
 =\frac{p^{-s}}{\eta_p}
   [F_{\rm iso}(s)-2F(s)/(p+1)].                          \tag{8}
\]

The factor \(\eta_p\) includes the full \(p-1\) scalar multiplicity
of every projective line. Dropping it changes the result by a
spurious factor \(\sqrt p\).

For \(p\ge5\),
\[
 \eta_p^{-1}\le p^{-1/2},\qquad
 \frac2{\sqrt p-1}+\frac2{p+1}\le5p^{-1/2}.
\]
Equations (7)--(8) therefore prove
\[
 \|J_{p}E^{mp}(s)\|\le5p^{-3/2}\|E^m(s)\|.                \tag{9}
\]

In the sixty-HNF case both sides of (9) use their fixed direct-sum
norm. In the target case there is one point \(i\). The argument applies
to the full lower cusp vector, including all nontrivial inducing
characters at all other primes. It does not identify all finite
Steinberg factors with level-one forms.

### Global sign

One may use all oriented primitive rows and assign squared norm
\(\frac12\sum_v|F_v|^2\). Both \(F\) and \(q_p\) have the required
sign symmetry. The map \(J_p\) is then a coisometry between these
Hilbert spaces: the same single factor \(1/2\) occurs before and
after contraction. This verifies the global \(\pm\) quotient without
inserting a factor \(2^{\omega(a)}\).

### Several primes

The coordinate maps satisfy
\[
 Q_H(A_{H,\pi}w)=p\,Q_{H'}(w).
\]
At any surviving prime \(q\ne p\), this preserves the norm-zero
predicate and hence its normalized positive-line vector. Therefore
the \(q\)-contraction intertwines the \(p\)-Gaussian lattice/residue
permutation. Distinct Gaussian multiplications commute, with the
same canonical lattice-coordinate cocycle. Repeating (9) gives
\[
 \|J_a E^N(s)\|
 \le5^{\omega(a)}a^{-3/2}\|E^{N/a}(s)\|.                  \tag{10}
\]

After integrating and applying (1), this becomes
\[
 \int_T^{2T}\|J_a E^N(s)\|^2dt
 \ll\frac{25^{\omega(a)}T}{Na^2}
       [1+\log(2+NT)]^{17}.                              \tag{11}
\]

## 6. Exact HNF source-target alignment and the native phase operator

Use row action \(R(g)f(w)=f(wg)\) and a Gaussian change of basis
\(C\). In the original local source for \(M=gH\), the positive
term is
\[
 \lambda_+(p)\,
 |R(C)u\rangle\langle R(HC)u|.
\]

The target vector \(R(C)u\) is precisely the centered norm-zero
vector for \(i\). The input vector \(R(HC)u\) is precisely the
centered norm-zero vector of \(Q_H\). The determinant-24 diagonal
normalization fixes the two coordinate lines and therefore fixes
\(u\). Thus (10)--(11) apply to both **actual** vectors of the
original bilinear form.

This was independently checked with the native formula
\[
 4m=(M_{11}-M_{22})^2+(M_{12}+M_{21})^2,\quad
 4(m+24)=(M_{11}+M_{22})^2+(M_{12}-M_{21})^2,
\]
not by replacing \(D\) with a similar finite event.

For each fixed HNF, the 216 phase/parity operator acts only on the
base factor. It commutes with contractions at primes \(p\ge5\).
After Gaussian descent, keep it as a block-diagonal operator on
the fixed sixty-point direct sum; its norm is at most one.
There is **no need to commute it with the HNF-permuting Gaussian
operator**. The same argument applies to the residual finite
operators at the noncontracted primes. This resolves the main
possible phase/HNF interchange error.

## 7. Source count, the summation gain, and real windows

For \(N=216d\), expansion of the original source using (3) gives,
for positive-prime product \(a\mid d\), a finite coefficient norm
at most
\[
 I_N|B_d|\,2^{\omega(d)}\,\frac{a}{d^2}.
\]

Pairing the two actual projected cusp vectors by Cauchy--Schwarz
and (11), and using \(I_N\ll d^3\), gives the dyadic bound
\[
 \ll |B_d|\,2^{\omega(d)}25^{\omega(a)}
      \frac{T}{a}\,[1+\log(2+NT)]^{17}.                   \tag{12}
\]

The original annular multiplier still obeys
\[
 |h_{Z,H}(t)|\ll
 \min\{HX^{-1/2}|t|^{-1/2},X^{1/2}|t|^{-3/2}\}.
\]
Its two exact radii are unchanged. Summing dyads at the breakpoint
\(T=X/H\), with \(X/3\le Z\le X\), turns the factor \(T\) in
(12) into \(\sqrt H\). No average over \(Z\), endpoint rounding,
or spectral sign assertion occurs.

With (2), the remaining positive coefficient sum is
\[
 \sum_{\substack{d\le D\\a\mid d}}
 14^{\omega(d)}25^{\omega(a)}/a
 \le D(1+\log D)^{13}\sum_{a\ge1}350^{\omega(a)}/a^2.
\]

The last sum is finite. One can bound it by an absolute Euler
product, or by \(\zeta(2)^{350}\), after extending to squarefree
integers. This Euler product is used only for an upper bound;
the original signed Brun coefficients have not been Eulerized.
This proves (A).

The old double-high projector is a sum of mutually orthogonal
central finite-type projectors. It preserves the positive line
when that local type is present and commutes with the relevant
finite source factors. Inserting it into (12) only inserts an
operator of norm at most one on the surviving coordinates.
Thus (A) also bounds the originally requested residual continuous
piece itself, rather than merely a larger signed sum in which
large cancellations might hide it.

## 8. Finite replay, negative controls, and scope boundaries

Run:

    python independent_lattice_descent.py

The independent script checks:

* all sixty HNFs at eight split primes and both conjugates;
* 92,160 primitive-content tests;
* three distinct-prime coordinate/covariance tests over the complete
  surviving local row sets;
* exact norm coefficients through 2500 at modulus 216 for
  \(p=5,13,17\);
* the original determinant-24 source-target positive direction over
  all of \(\mathrm{SL}_2(\mathbf F_p)\), every projective row and
  every HNF, for \(p=5,13\).

Its explicit failures of invalid shortcuts are: keeping a single
HNF fixed, omitting the opposite Gaussian prime from the primitive
condition, and allowing a contracted prime to divide 24. For the
last one, \(L=2\mathbf Z+12i\mathbf Z\) and \(\pi=1+i\) have a
preimage lattice of index 12, so the claimed index-24 closure fails.

These finite results validate the formulas and expose normalization
mistakes. The infinite statements (1), (9), (10), and (A) depend on
the written proofs, not on the finite tests. No estimate for a
genuine cuspidal/new discrete component is supplied by this proof.
