# A native return tower beyond the six-shift Hall panel

## Fixed draft inputs

- [#3563 at 4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60](https://github.com/Samsen879/a303656/blob/4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60/analysis/pell-split-label-full-classification/PROOF.md)
- [#3564 at 67d831f09d15a83376a3026936f91f243d9afcba](https://github.com/Samsen879/a303656/blob/67d831f09d15a83376a3026936f91f243d9afcba/analysis/jr6-high-order-hall-panel/PROOF.md)
- [#3565 at 738eaab32a0f9b1fd0c5a126ce45bed7855bacac](https://github.com/Samsen879/a303656/blob/738eaab32a0f9b1fd0c5a126ce45bed7855bacac/analysis/jr6-mixed-prime-order-panel/PROOF.md)
- [#3566 at 4d8f245afbd330944e7dad853af2d33b2a3a1d3c](https://github.com/Samsen879/a303656/blob/4d8f245afbd330944e7dad853af2d33b2a3a1d3c/analysis/jr6-native-factor-budget/PROOF.md)

These are draft inputs. The high clocks are prime and below 100000, the
low and old clocks are below 50000 (the old fixed parity condition also
fits below the high cutoff). The native factor budget leaves those rows
unchanged. The split-label classification concerns the labels only.
The result below neither extends a bit threshold nor uses new fixed
witness primes for coverage.

## The actual modulus

Use \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\) and the
original \((u_j,v_j)^t=T^j(1,1)^t\) and \(n_j=70u_j^2+4\).
For each even integer \(B\ge8\) put \(L_B=\operatorname{lcm}(1,\ldots,B)\)
and \(a_p=\lfloor\log_p B\rfloor\) for primes \(p\le B\).
For odd \(p\le B\) let \(t_p=\operatorname{ord}_p(T)\),
\(b_p=v_p(t_p)\), and
\[
 w_p=\min_{i,j}v_p\big((T^{t_p}-I)_{ij}\big).
\]
Here a zero entry has infinite valuation. The minimum is positive and
finite since the matrix is the identity mod \(p\) and has a real
eigenvalue \(4+\sqrt{15}>1\). Define
\[
 M_B=2^{a_2+3}\prod_{3\le p\le B,\ p\ \mathrm{prime}}p^{\,w_p+a_p-b_p}.
\]

**Claim.** The exact *full* order on this actual positive modulus is
\(k_B=\operatorname{ord}_{M_B}(T)=2L_B\).
For odd \(p\), a binomial expansion of \(T^{t_p}=I+p^{w_p}U\),
where \(U\) has a unit entry, gives exact matrix depth \(w_p+r\)
on exponent \(t_pp^r\). Raising by an exponent prime to \(p\) leaves
the depth unchanged. Thus the order of the displayed odd prime-power
factor is exactly \(t_pp^{a_p-b_p}\).
At 3 and 5 the base orders are 3 and 10, from the nontrivial unipotent
and negative-unipotent matrices. At unramified odd \(p\) the two
reciprocal eigenvalues give \(t_p\mid p-(15/p)\).
Since \(B\) is even, \(p+1\le B\) for odd \(p\le B\); all these base orders
divide \(L_B\). For 2, \(T^2\ne I\bmod4\) and \(T^4-I\) has minimum
entry valuation exactly 4. Its order on \(2^{a_2+3}\) is \(2^{a_2+1}\),
by the same exact doubling for a depth at least 2. Each \(p^{a_p}\)
is realized, the extra factor 2 is realized, and all local orders
divide \(2L_B\). The CRT proves the claim.

The moduli form a divisibility chain over the even \(B\ge8\), and every
actual fixed modulus divides a member of the chain since the exponents
of each prime tend to infinity. Universal six-shift success would
therefore be equivalent to success on an unbounded set of members of
this particular chain. The construction need not use Pell coefficients
of index \(L_B\). In fact \(\log M_B=O(B^2)\), since
\(p^{w_p}\le3y_{t_p}<\lambda^{t_p}\) for
\(\lambda=4+\sqrt{15}\) and \(T^t=\left(\begin{smallmatrix}x_t&3y_t\\5y_t&x_t\end{smallmatrix}\right)\).

## Exact obstruction from the original residuals

At **every** complete return modulo \(M_B\), all indices are multiples
of \(k_B\). At \(j=0\) the three hard residuals, for shifts \(2,6,10\),
are \(72,68,64\). At inert 3, the only one divisible by 3 is 72, with
valuation exactly 2. This parity is frozen because \(27\mid M_B\).
Indeed \(T^3-I\) has minimum 3-depth 2 and \(a_3\ge1\); for \(B=8\)
the formula gives \(M_B\) divisible by \(9\), not necessarily 27.
For the conclusions below we use even \(B\ge10\), for which
\(a_3\ge2\) and \(27\mid M_B\). At larger inert primes none divides
any of these three baseline values.

For odd \(p\ge7\), write
\(h_p=\operatorname{ord}((4+\sqrt{15})^2\bmod p)\).
This is the least index of \(T^h=\pm I\bmod p\). One may compute
in the quadratic algebra, or one coordinate of its norm-one group
when it splits. If \(h_p\mid k_B\), then \(u_j^2\equiv1\bmod p\)
at every complete return. Thus every inert witness for a hard residual
must have \(h_p\nmid k_B\). It must in particular carry an odd prime
power exceeding \(B\) or a power of 2 exceeding \(2B\).
As \(h_p\mid(p-(15/p))/2\), this proves:

1. Every odd inert witness at any complete return and for any of
   \(2,6,10\) has \(p>2B-1\).
2. For \(2B-1<p<4B-1\), a witness must have
   \(h_p=q^a>B\) for an odd prime \(q\), and
   \(p=2q^a+1\) with \((15/p)=+1\).

Indeed in the second range \(h_p<2B\). A missing power of 2 is
impossible, and an odd prime power exceeding \(B\) cannot have a
second factor in \(h_p\). Thus \(h_p\) is odd and \(2h_p\mid p-(15/p)\).
The latter even number is less than \(4B\), so it equals \(2h_p\).
As \(p\equiv3\bmod4\), its sign must be \(p=2h_p+1\).
These are necessary conditions; the exact shift phase still matters.
For \(B\ge100000\) every clock in the four pinned panels divides
\(k_B\), so none of their hard-shift rows works. This is an actual
failure of the panel on each member, irrespective of the size guarantee.
The three hard rows would require three different primes: any common
prime would divide a difference 4 or 8. Along this tower their sizes
and some required local prime-power factors tend to infinity.

## The split shifts still synchronize

The other three selected shifts are \(34=3^2+5^2\),
\(52=3^3+5^2\), and \(754=3^6+5^2\).
For these \(n_j-s=c(bv_j-au_j)(bv_j+au_j)\) with
\((c,b,a)=(5,3,1),(2,6,5),(5,15,19)\); direct expansion uses
\(5u_j^2-3v_j^2=2\). This gives the following short form of
[the split reflection theorem](https://github.com/Samsen879/a303656/blob/54b1bdd24365654e7fa53b13f489f51fc65e0533/analysis/pell-split-fresh-52-754/PROOF.md).

On any ordinary index progression first pass to a tail \(e+D\mathbb
Z_{\ge0}\) with \(n_e>s\). The two factors are positive on that tail.
Choose \(r<0\) congruent to \(e\bmod D\); reflection
\(u_{-j-1}=u_j,\ v_{-j-1}=-v_j\) gives \(bv_r-au_r=-d<0\).
For any product \(P\) of forbidden primes, copy the full state \(T^r\)
modulo \(4d^2abcP\) by choosing a large nonnegative index of the tail
congruent to \(r\) modulo the corresponding full matrix order.
Hence \((bv_j-au_j)/d\) is a positive integer congruent to
\(-1\bmod4dabcP\). It contains an odd inert prime at odd depth
outside \(P\) and the factors of \(dabc\). That prime cannot divide
both linear factors because an odd common prime prime to \(ab\)
would divide \(u_j,v_j\), which are coprime. The exact odd valuation
therefore transfers to \(n_j-s\); lock it on a subprogression using
the full matrix order modulo the next prime power.

Apply this three times on the **same nested actual return progression**
modulo \(M_B\), avoiding any prescribed finite support and all earlier
witnesses. The exact odd valuations for \(34,52,754\) are simultaneous,
and the hard-row restrictions hold on precisely those same indices.
No hard-shift success for the whole tower has been proved. These
arguments address the six selected shifts only. The residuals used
are strictly positive, with zero retaining its original success status.

## Replay

Run `python3 -I -O -B replay.py` using only the standard library.
At \(B=122\) the replay constructs the literal native modulus and
checks a full return with \(v_{479}(n_j-6)=1\) inside the first range,
while 211 is blocked even though it is not a factor of the modulus.
At \(B=100000\) it independently verifies every local full order and
constructs the actual modulus and exact order. The local tests and
the CRT avoid powering \(T\) at the huge global precision in this case.
The proofs above, rather than these finite checks, supply uniformity.
