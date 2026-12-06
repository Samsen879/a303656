**No finite set of ordinary inert-prime gates can cover the original coarse simultaneous-even escape family.** For any such finite set, one can construct a full arithmetic progression of native Pell addresses on which every tested valuation is even. The construction uses the direction of the clock dependencies. The actual \(619\)–\(73043\) overlap shows why multiplying the prime marginals would give the wrong answer.

### Finite-family proof

Keep the earlier exact-two escape \(n_e\) at fixed \(j_*\), and put \(D=199^2\,6367^2S\). Use the progression
\[
n=n_e+D_*t,\qquad D_*=109\cdot2399D,\qquad t\ge0 .
\]
It retains valuation two at \(199,6367\) and the literal fixed-\(w_1\) panel. The added factors freeze \(V\) at \(2399,4799\), where it is a unit. The other relevant inert divisors of \(D_*\) are already fixed even, as are the exceptional root primes \(23,31\). Every remaining new inert prime \(r\) is prime to \(D_*\), and any norm-one root of \(V\) there is simple.

For a finite set of these primes, let \(\ell_r=\operatorname{ord}_r(B^{D_*})\), \(B=\beta\), and \(M=\operatorname{lcm}_r\ell_r\). Fix the part of \(t\bmod M\) supported outside the selected primes. Since \(\ell_r\mid r-1\) or \(r+1\), every odd prime divisor of \(\ell_r\) is strictly smaller than \(r\). Process the selected primes in increasing order. When \(r\) is reached, its base label is already determined, while its own lifting digits remain free.

A nonroot gives valuation zero. At a simple root, the ordinary first lift gives one digit for divisibility by \(r^2\), and the next digit can be chosen to avoid divisibility by \(r^3\). Fix enough digits for all later clocks, then apply CRT. This produces actual addresses with valuations exactly zero or two. Later digits preserve every earlier choice.

The survival density within this progression is at least \(\prod_r1/(r+1)\), over the unprotected selected primes. Each current prime’s unfixed digits are uniform conditional on the earlier choices. Its conditional even fraction is either \(1\) or \(1/(r+1)\). For an **exact** density calculation, average over \(t\bmod M\) first. In each row, with \(a_r=v_r(M)\), the value modulo \(r^{a_r+1}\) is fixed. It either fixes the valuation outright or gives a geometric tail starting at \(a_r+1\). Only these remaining tails multiply by CRT. The base labels can be coupled.

### Genuine overlapping-clock control

Take \(r=619\), \(h=73043\), \(H=31D_*\), and \(K=59H\). The order of \(B\) modulo \(h\) is \(59\cdot619\), so the \(h\)-clock along the \(K\)-step is controlled by the \(619\)-digit. On
\[
n=n_a+Kk,\qquad n_a=n_e+14999H,
\]
the complete \(h\)-root class is \(k\equiv0\pmod{619}\). At \(k=0\), both valuations are one. Passing the \(619\) gate instead requires the first lift \(k\equiv567\pmod{619}\). Every address passing \(619\) therefore has \(V\) a unit at \(73043\).

The joint survival density on this subprogression is exactly \(1/620\). The \(73043\)-alone survival density is \(1-73043/(619\cdot73044)\), so multiplying the two marginals would undercount survival. At the actual address \(n=n_a+567K\), the valuations at \(199,6367,619,73043\) are respectively \(2,2,2,0\), and the literal fixed-\(w_1\) panel still passes. The isolated rational \(w_1\) question remains open.



Independent support check: the actual inert divisors of D_* are exactly 3, 7, 11, 199, 2399, 4799, and 6367. The step acts by a nonzero scalar on the original native eigenline at 31; homogeneity preserves its unit value. The earlier replay establishes the two unit claims at the exceptional roots.
