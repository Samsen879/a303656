# Intrinsic divisor support and a dense shallow counterfamily

The actual fixed trace is that of tag 1694572635 in the prior
\(D=13\) bridge. Keep \(R>0,L<0\), \(t=gk\),
\(g=3^{22610}\), \(N_0=S/g=(3^{69768}+1)/2\).
A literal native point requires \(k\mid N_0\) and \(d=N_0/k\).
Write \(\sigma=26(U-B)\) and the numerator radicands
\[
 F(k)=\sigma k^2-(gk^2-13N_0)^2,\qquad
 G(k)=F(k)+52Ak^2 .
\]
For a true divisor these are \((kL)^2,(kM)^2\).

## A divisor-order gate coupled to the shallow square

For a prime \(p\mid N_0\), the order of 3 modulo \(p\)
has 2-adic valuation exactly 4, since \(3^{69768}=-1\)
and \(v_2(69768)=3\). Thus \(16\mid p-1\), and 3 is
a nonsquare exactly when \(v_2(p-1)=4\).
Since \(p=1\bmod4\), quadratic reciprocity gives
\((3/p)=(p/3)\). Every such prime, and hence every
positive divisor of \(N_0\), is 1 or 17 mod 96.
Here \(17^2=1\bmod96\). The old literal odd wheel
counter \(K\) is 73 mod 96 and is therefore rejected.

Let \(C_i=(3^{8\cdot17\cdot19\cdot3^i}+1)/2\) for
\(i=0,1,2,3\), so \(C_3=N_0\). At each step the new
factor is \(X^2-X+1\), where \(X=3^{8\cdot17\cdot19\cdot3^{i-1}}\).
Its gcd with \(X+1\) divides 3, and 3 divides neither.
The four layers are thus pairwise coprime. A prime of
a new layer has order exactly 6 for \(X\) and therefore
has 3-adic valuation \(i\) in the order of 3 itself.
For the top layer \(D_3=C_3/C_2\), the prime must also
be 1 mod 27, so the previous order gate makes it 1 mod 864.

Every actual divisor splits as \(k=k_{\rm lo}k_{\rm hi}\),
with \(k_{\rm lo}\mid C_2\) and \(k_{\rm hi}\mid D_3\).
If \(l\) denotes the exact lower integer endpoint of the
real bridge, \(k_{\rm hi}\ge\lceil l/C_2\rceil\), a 516-bit
threshold. This excludes the entire family using only
the lower order layers. At depth \(r=1\) the paired
3-adic square condition is exactly \(F=9\bmod27\), since
both terms then have valuation 2 with unit part 1.
There are two residues here, \(k=8,19\bmod27\), and every
higher 3-adic lift stays permitted. They transfer to the
actual \(k_{\rm lo}\), since \(k_{\rm hi}=1\bmod864\).
The residue 19 combined with the order gate requires
\(k_{\rm lo}=289\bmod864\). Its least possible value
289 is realized by the literal low divisor \(17^2\).

## Literal compensated support in the bridge

Put \(u=17^2\), \(D_B=\gcd(d_{\rm old},D_3)\) using the
actual receiving seven-row axis, \(D=uD_B\), and \(N_*=N_0/D\).
The verifier checks that \(v_{17}(N_0)=2\), \(D_B\) has 7,760 bits,
\(D_B\ge\lceil l/C_2\rceil\), and \(\gcd(D,N_*)=1\).
For \(k=Dj\), choose the following exact congruences:
* \(k=19\bmod27,\ k=1\bmod32\), and the odd control's
  residues modulo 13 and the four old odd wheel primes.
* On \(D_B\), choose \(d=N_*/j=-t_{\rm old}/13\bmod D_B\).
  Then \(t=0\bmod D_B\) and \(R=R_{\rm old}\bmod D_B\).
  The old lower and upper roots are units at every prime
  of \(D_B\), as certified by one gcd. Both lift at every prime
  of this entire block.
* At 17 take \(d=2\bmod17\). With \(17^2\mid t\), both
  radicands are nonzero squares mod 17. Their roots lift.

These are unit CRT conditions on \(j\), giving a progression
\(j=j_0+Mn\) with \(\gcd(M,N_*)=1\), on the literal
integer bridge interval. Each address has exact local
native axes at 2, 3, 13, 17 and the primes of \(D_B\).
At 3 both square roots have valuation 1 with unit square
parts, and the original sum and difference formulas give
depth exactly 1. At 2 the fixed low reads
\(N_0=17\bmod32,\ g=9\bmod32,\ k=1\bmod32\) give
\(R=12\bmod32\). The 64-head gives both radicands 4 mod 32,
so dividing by 4 gives square units at 2. Even readings
make the original Gaussian and axis inverses integral
there. At 13 choose the lower root with the original
orientation, and the upper with the same residue.
They lift as units and preserve integral native axes.
The four original odd wheel tests still hold.

For \(\gcd(j,N_*)=1\), the literal support is
\(\gcd(k,C_2)=289\), \(\gcd(k,D_3)=D_B\),
\(\gcd(k,N_0)=D<k\). These actual addresses meet the
top-layer size gate and the low-divisor residue, yet fail
literal divisibility. The checker supplies one exact
interior address and its nonzero remainder.

## How many remain under address refinement

The progression has \(W\) integer parameters inside
the exact real bridge, a 21,805-bit cardinality.
For the distinct primes of \(N_*\), in increasing order,
\(p_i\ge16i+1\). Compute the largest \(\Omega\) such that
\(\prod_{i=1}^{\Omega}(16i+1)\le N_*\).
Here \(\Omega=6730\), and the exact product of
\(16i/(16i+1)\) through \(\Omega\) exceeds \(1/2\).
Inclusion-exclusion along the progression, prime to
\(N_*\), bounds the coprime count below by
\(\lfloor W/2\rfloor-2^\Omega\). Each squarefree divisor
contributes its expected count with error less than 1.
This lower bound has 21,804 bits.

The step for \(k\) has 3-adic valuation exactly 3,
so raising 3-adic precision by \(e\) splits the same
locally permitted family into exactly \(3^e\) address
classes. The first \(e\) making each class's raw count
at most \(2^{7627}+1\) is 8946. Every one of those
\(3^{8946}\) addresses still contains at least
\(\lfloor\lfloor W/3^{8946}\rfloor/2\rfloor-2^\Omega\)
false positives with exact support \(D\), a 7,625-bit lower
bound per address. The same rounding proof applies after
the split since 3 is prime to \(N_*\).
This is an obstruction to compression by these named
local native equations and fixed support gates. It does
not assert impossibility of other exact global methods.
No new global point is supplied, and the literal shallow
divisor problem remains open.
