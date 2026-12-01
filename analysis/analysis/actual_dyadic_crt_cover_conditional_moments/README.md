# The height-bounded inert valuation-one cover mechanism

This is a three-part result about a sufficient modular mechanism, **not** about positivity of the actual two-square indicator. Among the literal integers in a dyadic window, the prime rows through `Z` concentrate around the conditional mass at `Y`. The CRT height budget lets the remaining large-prime rows delete only a smaller-order fraction. The exact scope is given below. No new universal integer representation, exception, or ppm improvement is claimed.

**The actual-integer survivor count has positive lower mass at the predicted scale. It also concentrates after conditioning on a growing small-prime cell.** The concentration is uniform over those cells, in absolute \(L^2\) at the natural scale. This gives relative concentration in cells whose small-prime survivor count is at least a fixed multiple of its natural scale. The result controls the budgeted valuation-one CRT cover mechanism. It gives no two-square witness and leaves rank-7 \(C\) **UNKNOWN**.

### Statement on physical dyadic cells

Put \(T=\log X\) and take
\[
Y=T^{1/10},\qquad
Z=\exp\!\left(T^{2/5}(\log T)^{1/10}\right).
\]
Use the same native rectangle \(2\sqrt X\le3^c\le X/2,\ 5^d\le\sqrt X\). Write \(H,J\) for its side lengths and \(N=HJ\). For large \(X\), the shifts are all below \(X\) and are distinct: the intervals of possible sums for different \(c\)'s are disjoint. Thus \(N\asymp T^2\) counts numerical labels as well as exponent pairs on this rectangle.

Let \(U_z(n)\) count labels surviving every inert valuation-one row at \(p\le z\), with the phase given by the actual integer \(n\). For a fixed physical cell \(n\equiv a\bmod M\), first refine it finitely if needed so that \(p^2\mid M\) whenever an inert \(p\mid M\). Put
\[
P_z=\prod_{\substack{p\le z,\ p\equiv3\bmod4\\p\nmid M}}
       \left(1-\frac{p-1}{p^2}\right),
\qquad
Q=M\prod_{\substack{p\le Y,\ p\equiv3\bmod4\\p\nmid M}}p^2.
\]
On each compatible residue \(b\bmod Q\), let \(K=U_Y(b)\). Expectations below are over the actual integers in \([X,2X]\cap(b\bmod Q)\).

**Uniformly in every such residue \(b\),**
\[
\mathbb E_b\!\left[
  \left(\frac{U_Z}{NP_Z}-\frac{K}{NP_Y}\right)^2
\right]=o(1).
\]
In particular, if \(K\ge\kappa NP_Y\) for a fixed \(\kappa>0\), then \(U_Z/(KP_Z/P_Y)\to1\) in probability, uniformly over those cells.

In the unconditioned dyadic interval, a fixed positive proportion of integers satisfy \(U_Z(n)\gg N/\sqrt{\log Z}\). The same conclusion holds in any fixed refined cell where at least a fixed positive fraction of the rectangle survives the rows forced by \(M\).

### Exact local factors and a physical sieve estimate

For a shift \(s\), the bad set at \(p\) consists of \(p-1\) residues \(s+pu\bmod p^2\), \(1\le u<p\). Write \(g_p=(p-1)/p^2\). For two shifts \(s,t\), the exact joint survival factors are

| Gap \(s-t\) | Joint factor \(f_p(s,t)\) |
|---|---:|
| \(p\nmid s-t\) | \(1-2g_p\) |
| \(p\mid s-t,\ p^2\nmid s-t\) | \(1-1/p\) |
| \(p^2\mid s-t\) | \(1-g_p\) |

In the middle case the bad sets occupy the same \(p\)-element fiber and omit different points, so their union has size \(p\).

