# Extend actual four-prime support past the single-fiber depth range

Weighted shared exponent collisions support genuine native b₂ representations at L≤W≤L^(3/2−ε) with fixed four-prime valuations; actual high-depth vectors on a positive fraction of original short-window targets. Root true fixture/phase replay passed, independent proof queued. No global zero-rate improvement.

I obtained an unconditional extension of the native four-prime support theorem. The simultaneous square divisor can now be as large as \((\log X)^{3/2-\epsilon}\), versus the previous single-fiber range below \(\log X\). The gain comes from averaging **actual shared phases** with a weighted label-collision bound. It gives a positive proportion of represented integers in each of the original short-window slices, with growing multiplicity from the prescribed high valuations.

## Theorem

Fix \(0<\theta<1\), \(A>0\), and \(0<\epsilon<1/2\). Put \(L=\log X\), and let \(I=(x,x+Y]\subset[X/2,X]\) with \(Y\ge X/L^A\). Take either \(r=71\) or \(179\bmod216\).

Use the two native label rectangles \(s=3^c+5^d\) specified below. Write \(P=7\cdot11\cdot19\cdot31\). Uniformly for every choice \(k_p\ge1\) with
\[
L\le W=\prod_{p\mid P}p^{2k_p}\le L^{3/2-\epsilon},
\]
a positive proportion of the integers in \(I\cap(r\bmod216)\) have
\[
\gg_{\theta,A,\epsilon} L^{3/2}/W
\]
distinct labels from the first rectangle satisfying
\[
b_2(n-s)=1,\qquad v_p(n-s)=2k_p\quad(p\mid P).
\]
The same assertion holds separately for the second rectangle. The constants are independent of the endpoints, the depths, and the choice of the two slices.

In particular, for every fixed \(0<\delta<1/2-\epsilon\), a positive proportion of targets in each slice support \(\gg(\log\log X)^4\) different joint depth vectors with \(W\ge L^{1+\delta}\). This conclusion holds for either rectangle separately. The proof gives no new upper bound on the overall exception rate or on the centered covariance.

### 1. The actual shared phases

