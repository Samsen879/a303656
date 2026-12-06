# Final strengthened layer theorem: small logarithmic layers at kappa-epsilon

This is the final quantitative formulation of the later Chebotarev bulk improvement. It supersedes the slow-layer ranges in the earlier notes as the strongest result of this research chain. The earlier `C loglog K` proof using Kai 1.2.1 remains independently valid; the new result additionally uses the relative-error abelian Chebotarev theorem of Thorner--Zaman.

Set

\[
\kappa=(\log2)^2/8,\qquad \lambda=16\log25.
\]

## 1. Precise theorem

For every `0<epsilon<kappa`, there exist positive constants `c_epsilon,d_epsilon` and an integer threshold `K_epsilon` such that, for every integer `K>=K_epsilon` divisible by 4, every integer

\[
\boxed{1\le L\le c_\epsilon\log K,}
\]

and each `r=0,1,2,3,4`, there is an actual generated target `n_r` of the exact #93 family satisfying:

- `2^K<=N(P_r)<2^(K+1)` and `n_r=6+24r mod120`;
- both actual mixed endpoint labels are the project labels, with positive half gaps `D,E`;
- each edge has at least `exp((kappa-epsilon)K/log K)` different primitive critical physical seeds;
- in each of two assigned disjoint normalized critical subintervals, there is a seed mesh whose maximum gap, including the subinterval endpoints, is at most `exp(-d_epsilon K^(1/3))`;
- all switched factors are actual proper Gaussian prime factors, or powers of such factors, of actual base-6 axes or their conjugates.

More strongly, the deterministic fine mesh has at least `2^m` distinct seeds in every sufficiently specified sub-bin, as in `deterministic_fine_mesh_lemma.md`. The roots and factor preloads are shared over the full parameter progression, and the conclusions hold for every legal parameter in the selected window.

The constants and threshold are not numerically evaluated. This is a generated-target statement; it neither covers a prescribed integer nor enters the ordinary height window `n<=A^32`.

## 2. Bulk primes need no angular restriction

Let `mathfrak q=(M_L)` and `q=N(mathfrak q)=M_L^2`. Take its ray class field over `F=Q(i)`. Its ray class group has size at most `q`, and all its Hecke character conductors divide `mathfrak q`.

Thorner--Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory 13(5) (2019), Theorem 5.1 (equivalently Theorem 1.4 with the full abelian group), gives a relative-error count in a specified ray class. Their parameter from (3-1) obeys

\[
\mathcal Q=D_F Q[F:\mathbb Q]^{[F:\mathbb Q]}\le16q.
\]

This is a parameter of the fixed base field and the maximum character conductor, not the discriminant or degree of the growing ray class field. The relative error is of the form