Here the fundamental-lemma estimate follows directly from Bonferroni truncation. For a single shift or a pair, a squarefree product \(d\) of tested primes has \(\rho(d)\le d\,\tau(d)\) joint bad residues modulo \(d^2\). In a physical cell of modulus \(Q\) coprime to these \(d\), the parameter of the progression runs through a consecutive interval of length \(N_b\asymp X/Q\). The CRT intersection count is therefore
\[
N_b\,\rho(d)/d^2+O(\rho(d)).
\]
Truncate at consecutive degrees \(k,k+1\) with \(k=\lfloor T/(10\log Z)\rfloor\). All resulting \(d\) are below \(X^{1/8}\) for large \(X\). The total counting error after normalization is \(X^{-3/4+o(1)}\), using \(\sum_{d\le D}d\tau(d)\ll D^2\log(2D)\) and \(Q=X^{o(1)}\). For the product model the consecutive truncations differ by at most \(S^{k+1}/(k+1)!\), with \(S\le2\sum_{p\le Z,\ p\equiv3(4)}1/p=O(\log\log Z)\). This is \(O(T^{-100})\). Consequently the single and pair probabilities on actual integers equal their local products with **uniform absolute error \(O(T^{-100})\)**.

### The collision estimate

For \(Y<p\le Z\), set \(b_p=g_p/(1-g_p)\), and extend multiplicatively to squarefree products. The table gives
\[
\frac{f_p(s,t)}{(1-g_p)^2}
\le 1+b_p\,\mathbf1_{p\mid s-t}.
\]
For a squarefree \(m\) composed of tested primes, fix one label and the \(d\)-coordinate of the other. The congruence on its \(c\)-coordinate selects at most one class modulo \(o_m(3)=\operatorname{ord}_m(3)\). Hence the number of ordered pairs in the whole rectangle with \(m\mid s-t\) is at most \(N^2(1/o_m(3)+1/H)\). This remains an upper bound after restricting to the \(K\) low-prime survivors.

The useful bound on the divisor sum is
\[
\sum_{m>1}\frac{b_m}{o_m(3)}
\ll \frac{Y^{-1/5}}{\sqrt{\log Y}},
\]
where \(m\) ranges over products of primes in \((Y,Z]\). To prove it, call \(p>Y\) short-order if \(o_p(3)\le B=Y^{2/5}\). Every such prime divides \(\prod_{j\le B}(3^j-1)\), whose logarithm is \(O(B^2)\). Their total \(b_p\)-weight is therefore \(O(B^2/(Y\log Y))\), and the nonempty products made entirely of them have the same upper bound in total weight.

Every other \(m\) has \(o_m(3)>B\), as well as \(o_m(3)\ge\log_3(m+1)\). For \(R\ge Y\), the total \(b_m\)-weight up to \(R\) is at most
\[
\prod_{\substack{Y<p\le R\\p\equiv3(4)}}(1+b_p)
\ll\sqrt{\log R/\log Y}.
\]
Use \(o_m(3)>B\) up to \(\log m=B\), then sum the bound from \(\log_3(m+1)\) on geometric bands in \(\log m\). Each part costs \(O(1/\sqrt{B\log Y})\). The same inert-prime product estimate gives \(P_z\asymp(\log z)^{-1/2}\). [Williams, Mertens’ theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8).

Let \(V=P_Z/P_Y\). Expanding the pair majorant, treating the diagonal separately and using the uniform physical sieve estimate gives
\[
\mathbb E_b (U_Z-KV)^2
\ll KV+V^2N^2\left(
  \frac{Y^{-1/5}}{\sqrt{\log Y}}
  +\frac1H\sqrt{\frac{\log Z}{\log Y}}
\right)+N^2T^{-100}.
\]
After division by \((NP_Z)^2\), the bound is
\[
O\!\left(
\frac{\sqrt{\log Y\,\log Z}}{N}
+Y^{-1/5}\sqrt{\log Y}
+\frac{\sqrt{\log Y\,\log Z}}{H}
+T^{-90}
\right)=o(1).
\]
This proves the conditioned assertion even on cells with very small \(K\), in the stated absolute normalization.

