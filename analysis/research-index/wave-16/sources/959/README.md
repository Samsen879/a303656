# Exact Gaussian orientation-relation certificates for three native remainders

The finite divisor lists characterize the possibility of a relation only conditional on the three actual norms. The stated density is among formal marked parameters that pass the exclusion filter, not among norms or a finite native interval. No claim of a true norm triple or an ordinary-height witness is made.

The original six marks rule out an exact Gaussian midpoint with the **endpoint label \(H\) in the middle**. More generally, on an explicitly certified set of relative density \(14655805/16693248\) among marked shell parameters, **every actual triple of representations has no nonzero integer relation among its angles modulo \(\pi/4\)**. For this fixed label triple, all possible exceptions lie in two finite divisor lists.

These conclusions constrain representations if they exist. The two early remainders at shell \(\mu=32045\) remain **UNKNOWN**.

### Exact orientation certificate

Write the three normalized remainders as
\[
R_0=D\mu,\qquad R_1=D\mu+\delta_1,\qquad R_2=D\mu+\delta_2,
\qquad \delta_i=(H-h_i)/G .
\]
Here \(Q=103\cdot131\cdot151\), \(P=127Q\), \(D=16Q^2\), and \(G=72P^2\). If all three raw remainders are norms, the six physical marks force \(\mu\equiv4613\pmod{13716}\). The three inert zero marks force \(Q\) to divide both normalized endpoint coordinates, and the mark \(16\bmod64\) forces both to be divisible by \(4\). Conversely, every \(D\mu\) in the stated progression satisfies all six marks.

Raw and normalized Gaussian representations correspond by multiplication by \(6P(1+i)\). For the inverse, divisibility of the raw norm by \((6P)^2\) forces both coordinates to be divisible by \(6P\), using the inert-prime norm test and the square test modulo \(4\). The remaining norm is even, so division by \(1+i\) is integral. This common multiplication preserves every angle relation modulo \(\pi/4\).

For a fixed integer vector \(e=(e_0,e_1,e_2)\), there exist Gaussian integers \(z_i\) of norms \(R_i>0\) with
\[
\sum_i e_i\arg z_i\equiv0\pmod{\pi/4}
\]
**if and only if** both of the following hold:

- Every inert prime has even valuation in each \(R_i\).
- For every split prime \(p\), putting \(v_i=v_p(R_i)\), one can choose
  \[
  d_i\in\{-v_i,-v_i+2,\ldots,v_i\},\qquad \sum_i e_i d_i=0 .
  \]

To see this, fix a Gaussian prime above each split prime \(p\). In \(z_i/\overline{z_i}\), its valuation is the difference between the two conjugate allocations, exactly one of the listed \(d_i\). Different split primes can be allocated independently. When all the weighted differences vanish, the product of the ratios is a Gaussian unit, which gives the asserted angle relation. The inert primes and the prime over \(2\) have no allocation choice.

### What the original marks imply

Modular powering on the original exponents gives
\[
(R_0,R_1,R_2)\equiv(16,20,9)\pmod{64},
\qquad
(R_0,R_1,R_2)\equiv(2,2,2)\pmod3.
\]
Suppose a nonzero relation holds. Dividing its coefficient vector by its gcd preserves the relation modulo \(\pi/4\). Indeed, if a power of the product of the resulting Gaussian ratios is a unit, all Gaussian prime valuations of that product are already zero. For this primitive vector \(e\), the rational Gaussian number \(\prod_i z_i^{e_i}\) lies on an axis or a diagonal. All three \(v_2(R_i)\) are even, so its norm has even \(2\)-valuation. A rational Gaussian number on a diagonal has norm \(2a^2\) with \(a\in\mathbb Q^\times\), which has odd \(2\)-valuation. The product therefore lies on an axis and \(\prod_i R_i^{e_i}\) is a rational square.

Reduction modulo \(3\) forces an even number of odd coefficients. Primitivity leaves exactly two. The corresponding pair product must be a square. The odd parts of \(R_1,R_2\) are \(5,1\bmod8\), so \(R_1R_2\) cannot be square. In particular, the midpoint relation \((-2,1,1)\) is impossible at every marked target.

Conversely, if all three remainders are norms and \(R_0R_i\) is square, the two remainders share a squarefree part \(b\), which is a Gaussian norm. Multiplying one Gaussian representative of \(b\) by the two integer square factors’ roots produces an aligned pair. Thus **some choice of the three representations admits a nonzero angle relation exactly when \(R_0R_1\) or \(R_0R_2\) is square**, conditional on all three being norms.

This gives two finite lists containing every possible dependent target. For \(i=1,2\), list factorizations
\[
\delta_i=buv,\qquad b\ \text{squarefree},\qquad 0<u<v,\qquad u\equiv v\pmod2.
\]
Retain \(R_0=b((v-u)/2)^2\) only if it satisfies the marks and \(R_0/D\) is integral. The list is exact for the pair-square test because \(u,v\) are the difference and sum of the two positive square roots after removing \(b\). The native \(\delta_i\) were not factored.

### A large certified set without factoring the differences

For \(p=103,131,151\), the early remainders are units and their Legendre characters, in that order, are
\[
\chi(R_1)=(-,-,-),\qquad \chi(R_2)=(-,+,+).
\]
The pair \(R_0R_1\) can be square only if \(\mu\equiv5\bmod8\), and \(R_0R_2\) only if \(\mu\equiv1\bmod8\). In either case, at each of the three primes, \(\mu\) must have even valuation and its unit part must have the corresponding early remainder’s character. This uses \(R_0=(4Q)^2\mu\) and works at every valuation depth.

For one specified unit character at \(p\), the natural density of the even-valuation condition is
\[
\sum_{j\ge0}\frac{p-1}{2p^{2j+1}}=\frac{p}{2(p+1)}.
\]
The marked progression has step \(13716=4\cdot27\cdot127\), coprime to these three primes. CRT gives the product of the three densities at every finite cutoff, and the omitted valuation tails tend to zero. The two mod-\(8\) cases occur equally often. The relative density on which this test excludes **both** possible square pairs is therefore
\[
1-\frac{103\cdot131\cdot151}{8\cdot104\cdot132\cdot152}
=\frac{14655805}{16693248}.
\]
This is a density of parameters certified by the orientation test. It gives no density of true norm triples, including in the ordinary-height interval.

At \(\mu=32045=2^2+179^2\), the character at \(131\) vetoes the only pair left by the mod-\(8\) test. The native control \(\mu=762367325=2^2+27611^2\) has the same six marks and passes the three character gates for \(R_0R_1\); the gates alone give no square-pair certificate there. For an actual positive and negative orientation comparison with the same smaller \(3,5\) labels, the replay checks three true norms at each of \(n=139,151\).

