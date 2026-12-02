# Incrementing the A303656 address sieve with overlapping quotient periods

The prime $727$ gives an offset-independent valuation gate on the original nonnegative exponent grid. Its quotient period shares $7$ with the $223$ clock. The joint root frequency on a fixed native row can differ from the product of the marginals, so the new count uses component-wise inclusion-exclusion. The resulting limiting exclusion frequency for the eight gates on growing native rectangles is
\[
\frac{3294472486645412593127}{8634721927602497126400}
=38.153776\%\quad\text{(rounded)}.
\]
The increment over the seven-gate result is $26099477320058448367/8634721927602497126400$, about $0.302262$ percentage points. The finite quotient and depth counts below are separate, exactly periodic calculations. The A303656 sequence-density question remains open.

## Source and the new prime

Use $s=\sqrt{10}$, $\gamma=7969+2520s$, $B=(3+s)^{10}=39480499+12484830s$, and $A=\gamma/31$. In the original source write
\[
a+5bs=\gamma^jB^n,\qquad d=a^2-250b^2=31^{2j},\quad U=ab+wd,\quad H=100b^2+18d.
\]
For rational $w$, the source ordinate is $F_w=11U^2+2HU-16d^2$. The identity
\[
(11U+H)^2-11F_w=100V,\qquad V=100b^4+36db^2+5d^2
\]
follows by completing the square. For $(x,y)$ the coordinates of $A^jB^n$, put
\[
z=(y/5)^2,\qquad Q(j,n)=V/d^2=100z^2+36z+5.
\]
In particular $Q$ is positive on the ordinary grid. At $727$, $d$ and $100$ are units, and $11^{363}\equiv-1\pmod{727}$. If $F_w=f^2$ for rational $f$, $100V$ is a norm $r^2-11f^2$. Scaling by the lower valuation of $r,f$ gives a norm of two integral coordinates with at least one unit. Its reduction is nonzero since $11$ is a nonsquare. Consequently the rational norm has even valuation, and odd valuation of $Q$ excludes every rational offset.

The prime $727=7\cdot104-1$ was chosen for the factor $7$ in its norm-one group order, already present in the $223$ quotient. Trial division through $\lfloor\sqrt{727}\rfloor$ verifies primality. The two Euler values for $10,11$ are both $-1$. Pair multiplication $(x,y)(u,v)=(xu+10yv,xv+yu)$ gives this order check modulo $727$.

| Power of $B$ | Pair |
|---:|---|
| $728$ | $(1,0)$ |
| $728/2$ | $(726,0)$ |
| $728/7$ | $(476,22)$ |
| $728/13$ | $(627,494)$ |
| $318$ | $(46,222)$, equal to $A$ |

The four root labels in the complete orbit of $B$ are $31,333,395,697$. The corresponding pairs are $(273,257),(454,257),(454,470),(273,470)$. The verifier evaluates the quartic all the way around the orbit. The intrinsic lift is $B^{728}\equiv1+270\cdot727s\pmod{727^2}$.

The seven-gate stride was $L_7=42333984$. The new stride is $L=\operatorname{lcm}(L_7,728)=13L_7=550341792$, coprime to $47,199,223,331,367,727$. The five old first lift slopes are multiplied by $13$ modulo their own primes, so they remain units at every old root. At $727$, $B^L\equiv1+668\cdot727s\pmod{727^2}$. The first difference of $Q$ divided by $727$ at a root $(x,y)$ is
\[
(200z+36)\frac{2xy\cdot668}{25}\pmod{727}.
\]
The values are $92,635,92,635$ in label order. At every actual address in a root class the same slope applies, because the expression uses only the state modulo $727$.