For positive lower mass, run the same moment proof with a fixed lower cutoff of 3. The factor at 3, when present, costs at most a fixed multiplier in the pair bound. In the unconditioned interval, \(\mathbb E U_Z\asymp NP_Z\) and \(\mathbb E U_Z^2\ll (NP_Z)^2\). Paley–Zygmund gives the positive proportion. With a fixed physical cell, the same argument applies when its forced rows leave at least \(\eta N\) labels, for fixed \(\eta>0\).

### Consequence for budgeted CRT covers

At this \(Z\), the preceding determinant bound allows the high rows to delete only \(o(N/\sqrt{\log Z})\) labels under the dyadic modulus budget. The positive-proportion result therefore rules out a budgeted valuation-one cover on a positive proportion of actual integers. In each small-prime cell with \(K\ge\kappa NP_Y\), it rules one out on a \(1-o(1)\) proportion, uniformly.

The remaining lower-tail question is the mass of small-prime cells with \(K/(NP_Y)\) close to zero. The proof above controls the additional fluctuations from \(Y<p\le Z\), while leaving that small-prime lower tail open.

## Large-prime deletion bound used above

**A universal bound now rules out a large-prime-only cover under the dyadic CRT budget.** On a collision-free native rectangle with \(\Theta((\log X)^2)\) shifts, primes above
\[
\exp\!\left(A(\log X\,\log_2^*\log X)^{1/3}\right)
\]
can remove only an \(O(A^{-3})\) fraction of the rectangle, regardless of their chosen phases. The bound also applies after any low-prime panel, with its actual survivors as input. It leaves the adversarial low-prime panel open. This is an obstruction to a CRT cover, and establishes neither an actual all-label exception nor a lower bound on represented labels. The literal rank-7 \(C\) remains **UNKNOWN**.

### Exact residual bound

Write the exponent rectangle as \(H\) consecutive \(c\)-values by \(J\) consecutive \(d\)-values. Choose an integer \(w\ge2\), set \(Z=3\cdot15^{w-1}\), and define
\[
T_0=1,\qquad T_{i+1}=2^{T_i},\qquad
h(w)=2+\max\{i:T_i\le w\}.
\]
A row at any prime \(p>Z\), in **any** phase, hits at most
\[
D_w=h(w)\left\lceil\frac H w\right\rceil
          \left\lceil\frac J w\right\rceil
\]
exponent pairs, even if the row is allowed to remove every pair satisfying \(n\equiv3^c+5^d\bmod p\). In particular this bounds the actual valuation-one row.

Suppose the chosen rows use fresh distinct inert primes outside \(M\) and obey \(\log(L/M)\le\log(X/M)\), where \(L=M\prod_p p^2\). After applying the rows at \(p\le Z\), let \(R_{\rm low}\) be the number of surviving pairs. For any choices of the remaining phases, the final count is at least
\[
\boxed{\displaystyle
\max\!\left(0,\ R_{\rm low}
-D_w\left\lfloor
\frac{\tfrac12\log(X/M)-\sum_{p\le Z\ {\rm chosen}}\log p}{\log Z}
\right\rfloor\right).}
\]
For a numerical-label statement, use a collision-free rectangle. If the original menu contains that rectangle, its surviving shifts also survive in the original menu.

### Why a large prime is sparse on both axes

Partition the rectangle into boxes of at most \(w\) consecutive exponents on each axis. In one box write \(c=c_0+i,\ d=d_0+j\). A row imposes one linear congruence on the points \((3^i,5^j)\). If three points hit that row, their determinant with a column of ones is divisible by \(p\). Its absolute value is less than \(2\cdot15^{w-1}<p\), so it vanishes over the integers. Also, two different hits cannot share either coordinate, because the corresponding nonzero power difference has absolute value below \(p\). Thus all hits in the box lie on a real line, with distinct coordinates.

