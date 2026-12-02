# A303656 independent audit, Wave 332

Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d. Prior local seal: a27052f0d9a45121a43f875513db3abd5ca96ab6. The verified release-side #787 head and tree reported by the maintainer are 00a8345fcc541fa5a75bdc3f61f93bd2b9ed8c2f and 9b2b9c2084f4bb6626641c8211d5b480da089c92. All 23 current draft files match the Git blob identities at the immutable heads. [Exact dependencies](index/followup-dependencies-332.json) · [Source pins](indices/blobs.json) · [Onset frontier](index/best-onsets.md)

## Whole-window results

These strict exception-density bounds hold for every real $X$ from the indicated onset. The denominator is $\lfloor2X\rfloor-\lfloor X\rfloor$. The safe column uses $K_{42}<2/3$. The physical column requires the separate frozen $K_{42}<277/1000$ certificate.

| Draft | Onset | Safe | Physical |
|---|---:|---:|---:|
| #2579 | $2^{2^{30}}$ | 7.3877081099004615% | 7.3844963376365584% |
| #2584 | $2^{251\cdot2^{22}}$ | **7.3289409317385532%** | **7.3256942266275122%** |
| #2584 | $2^{2^{30}}$ | 7.2217498159058219% | 7.2185380436419189% |

Both physical scalers reproduce the seven outward rows and once-rounded payments. The original labeled evaluations $X-\sigma,2X-\sigma$ use the same multiset from $X$, including duplicate labels. For each integer $\sigma$, the difference of the two shifted floors is exactly the original integer count. An independent noninteger check at $X=401/4$ gives count 100 and $X/N_X=401/400$ with repeated labels. These are strict window bounds. The pointwise representation question remains open.

## Subgroup proof and the affine charge

For each of $k$ selected nonzero joint cosets, impose vanishing of derivatives $d<M$ after multiplying the derivative by $x^d(x-1)^d$. Replacing $x^r$ and $(x-1)^h$ by their prescribed values leaves a polynomial of degree at most $A-1+d$. This follows by Leibniz, since an $s$-th derivative of the first factor leaves a factor $(x-1)^s$ after clearing, and the other derivative leaves a power of $x$ of degree at most $i+d-s$. The total number of scalar conditions is at most $k(MA+M(M-1)/2)$. The choice of $L$ is the least integer making $ABL$ strictly larger. In the first nonzero $(x-1)^h$ block, the $AB$ exponents are distinct since $A\le r$, and they lie below $p$. The falling-factorial derivatives of orders $0,\ldots,AB-1$ at 1 give a Vandermonde with nonzero determinant. Thus this block cannot have a zero of order $h\ge AB$, so higher blocks cannot cancel it. Since $M<p$, ordinary derivatives imply multiplicity $M$. Different ambient cosets give disjoint roots.

When #2579's occupancy estimate is active, $z=(rh/k)^{1/3}>\sqrt{(487/200)h}>250$. On $H\le h\le7H$ the old floors give $A\ge199z/250$, $M\ge399z/250$, $A/h<2/75$, and $rh/A<p$ by the independent rational guards. For #2584, adding $rh/p$ before flooring $A$ makes $A>rh/p$, since $4z/5>1$. With $h\le40H$, $A/h\le (4/5)H^{-1/3}+40H/Z<9/200$, and $A/r\le(4/5)(40H/10000^2)^{1/3}+40H/Z<1$. The floors and the bound on $h/B$ then give the stated constants $493/200$ and $\lambda=200/191$. The native prime $67400639$ exercises the case where the unshifted sparse degree reaches past $p$, while the adaptive sparse degree is 52617984. The #2579 control independently replays genuine dot product 3212667 and sorted dot product 3247762.