\[
O\!\left(e^{-c\log x/\log\mathcal Q}+e^{-c'\sqrt{\log x}}\right),
\]

valid for `x>=mathcal Q^C`. Taking `x>=(16q)^a_*` with a sufficiently large fixed absolute `a_*` makes this error less than `1/2` for all sufficiently large `x`.

Their Theorem 3.3 gives the weak effective bound `1-beta>>q^-3` for any possible exceptional zero, after simplifying its stronger `q^-2/log q` form. In the worst sign,

\[
\operatorname{Li}(x)-\operatorname{Li}(x^\beta)
\ge\frac{x-x^\beta}{\log x}
\gg\frac{(1-\beta)x}{\log x}
\gg\frac{x}{q^3\log x}.
\]

The no-zero or negative-character cases are larger. Thus the number of prime ideals in any fixed desired ray class is at least

\[
c\frac{x}{q^4\log x}.
\]

Remove the `O(L)` primes dividing the displayed modulus if necessary. This does not change the eventual lower bound used below.

### Conversion to literal canonical Gaussian prime elements

Use the ray ideal class of `(beta_L)`. Since `Z[i]` has class number one, every prime ideal in that class has a generator `pi` with

\[
\pi\equiv\beta_L\pmod{M_L}.
\]

The generator is unique because no nontrivial Gaussian unit is 1 modulo this modulus. The class contains no inert prime ideal: its generator would be a unit times a rational integer, whereas every unit multiple of `beta_L=7+2i mod4096` has two nonzero coordinates modulo 4096.

Also, conjugate prime ideals over the same rational prime cannot both belong to this ray class. That would imply `bar(beta_L)=u beta_L modM_L` for a unit `u`, contradicted already by `beta_L=7+2i mod4096` and direct inspection of `u=1,-1,i,-i`. Thus the counted ideals provide distinct rational norm primes in the actual oriented canonical class, without needing an angular sector for the bulk supply.

## 3. Explicit choice of the small logarithmic coefficient

Enlarge the fixed Chebotarev exponent if needed so `a_*>=4`. Put

\[
x=K(16q)^{a_*}(\log K)^3.
\]

The prime count is then far larger than `K/log K` uniformly for `L<=log K`. Indeed the count is at least a positive constant times

\[
\frac{Kq^{a_*-4}(\log K)^3}{\log x},
\]

and `log x=O(log K)` uniformly in that range. The exact modulus bound gives

\[
\log q\le70\log2+\lambda L.
\]

Given `epsilon`, choose

\[
\delta=\frac\epsilon{4\log2},\qquad
0<c_\epsilon\le\min\left(1,\frac\epsilon{4\kappa a_*\lambda}\right).
\]

For `L<=c_epsilon log K`,

\[
\log x\le\left(1+a_*\lambda c_\epsilon+o(1)\right)\log K
\le\left(1+\frac\epsilon{4\kappa}+o(1)\right)\log K,
\]

uniformly. Choose `m` distinct rational norm primes on each edge, disjoint between edges, with

\[
m=\left\lfloor\left(\frac{\log2}{8}-\delta\right)\frac K{\log x}\right\rfloor.
\]

The combined bulk log norm is at most

\[
2m\log x\le(\log2/4-2\delta)K.
\]

Its seed exponent satisfies

\[
m\log2\ge
\left(\frac{\kappa-\epsilon/4}{1+\epsilon/(4\kappa)+o(1)}\right)
\frac K{\log K}-O(1)
\ge(\kappa-\epsilon/2-o(1))\frac K{\log K}.
\]

The last inequality uses `1/(1+u)>=1-u` for `u>=0`. There is a fixed positive margin before the required `kappa-epsilon` bound.

## 4. Fine mesh and common target budget in this larger range

The correction factors still require angular control and use Kai Theorem 3.1.1, with its exceptional-zero term retained. Since `L<=log K`,

\[
\log q\le\lambda\log K+O(1).
\]

For each deterministic step `j=0,...,J`, take the same thin convex triangle of angular width comparable to `4^-j`, but radius

\[
R_j=\exp(A_0(j+\log K)^2)
\]

with a sufficiently large absolute constant `A_0`. Kai's modulus condition is satisfied once `sqrt(A_0)` dominates a fixed multiple of `lambda`. The weak-zero bound gives weighted main term at least `c R_j^2 4^-j/q^4`. Its ratio to the absolute error tends to infinity because the reciprocal error/main ratio is bounded by

\[
O\!\left(q^4 4^j e^{-c\sqrt{A_0}(j+\log K)}\right),
\]

and `A_0` can be chosen so `c sqrt(A_0)>4lambda+log4+3`. This also leaves enough primes to choose distinct norm supports. Their logarithmic norms are still `O((j+log K)^2)`, with a constant independent of `epsilon`.

The two deterministic eighth-power meshes therefore cost at most `delta K` when `J=d'_epsilon K^(1/3)` with a sufficiently small positive coefficient. Combined with the bulk cost, the logarithm of the full CRT period is at most

\[
(\log2/4-\delta+o(1))K.
\]

It fits in the common parameter window of length `2^(K/4)/16`, including the fixed modulus 50 selecting the desired actual class. The existing fine-mesh proof puts at least `2^m` distinct primitive seeds in each displayed central bin and gives the stated exponential `K^(1/3)` gap. Increasing the threshold absorbs the `o(1)` and the integer floors.

Here `B=25^L<=K^{c_epsilon log25}` is polynomial in `K`, so all actual source-height and phase-error estimates remain uniform with ample margins. The full-progression upper-bound loss at bad primes is only `O(L log K)=O((log K)^2)=o(K/log K)`.

## 5. Exact interpretation and matching obstruction

The displayed epsilon-dependent coefficient is often cleaner than quantifying over arbitrary growth functions. It implies the sharp leading constant along every range `L=o(log K)`: for each fixed positive epsilon, such a range eventually lies below `c_epsilon log K`.

For a fixed larger constant `C>0`, the same argument gives `exp(c_C K/log K)` seeds uniformly over `L<=C log K`, with a smaller positive leading coefficient. The current proof does not preserve `kappa` for a fixed positive ratio `L/log K`.

In fact the independent ray-lattice bound in `ray_class_density_budget_upper.md` proves that, if `L/log K -> C>0`, this single canonical class under the same product forcing budget has balanced leading constant at most

\[
\frac\kappa{1+16C\log25}<\kappa.
\]

Thus the epsilon-dependent logarithmic range and the `o(log K)` full-constant interpretation respect a genuine construction-specific obstruction. Allowing a growing collection of ray classes or a different primitivity mechanism changes the hypotheses and requires a new budget analysis.

## Sources directly inspected

- Thorner--Zaman, Theorems 1.4, 3.3, 5.1 and definitions (1-11), (3-1): <https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf>.
- Kai, Theorem 3.1.1, including its uniform convex-set error and exceptional-character term: <https://arxiv.org/html/2209.11816v3#S3.SS1>.

No version of GRH, no assumed absence of Siegel zeros, and no random-prime-angle hypothesis is used.
