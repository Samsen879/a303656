# A finite conductor average for the A303656 unequal-shift ledger

At \(X=2^{2048}+3/4\) the absolute normalized error allowances for the frozen
\(8\bmod60\) score are at most \(1.333108930\cdot10^{-14}\) on the initial
cut and \(5.261015298\cdot10^{-14}\) on the dyadic cut. These allowances
are for the unequal numerical shift correlations. They use the original
integer widths and the full eligible label counts. The arithmetic signed
tail has its own pinned charge and still exceeds the score margin at
this scale.

## The loss in the previous uniform allowance

The pinned effective pair ledger uses
\(A_\epsilon=(2b)^{2^b}\) with \(b=\lceil4/\epsilon\rceil\).
The rectangle envelope pays \(A_\epsilon^2\) for \(\tau(Q)^2\) at the
largest possible conductor. The subsequent divisor bound pays another
\(A_\epsilon^2\) across the gcd of the pivot row and the gcd in the
rectangle multiplier. The completion contribution to the closed
constant therefore contains \(A_\epsilon^4\). The other contributions
in that constant have at most one power of \(A_\epsilon\).
At \(\epsilon=1/32\), \(A_\epsilon=2^{8\cdot2^{128}}\). Since the
replayed frozen score has \(B=\max_{x,y}|S_{xy}|>1\), the previous
uniform allowance \(B C_\epsilon(1+U)^{31/32}/W\) exceeds
\(2^{32\cdot2^{128}-65}\) on each of these cuts. This is a comparison
of upper allowances.

## Sum the completion error over the regular pivots

Use the previous ledger's exact signed components, charts, wedges and
regular pivot \(a=gA\). Set \(J=\det M>0\), \(g\mid J\),
\(\delta=J/g\), and \(Y=T/g\), where \(T\ge1\) is the upper pivot radius.
In the odd chart the actual \(g\)'s are further restricted to be odd.
The original conductor is \(Q=DA,2DA\), or \(4DA\), with \(D=\gcd(A,15)\)
and the same parity and lift conditions as in the ledger. In every
case \(Q/A\mid60\). Thus \(\tau(Q)\le12\tau(A)\) by submultiplicativity.
This inequality retains the lifted modulus in the logarithmic factor
and the multiplier gcd in the pinned completion estimate.

For \(Y\ge1\), the following averaged bound uses no restriction on
the prime factors of \(\delta\):
\[
 \sum_{A\le Y}\tau(A)^2 (A,\delta)^{1/4}
 \le Y(1+\log Y)^3 \sum_{d\mid\delta}\frac{\tau(d)^2}{d^{3/4}} .
\]
Indeed \((A,\delta)^{1/4}\le\sum_{d\mid(A,\delta)}d^{1/4}\). Put \(A=dm\)
and use \(\tau(dm)\le\tau(d)\tau(m)\). On prime powers
\((e+1)^2\le\binom{e+3}{3}\), so \(\tau(m)^2\le d_4(m)\), the number of
ordered factorizations into four positive integers. Counting the fourth
factor after fixing the other three gives
\(\sum_{m\le V}d_4(m)\le V H_{\lfloor V\rfloor}^3\) for \(V\ge1\).
Keep just \(d\le Y\) for that argument, then add the other nonnegative
terms in the bound.

