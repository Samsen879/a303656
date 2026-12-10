# CORE-X156 — A jump survives reflected-block pairing

Take the growing CRT family from [CORE-X154 #3969](https://github.com/Samsen879/a303656/pull/3969) with the balanced P53 weight (\(k=0\)). Let \(P_n(t)\) and \(B_n(t)\) be the actual and unit-square comparison signed divisor prefixes with cutoff \(d\le t\). Write \(E_n(t)=(P_n(t)-B_n(t))/W\), with \(W\) the total weight.

Uniformly for \(s_-\in[30,30.5]\) and \(s_+\in[31.5,32]\), the following holds:
\[
E_n(s_+)-E_n(s_-)=-8/225+O(1/\log n),\qquad
E_n(n/s_-)-E_n(n/s_+)=-1/15+O(1/\log n).
\]
Both increments are negative with cutoffs in increasing order. The reflected sum \(E_n(s)+E_n(n/s)\) therefore increases by \(7/225+O(1/\log n)\) from the first interval to the second. Any constant approximating it on both intervals incurs uniform error at least \(7/450-o(1)\), even if the constant depends on the complete actual signed mass.

## Actual increments and early comparison

Only 31 is supported between the early cutoffs. The CRT family has \(n\equiv2\bmod31\). The 9- and 25-orbits have sizes 15 and 3. All three elements \(1,5,25\) of the 25-orbit have a translate \(2-y\) in the 9-orbit. The normalized actual hit mass is \(3/45+O(1/\log n)\): the two product weights are nonincreasing, bounded by one, and sum to half each coordinate length, while both lengths are \(\gg\log n\). In each coordinate the centered periodic sequence has partial sums bounded by its period times its supremum norm. Summation by parts in both coordinates gives the error. In the comparison there are 7 hits among \(15^2\) ordered unit-square pairs. The sign of 31 is negative. This gives the early discrepancy increment.

For the late actual increment, a divisor in \((n/s_+,n/s_-]\) corresponds to a complementary divisor in \([ms_-/n,ms_+/n)\), where \(m=n-9^i-25^j\). The residual is coprime to the fixed excluded primes and is \(5\bmod8\), so complementation preserves the filter and sign. If \(m\ge63n/64\), the lower complementary cutoff lies strictly between 29 and 31 and the upper lies strictly between 31 and 37. Thus 31 supplies the entire increment for each such cell it divides. Any other cell has \(9^i>n/128\) or \(25^j>n/128\). These cells occupy a bounded number of terminal coordinate levels with total weight \(O(W/\log n)\). Their complementary cutoffs are at most 32, so their contribution is \(O(W/\log n)\) irrespective of their total divisor counts. The normalized late actual increment is \(-1/15+O(1/\log n)\).

## Late signed comparison bound

Write \(B_n(t)/W=\sum_{d\le t}\chi_4(d)\rho_n(d)\), with \(\rho_n(d)\) the probability that two independent unit squares sum to \(n\) modulo \(d\), and zero for excluded moduli. This function is multiplicative by CRT. Every unit solution at an allowed \(p^a\) has exactly \(p\) lifts to \(p^{a+1}\) by the nonzero linear equation in the two lift digits. Hence \(f(d)=d\rho_n(d)\) satisfies \(f(p^a)=f(p)\) for \(a\ge1\), including at excluded primes. Write \(f=1*h\), so \(h\) is multiplicative, squarefree-supported and \(h(p)=f(p)-1\).

For \(p\nmid n\) allowed, the unrestricted affine count is \(p-\chi_p(-1)\). This follows from \(\sum_x\chi_p(x^2-n)=-1\) by counting \((x-y)(x+y)=n\), where \(\chi_p\) is the quadratic character. Removing zero coordinates costs at most four solutions. As a result \(|h(p)|\ll1/p\) for these primes. At allowed \(p\mid n\) the unit count is either zero or \(2(p-1)\), implying \(|h(p)|\ll1\). At the fixed excluded primes \(|h(p)|=1\).

Bounded character partial sums give \(\left|\sum_{u/k<j\le v/k}\chi_4(j)/j\right|\ll\min(1,k/u)\) for \(1\le u<v\). By convolution and \(\min(1,k/u)\le\sqrt{k/u}\),
\[
\left|\frac{B_n(v)-B_n(u)}{W}\right|\ll u^{-1/2}\prod_p(1+|h(p)|/\sqrt p).
\]
The nonexceptional factors have bounded product by convergence of \(\sum_p p^{-3/2}\). For \(r=\omega(n)\le\log n/\log2\), the sum of the reciprocal square roots of primes dividing \(n\) is at most \(\sum_{j=1}^r(j+1)^{-1/2}=O(\sqrt{\log n})\). The late increment is therefore \(O(n^{-1/2}\exp(O(\sqrt{\log n})))\), absorbed by the terminal-level error.

## Independent finite checks and scope

Intersecting distinct residue sets gives first coordinates \(1,8,28\) for the orbit and \(1,5,8,14,19,25,28\) for the unit squares. Direct enumeration over all \(30^2\) exponent pairs and separately over all \(30^2\) nonzero unit pairs gives 60 and 28 hits, respectively. These are independent ways to check the fractions above.

This rules out cancellation by a cutoff-independent offset on the two reflected blocks in a growing legal family. It establishes relative drift. The absolute sign of the late discrepancy and the global one-sided P53-CE estimate remain open. There is no A303656 settlement.