Here is the restriction on such a line. Sort the hits by increasing \(i\). A decreasing sequence of \(j\)-values cannot contain three hits: the ratio of consecutive \(3\)-power differences is greater than \(2\), whereas the corresponding decreasing \(5\)-power ratio is less than \(1/4\). For increasing \(j\), let \((a,b)\) and \((a',b')\) be consecutive gap pairs. Equality of the two consecutive-difference ratios gives
\[
3^a\frac{3^{a'}-1}{3^a-1}
=
5^b\frac{5^{b'}-1}{5^b-1}.
\]
Taking \(3\)- and \(5\)-adic valuations, respectively, yields
\[
b'\ge 2\cdot3^{a-1},\qquad a'\ge4\cdot5^{b-1}.
\]
Indeed \(v_3(5^k-1)=1+v_3(k/2)\) for even \(k\) and is zero otherwise. Likewise \(v_5(3^k-1)=1+v_5(k/4)\) when \(4\mid k\) and is zero otherwise. Hence the smaller gap grows from \(g\) to at least \(2^g\). The box width bounds every gap, giving at most \(h(w)\) hits. Summing over boxes and charging each large prime at least \(\log Z\) proves the residual bound.

Small-order primes stay in the low panel. Their exact valuation-one occupancy is a finite convolution of the two histograms of powers modulo \(p^2\), counting sums equal to \(n\bmod p\) and unequal to \(n\bmod p^2\). For \(p\ne3,5\), a simpler upper bound using both axes is
\[
\min\!\left\{J\left\lceil H/\operatorname{ord}_p(3)\right\rceil,\,
H\left\lceil J/\operatorname{ord}_p(5)\right\rceil\right\}.
\]
At \(p=3\), the first histogram includes \(3^c\equiv0\bmod9\) for \(c\ge2\), with \(c=0,1\) handled separately. The proof makes no equidistribution assumption on the low rows.

### Dyadic scale and the remaining actual-integer question

Put \(T=\log X\). Use the rectangle \(2\sqrt X\le3^c\le X/2,\ 5^d\le\sqrt X\). Both side lengths are \(\Theta(T)\), all shifts are below \(X\) for large \(X\), and the \(c\)-intervals of possible sums are disjoint. This supplies \(\Theta(T^2)\) distinct, active numerical shifts. Taking \(w=\lceil A(T\log_2^*T)^{1/3}\rceil\) in the bound above gives the stated \(O(A^{-3})\) maximum fraction removed by the high rows. In particular, a panel consisting entirely of primes above that cutoff cannot cover the rectangle for a sufficiently large fixed \(A\).

A concrete next analytic question uses **actual integers**, rather than independent row phases. Let \(U_Z(n)\) count the shifts in this rectangle surviving **all** inert valuation-one rows at primes \(p\le Z\) for the integer \(n\). If \(n\) admits a budgeted CRT cover, then \(U_Z(n)\) is at most the high-row deletion bound, since the cover’s low rows are a subset of these rows. For example, take
\[
w=\left\lceil T^{2/5}(\log T)^{1/10}\right\rceil.
\]
The high-row deletion bound is then \(o(HJ/\sqrt{\log Z})\). Thus a lower-tail estimate of the form
\[
\#\{n\in[X,2X]: n\equiv a\bmod M,\ 
U_Z(n)<c\,HJ/\sqrt{\log Z}\}=o(X/M)
\]
for fixed \(M,a\) would rule out these budgeted valuation-one covers for almost every integer in that cell. That estimate is open here. Even if proved, it would concern the cover mechanism. A surviving label could still fail the two-square condition.

## Complementary construction for selected growing menus

**Multi-label prime rows raise the provable menu size from order \(\log X/\log\log X\) to order \(\log X/\sqrt{\log\log X}\)** for actual integers in \([X,2X]\). The gain holds for zero represented labels, and for singleton menus built from balanced native exponent rectangles in a fixed cell with a witnessed anchor. This leaves the full active menu, which has order \((\log X)^2\) distinct numerical shifts, outside the proved range. The literal rank-7 \(C\) remains **UNKNOWN**.

### Exact height and the dedicated-prime limit

Fix an integer \(X\), a cell \(n\equiv a\pmod M\), and a set of distinct shifts \(S\subset[1,X)\). Every label in \(S\) is active throughout \([X,2X]\). A row at an inert prime \(p\) removes \(s\) when \(n-s\) is a nonzero multiple of \(p\bmod p^2\), certifying \(v_p(n-s)=1\).

If the rows use distinct primes outside \(M\), write \(L=M\prod_p p^2\).

- **Zero labels.** Once the rows cover \(S\), \(L\le X\) guarantees a representative in \([X,2X]\).
- **Singleton.** Suppose the anchor \(s_0\) has a witnessed norm class in the cell, \(a\equiv s_0+x_0^2+y_0^2\bmod M\). If all row phases admit the anchor norm modulo their \(p^2\), CRT produces two coordinate classes modulo \(L\). Take \(|y|\le L/2\) in its class and take the first \(x\) in its class with \(x\ge\sqrt{X-s_0}\). Then \(n=s_0+x^2+y^2\) satisfies
  \[
  X\le n<X+2\sqrt X\,L+\tfrac54L^2.
  \]
  Thus \(9L^2\le X\) suffices for an actual point in the dyadic interval.

For \(r\) dedicated primes and fixed \(M\), even the cheapest choice costs \(\log(L/M)=(2+o(1))r\log r\). Thus the modulus budgets above allow at most \((\tfrac12+o(1))\log X/\log\log X\) dedicated labels for zero, and \((\tfrac14+o(1))\log X/\log\log X\) removals for the singleton coordinate construction. The leading costs are attained within these schemes for balanced native rectangles. For singleton repairs, use a pool of \(r+o(r)\) eligible inert primes of size \(O(r\log r)\) above \(r\). Each shift forbids only \(O(\sqrt r/\log r)\) of them by divisibility of its difference from the anchor, so an \(o(r)\) reserve suffices. These are modulus-budget limits. An individual CRT residue can fall early even when its modulus exceeds the budget. [Bennett–Martin–O’Bryant–Rechnitzer, prime counts in arithmetic progressions](https://arxiv.org/abs/1802.00085).

### Multi-label rows with a finite acceptance bound

Let \(\mathcal P\) be a panel of inert primes outside \(M\) up to \(z\), excluding 3 for the singleton estimate. Let \(\mathcal R\) be a pool of fresh inert primes in \((z,Y]\) outside \(M\).

**Zero.** For any shift, exactly \(p-1\) of the \(p^2\) phases remove it. Choosing a phase at least as good as the average at each row leaves at most
\[
r_0=\left\lfloor |S|\prod_{p\in\mathcal P}(1-1/p+1/p^2)\right\rfloor
\]
labels. Repair them one per prime. The explicit sufficient conditions are
\[
|\mathcal R|\ge r_0,\qquad
M\Bigl(\prod_{p\in\mathcal P}p^2\Bigr)Y^{2r_0}\le X.
\]

**Singleton.** Take the nonanchor labels from a rectangle of \(H\) consecutive \(c\)-exponents and \(J\) consecutive \(d\)-exponents. Deduplicate numerical shifts. For each \(p\in\mathcal P\), choose the two anchor coordinates uniformly modulo \(p^2\), independently across primes. For \(\Delta=s-s_0\) with \(p\nmid\Delta\), the probability of removing \(s\) is exactly
\[
t_p=\frac{(p-1)(p+1)}{p^3}.
\]
Indeed, each nonzero norm target modulo \(p\) has \(p+1\) coordinate pairs, each target lift modulo \(p^2\) admits \(p\) lifts per pair, and there are \(p-1\) target lifts giving valuation one. When \(p\mid\Delta\), charging zero removal gives a safe upper bound on survival.

Put \(\delta=\prod_{p\in\mathcal P}(1-t_p)\), \(b_p=t_p/(1-t_p)\), and \(b_m=\prod_{p\mid m}b_p\). In the next sum \(m\) runs over divisors of \(\prod_{p\in\mathcal P}p\), and \(o_m(3)\) is the order of 3 modulo \(m\). Some panel phases leave at most
\[
r_1=\left\lfloor
\delta HJ\left(1+\sum_{m>1}\frac{b_m}{o_m(3)}\right)+J
\right\rfloor
\]
distinct nonanchor labels. To see this, expand the survival bound \(\delta\prod_{p\mid\Delta}(1+b_p)\). For fixed \(d\), the condition \(m\mid3^c+5^d-s_0\) selects at most one class of \(c\bmod o_m(3)\), giving at most \(H/o_m(3)+1\) hits. Summing over exponent pairs upper-bounds the count on distinct shifts. The endpoint \(+1\) terms cost at most \(J\) after multiplication by \(\delta\), since \(\delta\prod_p(1+b_p)=1\).

For the repairs, let \(F\) be the maximum, over \(s\ne s_0\), of the number of primes in \(\mathcal R\) dividing \(s-s_0\). The explicit sufficient conditions are
\[
|\mathcal R|\ge r_1+F,\qquad
M\Bigl(\prod_{p\in\mathcal P}p^2\Bigr)Y^{2r_1}\le\frac{\sqrt X}{3}.
\]
At each repair step, at most \(F\) primes are forbidden by the difference and fewer than \(r_1\) are used. For an available \(p\), prescribe the anchor norm to equal \(s-s_0+p\bmod p^2\). The target is a unit modulo \(p\), so the same norm-and-lift count gives coordinates.

### Scale gain and scope

For fixed \(M\), take all eligible panel primes up to \(z=(\log X)/16\) and the repair pool in \((z,2z]\). Both zero and singleton survival products are \(O((\log z)^{-1/2})\), by the inert-prime Mertens product and the summable \(O(p^{-2})\) corrections. The singleton collision sum is bounded uniformly in \(z\). In fact \(o_m(3)\ge\log_3(m+1)\), and
\[
\sum_{m\le T} b_m\le \prod_{\substack{p\le T\\p\equiv3\bmod4}}(1+b_p)
=O(\sqrt{\log T}).
\]
Summing \(b_m/\log(m+1)\) on bands \(2^j\le\log m<2^{j+1}\) gives a convergent geometric bound. Consequently the singleton repair count is \(O(HJ/\sqrt{\log z}+J)\). [Williams, Mertens’ theorem for arithmetic progressions](https://doi.org/10.1016/0022-314X(74)90032-8).

The repair pool has \((1+o(1))z/(2\log z)\) primes. For balanced rectangles of size at most \(c_M\log X/\sqrt{\log\log X}\), with \(c_M\) sufficiently small, the respective repair counts are below \(z/(8\log z)\). Their shifts and anchor differences have logarithmic height \(O(\sqrt{HJ})\) for exponent intervals starting at \(O(\sqrt{HJ})\) and a fixed anchor. Hence all shifts are active and \(F=o(z/\log z)\). The panel costs \((1+o(1))z\) in log modulus, while repairs cost at most \((1+o(1))z/4\). This meets even the singleton height budget. One can make the moving rectangle collision-free by putting \(c\in[H,2H)\) and \(d\in[0,J)\) with \(5^J\le3^H\), then appending a fixed witnessed anchor. [Bennett–Martin–O’Bryant–Rechnitzer, prime counts in arithmetic progressions](https://arxiv.org/abs/1802.00085).

For comparison, the number of exponent pairs with \(3^c+5^d\le X\) is
\[
\frac{(\log X)^2}{\log 3\,\log 5}+O(\log X).
\]
The upper and lower bounding rectangles use individual powers at most \(X\) and \(X/2\), respectively. Replacing \(X\) with \(2X\) changes the count by only \(O(\log X)\). A collision-free subrectangle, with \(3^c\) between \(2\sqrt X\) and \(X/2\) and \(5^d\le\sqrt X\), already gives \(\Omega((\log X)^2)\) distinct shifts. The construction therefore gives zero or one **inside the specified growing menu**. It gives no all-label exception for the complete active set.

## Replay

Run `python3 -I -B small_menu.py`, `python3 -I -B high_rows.py` and `python3 -I -B conditioned_l2.py`. Root replay verified the literal controls. The asymptotic claims use the analytical arguments, not extrapolation from the inputs.