The pinned individual rectangle bound is
\[
 5g+3240g\,\tau(Q)^2(1+\log Q)^2 A^{3/4}(A,\delta)^{1/4}.
\]
After summing \(2\le A\le T/g\) and then over the admissible divisors \(g\),
the total per reduced class and sector, before its rectangle
multiplicity, is bounded by
\[
 T^{7/4}\,\mathcal D(J)\,
 \bigl[5+3240\cdot12^2(1+\log(60T))^2(1+\log T)^3\bigr],
 \qquad
 \mathcal D(J)=\sum_{gd\mid J}\frac{\tau(d)^2}{(gd)^{3/4}}.
\]
For the additive \(5g\) term, if \(Y\ge1\) then
\(5g\lfloor Y\rfloor\le5gY^{7/4}\), and the terms with \(d=1\)
pay that sum. If \(Y<1\) there are no discrete pivots.
For the other term, bound \(A^{3/4}\le Y^{3/4}\), use the averaged
bound, and collect \(gY^{7/4}=T^{7/4}g^{-3/4}\).
Multiplication by \(\ell L_c(K+B_K)\), in the notation of the pinned
ledger, gives a completion allowance for a chart. In particular
\(\ell\) is the number of prefixes, \(L_c\) the cap on reduced
class and sector count, and \(B_K=\min(K^2,100K+64)\).
No determinant or residue averaging across labels is used in this argument.

## Exact finite envelopes at the original cuts

Write \(h=t-s\) for the original positive even gap of a pair. With
\(t\le U\), a component's available upper length is \(\beta(U-t)\)
and its gap is \(\beta h\), where \(0<\beta\le1\). This includes the
doubling after reduction of an odd residual gap. Thus all nonempty
chart radii satisfy \(T^2\le2U\) and all \(J\le h/2\le U/2\).
The upper endpoints are \(U=2^{2048}\) and \(U=2^{2049}+1\);
in particular \(J\le2^{2048}\) in both cases.

For \(p^e\parallel J\) put \(x=p^{-3/4}\). The local part of
\(\mathcal D(J)\) is
\[
 \sum_{a+b\le e}(b+1)^2x^{a+b}
 \le \frac{1+x}{(1-x)^4}.
\]
This follows by multiplying the geometric series for \(a\) by the
generating series for \((b+1)^2\). It covers arbitrarily high native
valuations. Both this upper factor and \((1-1/p)^{-1}\) decrease in
\(p\). The product of the first 233 primes is at most \(2^{2048}\);
adjoining the next prime, 1481, gives a product larger than \(2^{2048}\).
Any \(J\) under the cap has at most 233 distinct primes, and its \(i\)-th
prime is at least the \(i\)-th prime in this first list. Extending its
support to the whole list of 233 primes therefore bounds both products.
The replay certifies
\[
 \mathcal D(J)<2^{39},\qquad
 \sigma_{-1}(J)=\sum_{g\mid J}\frac1g<16 .
\]
For the first product the software sets \(M=2^{32}\) and replaces
\(p^{-3/4}\) by
\((1+\lfloor(M^4/p^3)^{1/4}\rfloor)/M\). Nested integer square roots
give that floor, and its adjacent fourth powers are checked.
For the reciprocal divisor cap it multiplies the rational factors
\(p/(p-1)\) directly. The prime list is generated by exact trial
division. This only samples the first primes for a worst-case finite
envelope. It requires no native gap factorization.

The minor stages need a simple bound on \(\tau(n)\) for \(n\le 2^{2049}\).
For \(p\ge8\) one has \(e+1\le2^e\le p^{e/3}\).
For \(p=2,3,5,7\), the geometric sum gives
\((e+1)p^{-e/3}\le(1-p^{-1/3})^{-2}<36<64\), since
\(2^{-1/3}<5/6\). Hence \(\tau(n)\le2^{24}n^{1/3}\le2^{707}\).
This also applies to the original gap \(h\) when bounding availability.

## Chart budgets and the original score

Use \(K=2^{77}\) for all charts on both cuts. This is a fixed balancing
choice between the priced cover and completion, based on the finite
envelopes above. The pinned cover permits any positive integer \(K\).
The replay evaluates no grid of size \(K\). For direct mod-60 refinement
there is one odd chart. In the other cases there are at most four
unrefined charts over both signed components. In either case the sum
of \(L_c\) over charts is at most \(L_*=8\cdot16\cdot2880\).
Use the initial-cut values \((\ell,c_I)=(1,12)\) because the original
\(L=0<t\), and the dyadic upper bounds \((\ell,c_I)=(2,20)\).
The transformed cut endpoints remain exactly those in the ledger.

