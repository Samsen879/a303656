# The maximal order of the ordinary A303656 witness count

Let \(a(N)\) count the literal quadruples \((u,v,c,d)\) with \(0\le u\le v\), \(c,d\ge0\), and \(u^2+v^2+3^c+5^d=N\). Then
\[
\boxed{\displaystyle
\limsup_{N\to\infty}
\frac{\log\max(1,a(N))\,\log\log N}{\log N}=\log 2.}
\]
All logarithms are natural. An explicit family attaining the leading constant is
\[
N_r=28+\prod_{j=1}^r p_j,
\]
where the \(p_j\) run through the primes \(1\bmod4\) in increasing order. The construction has exactly \(2^r\) witnesses at two designated exponent labels, and \(\log N_r=r\log r+O(r\log\log r)\). These inputs are \(1\bmod4\), which separates them from the even cyclotomic inputs and from the \(5^m+2\) inputs. [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

## Exact witnesses on the selected shifts

The two distinct ordered labels \((c,d)=(3,0),(1,2)\) both give numerical shift \(28\). Write \(P_r=\prod_{j=1}^r p_j\). The residual is \(P_r\) in each case.

The Gaussian integers are Euclidean for the norm by rounding the real and imaginary coordinates of a quotient. For odd \(p\equiv3\bmod4\), divisibility of a sum of two squares by \(p\) forces divisibility of both coordinates, since \(-1\) is a nonsquare. Thus no Gaussian integer has norm \(p\); a proper factorization of the rational prime \(p\) would require a factor of norm \(p\), so \(p\) remains Gaussian prime. For \(p\equiv1\bmod4\), pairing inverse residues gives \((p-1)!\equiv-1\pmod p\), and pairing the two halves gives a square root of \(-1\) modulo \(p\). Then \(p\) divides \((x+i)(x-i)\) but divides neither factor in the Gaussian integers. Unique factorization splits \(p\) into two conjugate Gaussian primes of norm \(p\). They are nonassociate, since association to a conjugate would give a zero coordinate or equal absolute coordinates, neither possible at odd prime norm. Finally \(2\) is a unit times \((1+i)^2\). This accounts for all Gaussian primes because each divides its rational norm.

Consequently each Gaussian integer of norm \(P_r\), up to a unit, is obtained by choosing one orientation at each of the \(r\) split primes. There are \(2^r\) choices. Conjugation exchanges both orientations at every prime and has no fixed choice for \(r\ge1\), leaving exactly \(2^{r-1}\) canonical square pairs. The action of units and conjugation permits taking absolute values and sorting to recover the unique pair \(0\le u\le v\). Each of those pairs gives a distinct witness at each of the two ordered exponent labels. Thus \(a(N_r)\ge2^r\), and the contribution of the two labels is exactly \(2^r\). The explicit generator fixes the Gaussian orientation at \(p_1\), varies each remaining orientation, and then appends both shifts.

## Effective height bound from Gaussian lattice counting

A bound for \(p_r\) can be obtained without a prime number theorem. Let \(A(x)\) count nonzero Gaussian associate classes of norm at most \(x\). Let \(\kappa=\pi/4\). Counting lattice points by their unit squares in the disk gives, for every real \(x\ge1\),
\[
|A(x)-\kappa x|\le3\sqrt x.
\]
Indeed the union of squares centered at lattice points in the disk of radius \(R=\sqrt{x}\) lies between disks of radii \(R-1\) and \(R+1\), since each point of a unit square is within one of its center. Use the two areas, remove the zero point, and divide by the four units.

On nonzero Gaussian associate classes \(w\), define \(\Lambda_G(w)=\log N(\varpi)\) if \(w\) is a positive power of a Gaussian prime class \(\varpi\), and zero otherwise. Here \(N(w)\) denotes the Gaussian norm. Unique factorization gives the exact convolution
\[
S(x):=\sum_{N(z)\le x}\log N(z)
 =\sum_{N(w)\le x}\Lambda_G(w)A(x/N(w)).
\]
This is the identity \(\log N(z)=\sum_{w\mid z}\Lambda_G(w)\) summed over classes. The verifier independently checks exponentiated versions of the convolution using integer products and lattice counts.

Write \(\psi(x)=\sum_{p^j\le x}\log p\) for rational prime powers and \(\Psi_G(x)=\sum_{N(w)\le x}\Lambda_G(w)\). The classifications above give \(\Psi_G(x)\le2\psi(x)\). For an integer \(n\ge1\), each \(p^j\in(n,2n]\) contributes a factor \(p\) to \(\binom{2n}{n}\) by its floor-difference formula, whose terms are all nonnegative. Thus
\[
\psi(2n)-\psi(n)\le2n\log 2.
\]
Summing along powers of two and moving up to the next dyadic endpoint gives \(\psi(x)\le4x\log2<3x\), and therefore \(\Psi_G(x)<6x\). Partial summation now yields
\[
\sum_{N(w)\le x}\frac{\Lambda_G(w)}{\sqrt{N(w)}}
 \le6\sqrt{x}+3\int_1^x t^{-1/2}\,dt
 \le12\sqrt{x}.
\]

On the left of the convolution, partial summation with the lattice bound gives
\[
|S(x)-\kappa x\log x|
 \le\kappa(x-1)+3\sqrt{x}\log x+6(\sqrt{x}-1)\le10x,
\]
using \(\log x\le\sqrt x\) for \(x\ge1\). On the right, replacing \(A(x/N(w))\) by \(\kappa x/N(w)\) has error at most \(36x\) by the last prime-power bound. Since \(\kappa>3/4\),
\[
\left|\sum_{N(w)\le x}\frac{\Lambda_G(w)}{N(w)}-\log x\right|<62.
\]
The first powers of split primes contribute \(2\sum_{p\le x,\ p\equiv1(4)}(\log p)/p\). All other contributions have total at most
\[
\log2+4\sum_{n\ge2}\frac{\log n}{n^2}<6.
\]
Indeed the higher split powers contribute at most \(4\log p/p^2\) per split prime and the inert series at most \(3\log p/p^2\) per inert prime. The factor at \(2\) contributes at most \(\log2\). The displayed series is less than \(5/4\) by comparing its decreasing terms with the integral from \(2\) plus the first term. We obtain the uniform estimate
\[
\left|
\sum_{\substack{p\le x\\p\equiv1\ (4)}}\frac{\log p}{p}
-\tfrac12\log x
\right|\le35.
\]

Take the explicit constant \(A_0=e^{144}\). If \(x\ge A_0\), subtract the estimates at \(x\) and \(x/A_0\). The split primes in \((x/A_0,x]\) have total weight at least \(72-70=2\), in particular at least one. Each contributes at most \(A_0\log x/x\). It follows that the number of split primes up to \(x\) is at least \(x/(A_0\log x)\). For \(x=2A_0r\log(2A_0r)\) one has \(\log x\le2\log(2A_0r)\), so
\[
p_r\le2A_0r\log(2A_0r)\qquad(r\ge1).
\]
Using \(p_j\ge j\) for the lower bound and \(p_j\le p_r\) for the upper bound gives
\[
r\log r-r+1\ \le\ \log N_r\
 \le r\log\!\big(2A_0r\log(2A_0r)\big)+\log29.
\]
The lower estimate follows from \(\log(r!)\ge\int_1^r\log t\,dt\), and the upper uses \(P_r+28\le29P_r\). In particular the family has the asserted height estimate along every \(r\), and its selected witnesses give normalized lower limit at least \(\log2\).

## Matching upper bound over every original label

For every input \(N\), there are at most
\[
(1+\lfloor\log N/\log3\rfloor)(1+\lfloor\log N/\log5\rfloor)
\]
possible exponent pairs. A residual of zero contributes the single square pair \((0,0)\). At a positive residual \(t\le N\), the number of canonical pairs is at most \(\tau(t)\), the rational divisor count. In Gaussian factorization a split prime exponent \(e\) gives at most \(e+1\) allocations up to units. Each inert prime and the ramified prime give at most one possibility, and the canonical-pair count only decreases when conjugation is imposed.

Here is a uniform elementary bound on \(\tau(t)\). Put \(T=\log N\) and \(B=\log T\). For sufficiently large \(N\), split the primes at \(y=T/B^3\ge2\). There are at most \(y\) small primes, and each contributes \(\log(e+1)\le\log(1+T/\log2)=O(B)\) to \(\log\tau(t)\). Their total is \(O(T/B^2)\). For \(p>y\) use \(e+1\le2^e\) and \(\sum e\log p\le T\). Their total contribution is at most
\[
(\log2)\sum_{p>y}e\le\frac{(\log2)T}{B-3\log B}.
\]
This proves \(\log\tau(t)\le(\log2+o(1))T/B\) uniformly in \(1\le t\le N\). The number of shift labels adds only \(O(B)\) to the logarithmic bound, and the zero residual fits the same bound. Hence
\[
\log\max(1,a(N))\le(\log2+o(1))\frac{\log N}{\log\log N}.
\]
The selected-shift witnesses on \(N_r\) attain the leading constant and prove the stated maximal order. In fact the normalized ratio converges to \(\log2\) along this family. The result concerns maximal order over ordinary inputs. It makes no assertion about zero counts or typical inputs.

## Exact controls

The verifier constructs square pairs by Gaussian multiplication and compares the complete selected-shift witness sets against a direct enumeration of every original quadruple at four small inputs.

| \(r\) | \(N_r\) | Two selected shifts | Total witnesses |
|---:|---:|---:|---:|
| 1 | 33 | 2 | 6 |
| 2 | 93 | 4 | 9 |
| 3 | 1133 | 8 | 22 |
| 4 | 32073 | 16 | 59 |

At \(N=33\), for example, \((0,5,1,1)\) is an additional witness outside the two selected labels. At \(r=12\) the verifier constructs all 4096 selected witnesses, checks the original equality for each, and checks distinctness. The Gaussian convolution and central-binomial divisibility checks are exact integer arithmetic. The limiting claims follow from the proofs above.

## Local replay

Use Python 3.8 or later from the extracted directory.

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --r 4
    sha256sum -c SHA256SUMS

The optional argument gives the constructed input and the exact number at the two labels. The finite code uses elementary primality and square-pair checks.