For the two actual profiles, rearrange and apply discrete summation by parts to each weak majorization by the increments of its concave cumulative envelope. The increments are decreasing. On each unit cell, Chebyshev for decreasing derivatives gives the integral bound, including the integrable singularity at zero. The affine saturation happens first for the smaller subgroup: after division by $r$, its singular part is larger, and its affine slope equals that of the larger subgroup. In the adaptive case put $d_r=\lambda rh/p$. On the common positive-derivative interval, write the two cross and affine terms as $d_m(U_n'+d_n)+d_n U_m'$. The integrals of $U_n'+d_n$ and $U_m'$ there are at most $n$ and $m$. Dividing by $mnh$ gives at most $2\lambda/p<3/p$. The remaining singular product can be integrated up to the unshifted smaller saturation, and dividing by $mnh$ gives the stated $241/1000$ coefficient for $n>10000$ (the preceding $240/1000$ coefficient uses its own rational bound).

The adaptive and prior occupancy estimates can share a single $3/p$ term. With $f=\gcd(a,k)/k$, where $a$ is the actual base-3 anchor and $k$ the cofactor's base-3 order, a split local bound $D+E+3/p$ pays at most
$$
\min(f(D+E+3/p),1/k)\le f(D+E)+3\min(1/p,1/k).
$$
Here $D=1/(ab)$ and $E$ is the minimum of the two nonzero-displacement kernels. The inherited $3/p$ invoice pays the last term across all mixed cofactors and all anchor powers. No separate affine payment is needed. The prices are nonincreasing. The old flat part joins continuously at $7H$; the adaptive arm stops improving the original price by $40H$, by raising the nonnegative comparison to the sixth power. Both ledgers use the same price in the upper-order integral and the lower gap credit, with the latter supported by the true integer $h/m$. My independent directed arithmetic reproduces the following ticks at scale $10^{24}$.

| Draft | Upper integral | Lower integer-gap credit | Nonzero payment | Complete omitted tail |
|---|---:|---:|---:|---:|
| #2579 | 296393318913945052 | 912391726969322 | 295480927186975730 | 327559218858420858 |
| #2584 | 272299321605990201 | 976914637920878 | 271322406968069323 | 303400698639514451 |

This retains the diagonal, the one-use $3/p$ charge, the excess powers of retained primes, the original anchor-conditioned full cofactor sum, and a reserve. It retains the physical $Q,Q_I$ and inherited moment controls. [Independent arithmetic](receipts/independent.txt)

## Earlier exponent and physical prefix order

For $L=251/268435456$ the exponent $L2^{50}$ is exactly $1052770304$, or $251\cdot2^{22}$. The old exponent exceeds it by 20971520. The inherited conservative full-$Q$ logarithmic comparison has exact slack $60383529459/62500$ and the AP bit reserve is 24832. The latter keeps the full marked period. The same full-$Q$ comparison at $250\cdot2^{22}$ has negative slack $-243749073/500$. This leaves that onset uncertified by this calculation. The early signed scan uses its own literal prefix lengths and recomputes its two low charges as 56744262141173 and 36581425812560.

For an integer prefix length $P$, cycle $k$, and remainder $r=P\bmod k$, the squared deviation from the uniform cycle is exactly $r(k-r)/(kP^2)$. Hence for every lower length $A\le P$, it is at most $\min(1/A,k/(4A^2))$. The frozen certificates attach each nonnegative mass increment $\Delta M_j$ to an upper order $x_j$. The direct lower refund from the $1/A$ charge is therefore the positive part of $1/A-x_j/(4A^2)$, multiplied by $\Delta M_j$. Dropping the positive part produces the weaker globally valid expression $M/A-T/(4A^2)$, even when $x_j>4A$. I checked the exact histogram identity, its censored branch and the real endpoints independently. The earlier replay explicitly removes both credits specific to the old completion projection. The old-onset replay retains them in their audited domain. The original head plus two reserve ticks is applied exactly once to each window payment.

## Separate D=13 fixed-branch checks

#2577 proves prime $q=797493430081$ from residual block 29, excludes its sole-residual class of 1,622 true in-height divisors, and uses complete quotient scans for $j=22,\ldots,49$ when known block 22, 23 or 24 divides $e$. That antecedent does not cover the whole $j=49$ sector by itself.

#2585 uses the same fixed $U$ (receiver 1694572635), positive-$R$, negative-$L$, high-$t$ bridge and the original sector with blocks 34 and 36 absent from $k$. A valid phase $j$ forces $\sigma-(13He)^2=3^{2j}\pmod{3^{2j+1}}$ by exact leading-ternary-unit squareness. The two unit roots lift uniquely, and $e\equiv1$ or $17\pmod{96}$ gives one CRT class for each root with step $32\cdot3^{2j+1}$. Clipping at the literal closed bounds yields two $j=49$ lanes of 23677511 addresses each. A unit gcd for each exact product batch rules out every residual prime factor at each address. The inherited $r=1$ exclusion then closes all $j=49$ in this fixed sector. For $e=qu$ the multiplier is coprime to the step; dividing the residue and both endpoints gives all mixed-$q$ quotients in phases $37,\ldots,49$. The replay checks 18866942 such terms and 47355022 full-lane terms, with 1034729 product batches in total. Both actual local controls for the GMP worker pass. The two newly proved primes and six residual classes produce 1254 genuine in-height divisors, including 135 actual mixed-$q$ divisors; all surviving signed axes in those classes fail the two specified exact gates. Other lower mixed phases and other fixed-$U$ branches remain open. The original two seven-row anchors are controls.

## Replay

Run **python3 -IB verify_bundle.py** to verify the manifest, immutable source hashes and recorded receipts. Add **--run** to replay the independent arithmetic, both earlier/original window scalers, #2579, and both D=13 drafts. The full D=13 scan uses a local C compiler and GMP for speed. Pass **--stdlib** alongside **--run** to use the pinned pure Python fallback. The portable verifier performs no network operations.