In the first rectangle take \(c\equiv0\bmod8\), \(d\equiv8\bmod216\), with \(\log_X3^c\in[\theta/4,\theta/3]\). In the second use \(c\equiv0\bmod8\), \(d\equiv80\bmod216\), with \(\log_X3^c\in[\theta/2,2\theta/3]\). In both, \(\log_X5^d\in[\theta/12,\theta/6]\). These are the height ranges used here from the native pair construction. [Native rectangle predecessor](https://github.com/Samsen879/a303656/pull/1819)

Use the fixed positive-fraction subrectangles
\[
 c=360i,\qquad d=d_0+11880j,\qquad d_0=8\ \text{or}\ 3968.
\]
Both index intervals have lengths \(\asymp L\). The labels within either rectangle are distinct for sufficiently large \(X\), since consecutive distinct \(3^c\) differ by more than the entire \(5^d\) range. The two rectangles are disjoint by their height ranges.

Set \(a=3^{360}\), \(b=5^{11880}\), \(Q_0=498883=7\cdot11^2\cdot19\cdot31\), and \(S_0=1+5^8\). At \(p=7,11,19,31\), the valuations of both \(a-1\) and \(b-1\) are respectively \(1,2,1,1\). Also \(5^{3968}\equiv5^8\bmod Q_0\). With \(Q=P^2W\) and \(q=Q/Q_0\), the precise label address is
\[
 s=S_0+Q_0\bigl(f(i)+g(j)\bigr),\qquad
 f(i)=\frac{a^i-1}{Q_0},\quad
 g(j)=\frac{5^{d_0}b^j-5^8}{Q_0}.
\]
LTE gives \(v_p(f(i)-f(i'))=v_p(i-i')\), and the identical statement for \(g\). Both maps reduce to permutations on a full period of any modulus supported on \(P\). The same \(i,j\) are used at every prime.

Let \(N(\sigma)\) count labels with \(f(i)+g(j)=\sigma\bmod q\). Their physical even cell is
\[
 n\equiv r\bmod216,\qquad n\equiv S_0+Q_0\sigma+W\bmod Q.
\]
For each selected label, the quotient \(m=(n-s)/W\) is \(1\bmod P^2\), a unit modulo \(216\), and \(1\bmod4\). Its progression has the fixed modulus \(216P^2\), with the exact endpoints \((x-s)/W,(x+Y-s)/W\). Thus all four valuations are exactly \(2k_p\). Replacing \(W\) by \(11W\) **in the target residue only** gives the companion odd cell, in which every selected label has \(v_{11}(n-s)=2k_{11}+1\).

### 2. Completion with a shared residue restriction

Restrict an index to \(i=i_0+Ku\), put \(B=(K,q)\), and subtract the first value and divide the resulting difference by \(B\). The resulting map modulo \(q/B\) is again a permutation. At every active prime its power increment \(a^K-1\) has valuation \(v_p(Q_0)+v_p(K)=v_p(Q_0 B)\). The same argument applies to the \(j\)-axis.

For a primitive additive frequency of denominator \(D\mid q/B\), the complete sum of either compressed map, with any linear twist in \(u\), is \(O_P(K\sqrt D)\). To see this locally at \(p^h\), put \(k=\lceil h/2\rceil\) and write \(u=t+p^kv\). After division by the normalizer, the power is linear in \(v\bmod p^{h-k}\). The \(v\)-sum forces a unit times \((a^K)^t\) to a specified residue modulo \(p^{h-k}\). The order of \(a^K\) there is \(p^{\max(0,h-k-v_p(Q_0)-v_p(K))}\). Consequently there are at most \(p^{v_p(Q_0)+v_p(K)+1}\) surviving \(t\bmod p^k\). Multiplication over the fixed primes gives the bound. Interval completion then gives \(O_P(K\sqrt D\log(2D))\). Full periods contribute zero because the untwisted map is a permutation.

For \(K=1\), Parseval applied to the two index sums gives
\[
 \mathbb E_{\sigma\bmod q}\left|N(\sigma)-\frac{\#i\,\#j}{q}\right|^2
 \ll L\log^2L.
\]
Indeed, bound one nonzero-frequency sum by \(O(\sqrt q\log q)\), and use \(\sum_\xi |S_g(\xi)|^2\ll qL+L^2\) for the other. Since \(q\asymp W\), the relative variance is \(O(L^{-2\epsilon}\log^2L)\). Hence \(N(\sigma)\asymp L^2/q\) on \(1-o(1)\) of the phases.

### 3. Weighted collision bound

The bound needed for the physical second moment is stronger than unweighted phase occupancy. For any fixed \(C>0\), put \(H=5\cdot216P\) and
\[
 \mathfrak S_C(h)=\prod_{\ell\mid h,\ \ell\nmid H}(1+C/\ell).
\]
For distinct labels within either rectangle,
\[
 \sum_{\sigma\bmod q}\;\sum_{\substack{s,t\text{ in phase }\sigma\\s\ne t}}
       \mathfrak S_C(s-t)\ll L^4/q. \tag{1}
\]
The same bound holds across the two rectangles.

First, for each \(0<|h|\le X\) and fixed \(\eta>0\),
\[
 \mathfrak S_C(h)\ll_{C,\eta}
 \sum_{\substack{e\mid h,\ e\le L^\eta\\(e,H)=1,\ e\ \mathrm{squarefree}}}
 \frac{C^{\omega(e)}}e.
\]
Discard primes above \(L^\gamma\) for a fixed sufficiently small \(\gamma>0\). The discarded reciprocal sum through \(L^2\) is bounded by Mertens, and above \(L^2\) it is \(o(1)\) by the bound on \(|h|\). In the remaining finite Euler product, the normalized divisor weights have mean log divisor at most \(C\sum_{\ell\le L^\gamma}\log\ell/\ell\). Choose \(\gamma\) so that this is below \((\eta/2)\log L\). Markov then retains at least half the weight below \(L^\eta\).

For such an \(e\), set \(K=\operatorname{lcm}(\operatorname{ord}_e a,\operatorname{ord}_e b)\le e^2\), and let \(r_0(e)\) be the part of \(\operatorname{ord}_e a\) coprime to \(P\). Partition all four indices modulo \(K\). The test \(e\mid s-t\) is exact on each four-class block. Each two-index histogram lives on one coset modulo \(B=(K,q)\). Within a coset, the completion argument gives normalized histogram variance \(O(K^2 L\log^2L)\), since \(q/B\gg L/K\). Two compatible histograms therefore have dot product equal to the product of their sizes divided by \(q/B\), with error \(O(qK^2 L\log^2L)\). There are at most \(K^4\) four-class blocks.

For the main term, fix the other three classes. The equality of phases modulo \(B\) specifies one class for \(i\bmod B\). The \(e\)-test specifies at most one class modulo \(\operatorname{ord}_e a\), since it fixes the literal value of \(a^i\bmod e\). As \(B\) and \(r_0(e)\) are coprime divisors of \(K\), the compatible fraction is at most \(1/(B r_0(e))\). With class lengths \(O(L/K)\), this proves the joint count bound
\[
 \#\{s=t\bmod Q,\ s=t\bmod e\}
 \ll\frac{L^4}{q\,r_0(e)}+qL e^{12}\log^2L. \tag{2}
\]
The count here is over index quadruples. Including the diagonal in (2) is harmless.

For completeness, the required order series converges:
\[
 \sum_{\substack{e\ \mathrm{squarefree}\\(e,H)=1}}
 \frac{C^{\omega(e)}}{e\,r_0(e)}<\infty.
\]
On a dyadic shell \(V\le r_0(e)<2V\), every supporting prime \(\ell\) has order \(um\), where \(u\) is \(P\)-smooth and \(m\le2V\). For each \(u\), these primes divide \(\prod_{m\le2V}(a^{um}-1)\), whose logarithm is \(O(uV^2)\), and they satisfy \(\ell\equiv1\bmod u\). For \(u\le\log^4(4V)\), combine the products and split the prime reciprocal sum at \((4V)^4\). Mertens bounds the low part by \(O(\log\log(4V))\), and the product-size bound controls the high part by \(O(1)\). For the larger \(u\), counting distinct primes from the product and summing the first possible reciprocals in \(1\bmod u\) gives \(O((\log(4V)+\log u)/u)\). Its sum is bounded using \(\sum_{u\ P\text{-smooth}}u^{-1/2}<\infty\). The Euler product on the shell is thus at most a fixed power of \(\log(4V)\), which is summable with \(1/V\) over dyadic \(V\).

Finally take \(\eta=\epsilon/100\). The total error from (2), relative to \(L^4/q\), is
\[
 \ll (q^2/L^3)\,L^{12\eta}(\log L)^{O_C(1)}=o(1).
\]
This proves (1) on the original coupled addresses.

### 4. From phases to true two-square hits

Let \(\kappa(m)\) indicate that all prime factors of \(m\) are \(1\bmod4\). In an even cell let \(K_\sigma(n)=\sum_s\kappa((n-s)/W)\), summing the selected native labels. Each hit is a genuine two-square hit because \(W\) is a square.

On the exact quotient progression above, the mean of each \(\kappa\) is \(\asymp L^{-1/2}\), uniformly over the actual endpoints. Here the modulus is fixed. For character \(\chi\) modulo \(216P^2\), the twisted Euler product has singular factor \((L(z,\chi)L(z,\chi\chi_4))^{1/2}\), up to an Euler product absolutely convergent near \(1\) and fixed Euler factors. Only the principal character and \(\chi_4\) produce the pole of order \(1/2\). Their coefficients add in every unit class \(1\bmod4\), giving a positive leading constant. The fixed-modulus Selberg–Delange expansion to order greater than \(A+2\) permits subtraction of both literal endpoints at length \(Y/W\). [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

For two distinct labels the mean product is \(\ll L^{-1}\mathfrak S_C(s-t)\). In the integer progression parameter there are two forbidden roots at each inert prime outside \(H\), merging precisely when the prime divides \(s-t\). The progression coefficient is the fixed unit \(216P^2\) at those primes. If \(T\) is the target cell length in progression steps, take Selberg support \(R=T^{1/20}\). The square weights have absolute value at most one, and the interval floor errors contribute \(O(R^4)\) by bounding the error for each pair of divisors by \(2^{\omega([d_1,d_2])}\). In the Selberg denominator, retain primes up to \(R^\gamma\) with \(\gamma>0\) fixed sufficiently small. The same log-divisor Markov argument retains a fixed fraction of this Euler product below \(R\). Mertens in the inert progression gives a factor \(\asymp\log R\), divided by at most \(\prod_{\ell\mid s-t}(1+C/\ell)\) from merged roots. Here \(\log T\asymp L\) uniformly. [Selberg upper-bound sieve and its weight bound](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/comment-page-1/)

By (1) and Markov, a fixed positive fraction of the phases have distinct-pair weight \(O(L^4/q^2)\) and \(N(\sigma)\asymp L^2/q\). On each such cell the first moment is \(\asymp L^{3/2}/q\) and the second is \(O(L^3/q^2+L^{3/2}/q)\). The first moment grows uniformly, so Paley–Zygmund gives the asserted threshold on a positive proportion of that cell. The cells are disjoint, and each contains \(Y/(216Q)+O(1)\) targets. Their union over the good phases gives a positive proportion of the original slice.

For the multiple-depth assertion, take a fixed positive-volume box in the coordinates \(2k_p\log p/\log L\), with coordinate sum strictly between \(1+\delta\) and \(3/2-\epsilon\). There are \(\asymp(\log L)^4\) vectors in the box. Summing the uniform positive target fractions and using the number of vectors as a pointwise upper bound gives a positive fraction of targets realizing a positive fraction of the vectors. Different vectors use disjoint label sets at a given target because the valuations are exact.

### Exact replay

The script checks the valuation table, a nontrivial shared-period collision across the two native phases, a compressed permutation with stride divisible by \(11\), and literal even/odd two-square controls. I ran the checks with Python’s standard library. The finite controls test the arithmetic identities at small periods.

Run `python3 -I -B check.py` in this directory.
