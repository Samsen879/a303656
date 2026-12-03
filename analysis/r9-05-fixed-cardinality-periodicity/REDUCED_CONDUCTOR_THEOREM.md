# Parity-adaptive finite conductor: retain L0, round the conductor down

This strengthens the explicit finite-palette theorem in
`FINITE_PALETTE_THEOREM.md`. It changes the local classifier modulus, not the
meaning of a finite-palette-safe residual. All ordinary original exponents,
signed intermediate residuals, zero success, and actual activation are retained.

## 1. Precise statement

Let P be any finite set of inert primes p=3 mod4. Use the full obstruction
predicate B_P from the first report: Q4 failure at any depth or an odd p-valuation
at any depth for a p in P. Set

\[
 L_0=\operatorname{lcm}_{p\in P}\operatorname{ord}_p(5),\qquad
 a_p=v_p(5^{L_0}-1),\qquad
 \epsilon_p=a_p\bmod2,
\]
\[
 h_p=a_p+\epsilon_p,\quad
 R=\prod_{p\in P}p,\quad E=\prod_{p\in P}p^{\epsilon_p},\quad
 T=4RE,\quad h_2=2+v_2(L_0).
\tag{1}
\]

Empty products are1 and L0=1 if P is empty. Thus hp is a positive even integer.
Define the **reduced conductor**

\[
 \boxed{N=2^{h_2}\prod_{p\in P}p^{a_p-\epsilon_p}.}
\tag{2}
\]

A factor with ap=1 disappears from N. This is intentional; that prime is still
present in the simultaneous lifting constraints and the activation cost.

Define `b_red(r)` to be true iff either

\[
 v_2(r)\le h_2-2,\quad \operatorname{oddpart}(r)\equiv3\pmod4,
\]

or, for some p in P,

\[
 v_p(r)<a_p,\quad v_p(r)\text{ odd}.
\tag{3}
\]

All infinite valuations of0 are excluded. This predicate depends only on r
modulo N. For ap odd, the largest possible odd valuation below ap is ap-2,
so modulus p^(ap-1) suffices; for ap even, modulus p^ap is needed.

**Smoothing theorem.** For every ordinary integer n and c,d>=0, if
`b_red(n-3^c-5^d)=false`, there is `0<=t<T` such that