For each cut put \(R=\lceil\sqrt{2U}\rceil\),
\(P=\lceil R^{7/4}\rceil\), \(L_n=1+\frac34\lceil\log_2 n\rceil\)
for positive integer \(n\), and \(\Delta=2^{707}\).
The inequalities \(1+\log n\le L_n\) follow from \(\log 2<3/4\).
The replay calculates the logs' ceiling exponents using integer bit
lengths. The six unweighted allowances used for each pair in the cut
are
\[
\begin{array}{c|l}
 \text{completion}&
 \ell L_*(K+B_K)\,P\,2^{39}
        (5+3240\cdot12^2 L_{60R}^2 L_R^3)\\
 \text{area}&\ell L_* (4B_K/K^2)(2U)\,16\\
 \text{totient}&L_* c_I R(2L_R+1)\Delta\\
 \text{arithmetic deletion of } A=1&128 R\Delta\\
 \text{actual boundary}&2+6\lceil\sqrt{U-2}\rceil\\
 \text{integer availability}&\Delta/4 .
\end{array}
\]
The totient entry keeps all admissible \(g\), also \(g>T\), and uses
\(gB_1(T/g)\le T(2H_{\lfloor T\rfloor}+1)\) for each.
The \(A=1\), tie and zero-atom handling are the ones proved in the
previous ledger. The availability entry covers the exact difference
between the smooth length and the integer length
\((U-t+1)_+-(L-t+1)_+\), using \(F_{60}\le\tau(h)/4\).
These are upper allowances for the same absolute pair error, with
the real smooth term from the previous ledger.

For each original phase \(x\), let \(n_x\) count the labels
\((c,d)\) with \(3^c+5^d\le U\) in that phase. Put \(N=\sum_x n_x\)
and retain \(W=U-L\) in both cuts. Use the exact reconstructed
finite score \(S_{xy}=1-v_xv_y\). For the sum \(E\) of the six entries,
the weighted absolute unequal-shift error is at most
\[
 \frac{E}{W N^2} \sum_{x,y}n_x n_y |S_{xy}|.
\]
Indeed this upper sum includes all ordered label pairs, which bounds
its restriction to unequal numerical shifts. Labels with the same
numerical value still enter \(N\) independently. The original score
phases of the two labels of shift \(28\) also remain distinct.
For each \(c\), the eligible powers \(5^d\) form a prefix. Split its
length by parity of \(d\) and use the phase of \(c\bmod4,d\bmod2\).
The replay checks the parity count against explicit small labels,
then computes \(N=1141715\) and \(1141719\) on the two original cuts.

The original signed-tail replay gives independent harmonic charges
greater than \(0.000797124884\) and \(0.000797250074\) on these cuts.
The frozen square-drop margin is between \(0.000031255556441\) and
\(0.000031255556442\). The newly priced unequal-shift contribution
fits within the margin by itself. The signed-tail upper charges
still exceed the margin. The calculation gives no finite support
onset.

## Exact native control and replay

At native shifts \(s=2,\ t=652=3^3+5^4\), the canonical pair
\((15,51),(24,40)\) occurs at \(n=2828\equiv8\bmod60\).
Its rotated odd chart has \((g,A,J,Q)=(13,5,325,25)\). Here
\(\gcd(A,J/g)=5\) and \(\tau(Q)=3>\tau(A)=2\). Dropping either
the lift or the singular gcd would change the factor at a real
pivot. The replay checks the chart reconstruction, the gcd
regrouping and directed finite divisor sums. The remaining
finite controls and the two directed error allowances appear
in **ROOT_REPLAY.txt**.

Run **python3 -B verify.py** using Python 3.10 or later.
**SOURCES.md** lists the exact parent artifacts for the chart
bounds and frozen score.
