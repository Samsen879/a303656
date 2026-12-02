# Exact graph elimination and certified bounds for the A303656 offset grid

Weighted affine clocks with arbitrary overlapping periods can be evaluated by eliminating independent CRT variables. The cost is governed by the sizes of the elimination bags after private prime-power digits have been averaged out. When a bag exceeds the budget, weighted pair intersections and exhaustive conditioning partitions give exact rational lower and upper bounds.

The new evaluator reproduces the prior seven- and eight-gate native rectangular exclusion frequencies. On the 223/727 negative control it uses 49 shared states for rectangular averaging and seven for a fixed row. The A303656 sequence-density question remains separate.

## Weighted clock formulation

On the original grid use $A=(7969+2520\sqrt{10})/31$ and $B=(3+\sqrt{10})^{10}$. For $A^jB^n=x+y\sqrt{10}$ set $z=(y/5)^2$ and $Q(j,n)=100z^2+36z+5$. The native square-completion identity turns an odd valuation at each selected prime where $11$ is a nonsquare into an obstruction for all rational offsets. The earlier rigid gates and lifting rules supply the finite clock labels and their weights. On a simple root class the odd-valuation weight is $p/(p+1)$ under a unit stride. The already proved binomial lift and CRT for the remaining digits justify multiplying the survival weights conditional on the clock labels. Refined finite lift labels from the previous 727 toolkit fit the same formulation. [Public four-prime baseline](https://github.com/Samsen879/a303656/pull/2613) · [Pinned square-completion source](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/offset_check.py)

For a fixed old base cell $(j_0,n_0)\bmod M$, let $j=j_0+Mu$ and $n=n_0+Mv$. A projected gate is specified by a period $q_i$, an affine slope $\alpha_i$, and a function $\omega_i$ on the labels of $\mathbb Z/q_i\mathbb Z$. The function has values in $[0,1]\cap\mathbb Q$ and is zero on omitted labels. Its conditional exclusion weight at a quotient address is
\[
a_i(u,v)=\omega_i\big((\alpha_i u+v)\bmod q_i\big).
\]
Under a uniform rectangular quotient average the union weight is
\[
X=1-\mathbb E\prod_i(1-a_i(u,v)).
\]
This formula also holds when an actual quotient row $u$ is fixed and only $v$ varies. If useful, introduce independent uniforms $T_i$ and events $E_i=\{T_i<a_i(u,v)\}$. Then $X=\Pr(\bigcup_i E_i)$ exactly, and a joint event uses the product of the corresponding weights. This interpretation does not introduce any independence among the clocks themselves.

## Remove private prime-power digits

For each ordinary prime $\ell$ dividing a period, let $e_{i\ell}=v_\ell(q_i)$. Write $e_\ell^{(2)}$ for the second-largest of the $e_{i\ell}$ over the gates, with zeros allowed. Quotient CRT makes the pairs $(u\bmod\ell^e,v\bmod\ell^e)$ independent across distinct primes. Only one factor can use the digits past $e_\ell^{(2)}$ in either coordinate. Retain for each gate the modulus
\[
m_i=\prod_\ell \ell^{\min(e_{i\ell},e_\ell^{(2)})}.
\]
Given all retained digits, private higher digits are independent between gates. In the $\ell$ part of a gate, fixing the retained digits determines the low part of $\alpha_i u+v$. The uniform private higher digits of $v$ make its high part uniform among all extensions, for each fixed value of the high digits of $u$. This also proves the same statement when $u$ is fixed outright. Carry terms merely translate a uniform high part. Across the prime powers the extensions multiply by CRT.

Thus the factor for gate $i$ becomes $1-\bar\omega_i$ on the reduced label, where
\[
\bar\omega_i(r)=\frac{1}{q_i/m_i}
       \sum_{\substack{b\bmod q_i\\b\equiv r\pmod{m_i}}}\omega_i(b).
\]
Replacing every factor simultaneously preserves the entire product expectation. It also preserves every subset intersection, since dropping factors leaves the same private digits independent. A gate with $m_i=1$ becomes a constant. In particular components with no shared digits reduce to a product of one-gate averages. The verifier also tests unequal prime-power layers on complete finite rectangles and rows, including a modulus-one factor.

## Exact elimination and width bound

For every remaining prime $\ell$, retain the variable
\[
Y_\ell=(u\bmod P_\ell,v\bmod P_\ell),\qquad P_\ell=\ell^{e_\ell^{(2)}}.
\]
Its domain has size $D_\ell=P_\ell^2$ for a rectangle and $P_\ell$ on a fixed row. A reduced gate factor depends only on the variables for primes dividing $m_i$. Each table entry is obtained by reading the local residues of $\alpha_i u+v$ and joining them by CRT modulo $m_i$.

Join two variables in a graph when they appear in the same factor. For an elimination order, when eliminating $Y_\ell$, take all current factors involving it. Let their union of scopes be $B_\ell$. For each assignment to $B_\ell\setminus\{\ell\}$, multiply the bucket factors and average over the $D_\ell$ possible values of $Y_\ell$. Replace the bucket with this averaged factor. All outside factors are independent of the eliminated variable, so the replacement preserves the overall expectation. The factors remaining at the end are scalars, and one minus their product is $X$.

The induced graph step makes the surviving neighbors a clique. For an order of induced width $w=\max_\ell(|B_\ell|-1)$ and $D=\max_\ell D_\ell$, no bag has more than $D^{w+1}$ configurations. More precisely, with $b_\ell$ factors in the bucket, multiplication and averaging use a number of arithmetic operations bounded by a constant times
\[
\sum_i\prod_{\ell\mid m_i}D_\ell
+\sum_\ell(b_\ell+1)\prod_{k\in B_\ell}D_k.
\]
A factor, once in a bucket, is consumed there. Each step creates at most one new factor. For $g$ gates and $r$ variables this gives $O((g+r)D^{w+1})$ arithmetic operations after factoring and planning, apart from CRT indexing work polynomial in the scope size. Table storage is bounded by $O((g+r)D^{w+1})$ entries and the implementation does not materialize a whole temporary bag product. These are arithmetic and entry counts. The bit cost of exact rational operations depends on the resulting numerator and denominator lengths. An order of minimum induced width realizes the graph's treewidth. The implementation instead chooses the smallest current bag cardinality greedily and reports the actual width and largest bag of that order.

As a check, a synthetic connected path on six shared coordinates has $901800900$ points in its full CRT rectangle. Its width is one and its largest bag contains only $20449$ states. The exact answer agrees with the earlier label-based CRT inclusion-exclusion. These are synthetic moduli and weights.

## Bound certificate for an oversized component

At a node of a conditioning tree, let $\mu_i=\Pr(E_i)$ and $\mu_{ik}=\Pr(E_i\cap E_k)$ in that node's quotient distribution. The single-gate marginal is $\sum_r\omega_i(r)/q_i$. A selected pair can be computed without enumerating the common rectangle. Put $d=\gcd(q_i,q_k)$ and $\Delta=\alpha_i-\alpha_k$. The joint occurrence of labels $r,s$ requires
\[
\Delta u\equiv r-s\pmod d.
\]
On a rectangle it is either impossible or gives one $u$ class modulo $d/\gcd(d,\Delta)$. Given a compatible $u$, the joint $v$ class has period $\operatorname{lcm}(q_i,q_k)$. On a fixed row use the compatibility test directly. Multiply the corresponding class frequency by both label weights and sum over the disjoint label pairs. This computation uses only the pair's sparse label tables and integer gcds. Pair calculations can be limited to a declared budget.

For every uncomputed pair use $\widehat\mu_{ik}=\min(\mu_i,\mu_k)$ as an upper bound. Use the exact value for computed pairs. A certified lower bound is
\[
L_0=\max\left(0,\max_i\mu_i,\sum_i\mu_i-\sum_{i<k}\widehat\mu_{ik}\right).
\]
The last term is the second-order Bonferroni bound with each true pair overlap bounded from above. Pointwise, if $s$ events occur, $s-\binom{s}{2}$ is at most the indicator of their union.

Construct a maximum-weight forest from the computed edges with weights $\mu_{ik}$. If its edge set is $F$, a certified upper bound is
\[
U_0=\min\left(1,\sum_i\mu_i-\sum_{(i,k)\in F}\mu_{ik}\right).
\]
To see this, root each tree and list each parent before its children. A root adds at most its own probability to the running union. Each other vertex adds at most its own probability minus its overlap with its parent. Every forest edge is subtracted exactly once. The bound is valid for any forest of known nonnegative intersections, so maximizing its weight strengthens it.

At a split, condition on every state of one full shared CRT coordinate. Reproject the gates by writing $u=u_*+P u'$ and $v=v_*+P v'$ for that coordinate of modulus $P$. For a fixed row take $u_*$ to be the actual fixed row and then use $u'=0$. The unsplit coordinates retain their uniform distribution by CRT. Every child has equal mass. Average the child intervals and intersect the result with the parent's interval. A leaf can use exact elimination if its planned table work fits the budget, or just the pair bounds. The resulting equality and inclusion checks make the certificate reproducible without an exact enumeration of the parent. A full split can never widen the bound. With enough splits to fix all shared coordinates, each conditional weight is constant and the conditional product can be evaluated exactly.

The replay's synthetic oversized component has 18 weighted clocks on six shared coordinates, width five, and a largest bag of $901800900$ states. Its four-child certificate conditioned on the modulus-two coordinate gives the rigorous interval
\[
\left[\frac{222296021}{67334467200},\ \frac{5713527}{1726524800}\right].
\]
The certificate stores the clock data, the selected pairs at each node and every child of each split. Replay checks coverage, recomputes all leaf and parent bounds, and verifies the two rational endpoints. Tests against complete small grids cover both uncertain and exact leaves and reject a forged endpoint. The dense example is synthetic. Its interval is a certificate of finite weighted CRT mass.

## Native regression and negative control

The old base period remains $M=1584$. The quotient periods for $223,331,367,727$ remain $14,83,23,91$. In the base cell $(j_0,n_0)=(0,31)$ the $223$ projected root residues are $0,7\bmod14$ and the $727$ residue is $0\bmod91$. Private-digit averaging removes the exclusive factors $2$ and $13$, leaving just the shared coordinate modulo $7$. It gives reduced weight $\rho_{223}$ at label zero for the first gate (the two roots account for both private digits), and $\rho_{727}/13$ there for the second gate. The simultaneous root probability is $1/91$ on a compatible fixed row, such as $u=7$, and zero on an incompatible row, such as $u=1$. The product of their root marginals is $1/637$ on both rows. Rectangular averaging over $u\bmod7$ gives $1/637$. The native pair solver verifies both rows against direct finite enumeration and then repeats with the genuine odd-valuation weights. At the actual address $(11088,77647)$ the normalized residues $42370\bmod223^2$ and $291527\bmod727^2$ still certify valuations $(1,1)$.

For the full grid, retain the old weighted profiles from the first four gates. If a base cell has old survival weight $W/9600$, give it coefficient $w=W/(9600M^2)$, including $w=0$ for either rigid exclusion. If $X_c$ is the weighted exclusion of the remaining clocks in that cell, the full union is
\[
1-\sum_c w_c+\sum_c w_c X_c.
\]
Thus exact cell values give the exact union, and any cell intervals can be summed with the same nonnegative coefficients to give a certified native interval. The new evaluator recomputes all grouped profiles and recovers the established seven-gate value $9867084317489899/26067872019087360$ and eight-gate value $3294472486645412593127/8634721927602497126400$.

## Scope of the rectangular result

Every quotient calculation is an exact finite weighted CRT average. To obtain the limiting frequency on the native exponent grid, first retain only odd valuations below a fixed depth $E$. With $L=550341792$, the native mask at this depth is periodic in both coordinates with period $D_E=L\prod_p p^{E-1}$ over the six lifting primes. This follows from the binomial lift for the native powers of $A$ and $B$. On a translated rectangle of side lengths $J,N$, the boundary left after taking full period blocks has relative size at most $D_E/J+D_E/N$. For a fixed row of length $N$, the omitted tail for a prime with $r_p$ root labels and order $o_p$ has relative size at most
\[
\frac{r_p}{o_p p^{E-1}}+\frac{r_p}{N},
\]
because each root label leaves exactly one surviving class of $n$ modulo $o_p p^{E-1}$. Sum the tails over primes, let both side lengths grow at fixed $E$, and then take $E$ to infinity. The normalized value is positive at each ordinary native address, so exact zero does not contribute. This proves the limiting rectangular exponent frequency. Determining A303656 sequence density would require a separate argument relating these exponent addresses to sequence terms.

## Replay and reuse

The archive contains a standard-library implementation, byte-pinned copies of the two native calculation sources, the dense certificate, and replay and checksum records. In the extracted directory run

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --emit-certificate | diff -u certificate.json -
    sha256sum -c SHA256SUMS

The core API is Gate(modulus, slope, labels), where labels are distinct residue and exact rational weight pairs. Use exact_exclusion for an exact answer, or make_certificate and verify_certificate with an explicit budget. The optional fixed_u specifies a quotient row. To inspect cost before exact elimination, pass the result of strip_private_digits to elimination_plan. The trial factorization in this implementation is intended for finite clock moduli of manageable size. The width bound applies once the prime-power factorizations are known.