\[
 r'=n-3^c-5^{d+L_0t}\ne0,
\]
\[
 v_p(r')\le h_p\text{ and even for all }p\in P,
 \qquad v_2(r')\le h_2,\quad\operatorname{oddpart}(r')\equiv1\pmod4.
\tag{4}
\]

The original integer n is never changed. The row is an original row only when
the actual new shift is at most n; that guard is proved below, not assumed.

Consequently, for every integer n,

\[
 \boxed{\forall c,d\ge0\ B_P(n-3^c-5^d)
 \iff\forall c,d\ge0\ b_{\rm red}(n-3^c-5^d).}
\tag{5}
\]

The full cover therefore depends only on n modulo N, even though B_P itself
has unbounded valuation depth.

## 2. Odd-prime proof with the actual carry retained

Fix p. Let a=ap and `g=5^L0=1+p^a u`, p not dividing u. Write
`r=n-3^c-5^d` and A=5^d. If `e=vp(r)<a`, the hypothesis makes e even.
Every change `A(g^t-1)` is divisible by p^a, so the same even e is preserved;
we may impose t=0 modulo the local modulus if convenient.

Assume now `vp(r)>=a`, including r=0.

### Even a

Choose

\[
 t\equiv(r/p^a-1)(Au)^{-1}\pmod p.
\tag{6}
\]

Since `g^t-1=p^a u t modp^{a+1}`, the new residual satisfies

\[
 r'\equiv p^a\pmod{p^{a+1}}.
\]

Its valuation is exactly a, an even integer. Unlike the simpler first proof,
t need not be a unit: cancellation is controlled directly.

### Odd a

We need one extra lifting digit to make the final valuation a+1 even. Put

\[
 I=(Au)^{-1}\pmod p,\qquad t_0\equiv(r/p^a)I\pmod p,
 \quad0\le t_0<p.
\tag{7}
\]

Then

\[
 r_0=r-A(g^{t_0}-1)
\]

is divisible by p^(a+1). Compute its quotient modulo p using the **exact**
power `g^{t0} modp^{a+2}`; do not replace it by only its first-order term.
Choose

\[
 j\equiv(r_0/p^{a+1}-1)I\pmod p,
 \qquad t\equiv t_0+pj\pmod{p^2}.
\tag{8}
\]

For p odd,

\[
 g^p\equiv1+p^{a+1}u\pmod{p^{a+2}}.
\tag{9}
\]

For a=1 the potentially delicate second binomial term has valuation3 and
vanishes modulo p^3, including p=3. For a>=2 it is still more divisible.
Also `g^{t0}=1 modp`. Hence

\[
 r-A(g^{t_0+pj}-1)
 \equiv r_0-Ap^{a+1}uj
 \equiv p^{a+1}\pmod{p^{a+2}}.
\tag{10}
\]

The new valuation is exactly a+1, as required. The first-stage `r0` is where
the a=1 quadratic carry lives; it has not been dropped.

This is equivalent to the fact that g generates the subgroup
`1+p^a Z / p^{a+2} Z`, but (7)-(10) give an explicit ordinary arithmetic
construction, without a discrete-log oracle or an unproved Hensel assertion.

## 3. The binary coordinate and common CRT

The binary proof from the first theorem applies with L0:

\[
 (5^{L_0t}-1)/2^{h_2}\equiv u_2t\pmod4,
 \quad u_2=(5^{L_0}-1)/2^{h_2}\text{ odd}.
\]

For k<=h2-2 a safe odd part is preserved for every t. At k=h2-1 choose t's
parity so that the new odd part is1 modulo4. At k>=h2, including r=0, choose
`t=u2^{-1}(r/2^h2-1) mod4`, forcing the new valuation to be h2 and its unit
to be1 modulo4. Select one allowed residue modulo4.

For an even ap, (6) specifies a residue modulo p; for an odd ap, (8) specifies
a residue modulo p². These moduli and4 are pairwise coprime. Ordinary CRT gives
one common t modulo

\[
 4\prod_{p\in P}p^{1+\epsilon_p}=T.
\]

Taking `0<=t<T` proves (4). This handles all primes simultaneously on one n
and one d; local choices are never spliced from different original integers.

## 4. Exact finite classifier and activation bound

Let

\[
 \gamma=v_3(N),\qquad C=\gamma+\operatorname{ord}_{N/3^\gamma}(3),
 \qquad D=\operatorname{ord}_{N}(5).
\tag{11}
\]

Then D divides L0. The original power residues are exhausted by
`0<=c<C,0<=d<D`, including the nonunit3 tail. Define

\[
 Z_P=\{b\in\{0,\ldots,N-1\}:\ 
 b_{\rm red}(b-3^c-5^d)\text{ for every }0\le c<C,0\le d<D\}.
\tag{12}
\]

Equation (5) shows that ZP is precisely the set of full all-exponent-cover
classes. If it is nonempty, every ordinary n>1 in any listed class is an original
counterexample; zero residual is impossible there.

For the original active candidate predicate F_P(n), define

\[
 \boxed{H_P^{\rm red}=3^{C-1}+5^{D-1+L_0(T-1)}.}
\tag{13}
\]

If n>=Hred and `n modN` lies outside ZP, take a finite phase with bred false,
then apply smoothing. Its exponents obey

\[
 c\le C-1,\qquad d+L_0t\le D-1+L_0(T-1),
\]

so the new shift is at most n, and the original active failure certificate
cannot cover that row. Therefore

\[
 \boxed{n\ge H_P^{\rm red}\ \Longrightarrow\
 F_P(n)\iff(n\bmod N)\in Z_P.}
\tag{14}
\]

Again this is exact eventual periodicity of a finite-support original failure
class, not proof that arbitrary original n is represented.

### Relation to the robust residue-dependent threshold

The robust output predicate still has modulus

\[
 J=2^{h_2+2}\prod_{p\in P}p^{h_p+1}.
\tag{15}
\]

It is **not** generally `4RN` after conductor reduction. In the notation of the
first proof it is `4R M_even`. The exact robust minimum sigma_P(b) is finite
iff `b modN` lies outside ZP, and then sigma_P(b)<=Hred. The same point-certificate
dichotomy and compiler in `COMPILER_AND_RESIDUE_HEIGHT.md` apply with ZP,N as
the global classifier and J as the robust threshold's modulus.

## 5. Concrete data, independent check request, and scope

The standard-library producer reference `reduced_conductor.py` checks1,740
signed, zero, and positive lifting instances. Cases with enormous d' use exact
modular powers at the proved sufficient precisions; no enormous residual is
materialized and no activation is claimed for those signed controls.

| P | L0 | ap | Reduced N | Earlier even-depth M |
|---|---:|---|---:|---:|
| {3} | 2 | a3=1 | 8 | 72 |
| {7} | 6 | a7=1 | 8 | 392 |
| {3,7} | 6 | a3=2,a7=1 | 72 | 3528 |
| {3,11} | 10 | a3=a11=1 | 8 | 8712 |
| {3,7,11,19} | 90 | a3=3,others1 | 72 | 1386959112 |

For the last panel the classifier has C=4,D=6, so only24 exponent phases modulo72
are required to decide its full unbounded all-depth cover. They give ZP empty.
The activation exponent bound remains very large, `D-1+L0(T-1)=6934795475`;
small conductor does not mean cheap or automatically active escape exponents.

No claim of a new Wieferich lower bound is made. Iterating the disappearance of
primes with ap=1 reproduces a one-base regular-prime elimination mechanism:
a maximal regular base5 prime is removed, then lower primes can become removable.
The repository's independently audited two-base results are stronger in that
direction. The new use here is the explicit ordinary shared-exponent, signed,
height-preserving classification and its certificate-resource dichotomy.

Adversarial independent audit requested specifically on odd ap=1 and ap=3,
the p=3 binomial carry, the k=h2-1 binary boundary, exact nonunit3 phases,
and the distinction between N and J. No unsupported global inference is used.