For any of the six lifting primes, $B^L\equiv1+pc_ps\pmod{p^2}$ with a unit slope at each root. The binomial identity gives $B^{Lp^{e-1}}\equiv1+p^e c_ps\pmod{p^{e+1}}$ for all $e\ge1$. In a root cell, at each depth exactly one of the $p$ possible next digits preserves divisibility by the next power of $p$. This is an affine equation with unit coefficient for each actual fixed $j$. Conditional on a root cell the odd-valuation probability is thus
\[
\rho_p=\sum_{e\text{ odd}\ge1}(1-1/p)p^{-(e-1)}=\frac{p}{p+1}.
\]
After fixing the finite clock labels by fixing $(j,n)\bmod L$, the higher $n$ digits of the different primes are independent by CRT. At any fixed depth their required residue classes may depend on the fixed $j$ without changing their joint proportions. The rigid $11$ and $23$ gates are already determined by the finite base cell. The program replays the old full orbits and slopes via the included seven-prime source. [Public four-prime baseline](https://github.com/Samsen879/a303656/pull/2613) · [Pinned original source formulas](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/offset_check.py)

## Weighted graph and insertion rule

Suppose each gate has a period $m_i$, a slope $\alpha_i$, and allowable labels $r_i\bmod m_i$ with associated conditional exclusion weights $\omega_i(r_i)$. For a simple lifting root under a common unit stride the weight is $\rho_{p_i}$. The formulas also permit distinct weights within a clock, including zero or one. Each modular label represents a unique event for that gate. Assume that once these finite outputs have been fixed, the remaining lift digits factor between primes, as above.

Fix the common base cell $(j_0,n_0)\bmod M$. Write $j=j_0+Mu$, $n=n_0+Mv$. For clock $i$ define $g_i=\gcd(M,m_i)$ and $q_i=m_i/g_i$. Allow the root label $r_i$ only if it matches $\alpha_i j_0+n_0$ modulo $g_i$. Its projected residue is
\[
b_i=\left(\frac{r_i-\alpha_i j_0-n_0}{g_i}\right)(M/g_i)^{-1}\pmod{q_i},
\qquad v\equiv b_i-\alpha_i u\pmod{q_i}.
\]
For $q_i=1$ the congruence imposes no restriction. Within any subset of clocks choose one projected label each. Their joint occurrence is equivalent to the pairwise conditions
\[
(\alpha_i-\alpha_k)u\equiv b_i-b_k\pmod{\gcd(q_i,q_k)}.
\]
For a fixed $u$, this is a direct admissibility test. Otherwise reduce each linear congruence by the gcd of its coefficient with its modulus and merge the conditions on $u$ by generalized CRT. A consistent tuple gives one $u$-class modulo $U_0$, and then for each such $u$ one $v$-class modulo $D=\operatorname{lcm}(q_i)$ over the subset. Its uniform frequency in the quotient rectangle is $1/(U_0D)$. On a fixed compatible row use $1/D$. Label tuples are disjoint within a given subset, so their exact joint exclusion weight is the sum of these frequencies times $\prod_i\omega_i(r_i)$. Ordinary inclusion-exclusion over subsets gives the component survival $S_C$, with the empty subset contributing one.

Connect clocks whenever $\gcd(q_i,q_k)>1$. The least common multiple of the quotient periods in one component is coprime to that in any other component. Hence the pairs of quotient digits, and the weighted survival expectations $S_C$, factor between components by CRT. This applies also when $u$ is fixed, using CRT just in $v$.

When a new clock is appended, find the old components to which it has an edge. Only those components are joined into $C_{\mathrm{new}}$. The gain in excluded weight, conditional on the base cell, is
\[
\left(\prod_{\text{untouched }C} S_C\right)
\left(\prod_{\text{touched }C} S_C-S_{C_{\mathrm{new}}}\right).
\]
An empty product is one. Thus every untouched component can retain its old calculation. A gate that touches several old components merges all of them. The code checks such a bridge, with unequal label weights, against a complete small finite quotient rectangle.

For the native application take $M=1584$. The first four gate clocks lie in $M$. As in the seven-prime count, weight zero on either rigid obstruction $(j-n)\equiv3\pmod6$ or $(j+n)\equiv6\pmod{12}$. Otherwise give weight $W=(1\text{ or }48)(1\text{ or }200)$, choosing $1$ where the corresponding $47$ or $199$ root occurs. The conditional survival contribution of these four clocks is $W/9600$. Enumerate the $M^2$ cells, multiply the insertion formula by $W/(9600M^2)$, and sum. For the ordered extras $223,331,367,727$ the quotient periods are $14,83,23,91$. The new gate merges only the singleton at $223$, retaining the $331$ and $367$ components. A second calculation solves all original affine native clock labels jointly, before the quotient projection, and agrees on the old exclusion, increment, and new union. Their exact fractions are

| Excluded addresses | Limiting rectangular frequency |
|---|---:|
| Old seven gates | $9867084317489899/26067872019087360$ |
| New gate while surviving the old seven | $26099477320058448367/8634721927602497126400$ |
| Eight-gate union | $3294472486645412593127/8634721927602497126400$ |

### When an enlarged stride contains an old lift prime

The displayed native count needs no such reconditioning. For reuse, suppose an intrinsically simple clock at $p$ has period $o$ prime to $p$, with unit step at $B^o$, but the enlarged stride $L$ has $k=v_p(L)>0$. Use the refined period $m=o p^k$ and labels modulo $m$. The matching label of $A$ exists and is unique at depth $p^{k+1}$. Indeed the norm-one kernel reducing to the identity modulo $p$ has at most $p^k$ elements, since its imaginary coordinate is divisible by $p$ and determines its real coordinate near $1$. The element $B^o$ has order exactly $p^k$ there by the binomial step and generates that kernel. Since $A$ has a label at depth one, the matching lift follows.

For a refined label compute $Q\bmod p^{k+1}$. A determined valuation $e<k+1$ gives weight $1$ for odd $e$ and $0$ for even $e$. A zero residue gives weight $p/(p+1)$ if $k+1$ is odd and $1/(p+1)$ otherwise, by summing the geometric law starting at valuation $k+1$. These refined clocks still divide $L$ and $B^L$ lifts one further digit per step at depth $p^{k+1}$ with a unit slope. The remaining digits of distinct primes again factor. Recompile any such affected old clock before applying the graph rule. When a refined clock extends beyond $M$, include it in the quotient calculation instead of freezing its old base weight. The source exposes the refined-label construction and checks that fixing one extra digit of the $727$ clock preserves its exact marginal.

## Native collision and finite controls

Take the base cell $(j_0,n_0)=(0,31)\bmod1584$. At $223$ the allowable quotient residues are $0,7\bmod14$ and at $727$ the sole residue is $0\bmod91$. The slopes are $123$ and $318$. Compatibility is exactly $u\equiv0\pmod7$. Thus on a compatible fixed $u$ row there are two joint-root $v$ classes modulo $182=\operatorname{lcm}(14,91)$, yielding $1/91$. On an incompatible row there are zero. The product of the individual root marginals is $(2/14)(1/91)=1/637$ on every row. Under parity gates the simultaneous exclusion weight on each fixed row multiplies the true joint-root frequency by $\rho_{223}\rho_{727}$. This is a strict test of conditional independence. Averaging over the seven $u$ classes restores the product in this example. The verifier counts exactly $52$ joint root points in a full $182$ by $182$ quotient rectangle.

For actual addresses, $u=7$ means $j=11088$. The compatible values $v\bmod182$ are $49,140$. At $u=1$ the two clocks have no common $v$ in the complete period. At $(j,n)=(11088,77647)$, normalized $Q$ has residues $190\cdot223\bmod223^2$ and $401\cdot727\bmod727^2$. On the fixed $u=7$ row, each of the two joint-root classes has exactly $222$ and $726$ first digits respectively producing valuation one. Direct modular enumeration verifies these two counts and CRT gives $322344$ addresses with both valuations exactly one in one full $v$ period of $29506022=182\cdot223\cdot727$. This is a finite valuation-one count, with a specified period and a fixed row.

At $(j,n)=(99,581)$ the new gate contributes independently of the earlier seven in the sense of a new exclusion: $Q\equiv249\cdot727\pmod{727^2}$ and the earlier residues are $(1,3,16,166,118,86,98)$. The valuation-two companion at $(99,11557178213)$ preserves those seven residues and gives $Q\equiv446\cdot727^2\pmod{727^3}$. The first lift digit is $21$ and the next digit giving divisibility by $727^3$ is $169$, verified by enumeration.

## Rectangular limit

To prove that the exact quotient averages give the claimed limit on the original integer grid, first record only odd valuations below depth $E$. For fixed $E$, the mask is periodic in both coordinates with common period $D_E=L\prod_p p^{E-1}$ over the lifting primes. The congruences $A^L\equiv B^L\equiv1\pmod p$ and binomial lifting justify the period. A translated rectangle of side lengths $J,N$ differs from its full period blocks by a fraction $O(D_E/J+D_E/N)$, uniformly in its lower corner. This step concerns a fixed finite-depth periodic mask.

For each fixed actual $j$, a prime $p$ with $r_p$ simple root labels in a clock of order $o_p$ has at most $r_p$ classes of $n$ modulo $o_p p^{E-1}$ with valuation at least $E$. Therefore its contribution to the possible discrepancy is at most $r_p/(o_p p^{E-1})+r_p/N$ on a row of length $N$. Sum over the six lifting primes, let both sides grow at fixed $E$, and then let $E$ tend to infinity. Exact zero is absent on the original grid since $Q>0$. The unique $p$-adic zero in each compatible root fibre lies in one class at every depth, so it has zero limiting mass.

## Replay

Use Python 3.9 or later. The local archive contains the verifier, its unchanged seven-prime arithmetic dependency, a replay log, and a checksum manifest. From the extracted directory run

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
