# Visible periods force outside prime-square obstructions on small menus

**There is a fixed zero floor for any selection of at most three rectangular exponent classes per visible address**, even on a growing-depth panel that the two-axis restoration theorem covers everywhere. The obstruction comes from the visible orders forcing three omitted prime-square reads to be constant. It concerns the selected classes and true two-square hits. The full live label band can escape it.

### Omitted primes forced by visible periods

Use the slice-179 chart with \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\), after the five-prime restoration at \(379,271,1567,163,811\). Add the visible primes \(431,827,2287\), and leave \(43,59,127\) outside the physical panel. The exact reduced orders are

| Visible \(p\) | Omitted \(q\) | Orders of \(3^L,5^L\bmod p\) | Orders of \(3^L,5^L\bmod q^2\) |
|---:|---:|---:|---:|
| 431 | 43 | \(43,43\) | \(43,43\) |
| 827 | 59 | \(59,59\) | \(59,59\) |
| 2287 | 127 | \(127,127\) | \(127,127\) |

Append a \(q\times q\) lift for each visible row. The three new radices are coprime to one another and to the preceding radix \(9\). Each row removes at most one matching in its new grid. Thus every visible target address still has a unit survivor, at arbitrary chosen physical depths. Once a survivor is found, refining its exponent class freezes the visible prime-power reads.

Now take **any nonempty Cartesian exponent class** on which the shift is constant modulo one of these visible primes \(p\). Holding \(y\) fixed and varying \(x\) shows that every \(x\)-difference is a multiple of \(q\). Holding \(x\) fixed gives the same result for \(y\). Hence the shift is constant modulo the corresponding omitted \(q^2\). This conclusion follows from constancy of the sum on the rectangle, even if the selection rule never explicitly calculates either axis period.

Let \(Q\) be the physical modulus of the visible panel, including the original address. In each address modulo \(Q\), allow the selection rule to choose up to three such rectangular classes. Its choice may depend arbitrarily on that address. Assign a different omitted prime \(q\) to each selected class. If that class has shift \(s_q\bmod q^2\), impose
\[
n\equiv s_q+jq\pmod{q^2},\qquad 1\le j<q.
\]
All its remainders then have \(v_q=1\), excluding true normhood. CRT counts these simultaneous events **in the same physical address**. Uniformly over the selection rule, the zero fraction in every visible cell and window of length \(Y\) is at least
\[
\frac{42}{1849}\frac{58}{3481}\frac{126}{16129}
  - O\!\left(\frac{Q\,43^2\,59^2\,127^2}{Y}\right).
\]
The constant term is about \(2.95665\) ppm. If fewer classes are selected, the lower bound only increases. For a single selected class one can use \(43\) alone and get \(42/1849-o(1)\). This is a lower bound for zero hits **among the selected labels**, with no inference about the terminal event for all labels.

### A second obstruction at logarithmic physical modulus

For both bases \(b=3,5\), the replay gives \(v_{431}(b^{43L}-1)=1\). Therefore
\[
\operatorname{ord}_{431^e}(b^L)=43\cdot431^{e-1}.
\]
Choose \(e=\lfloor\log_{431}(\log X)\rfloor+2\) at \(431\), with all other visible depths fixed. The physical modulus is \(Q=O(\log X)\), so the zero-floor error tends to zero in the near-linear windows. But each rectangular class freezing the \(431^e\) shift now contains **at most one label** in the below-\(\sqrt X\) exponent band: on either axis its spacing exceeds the entire index interval. A bounded menu therefore cannot satisfy a uniform \(\gg(\log X)^{3/2}\) occupancy conclusion even pointwise. The finite-panel transport theorem needs more than uniform local coverage.

### How the larger chart escapes this obstruction

There is a local repair if the omitted prime is read before choosing the rectangle. On its \(q\times q\) lift the shift modulo \(q^2\) has the form \(s_0+q(Ax+By)\), with \(A,B\ne0\bmod q\). If \(n\equiv s_0\bmod q\), matching the next digit restricts \((x,y)\) to a line of slope \(\gamma=-A/B\). Along this line the visible \(p\)-read has the form \(u\lambda^x+v(\omega^\gamma)^x\) with \(u,v\ne0\). In all three native pairs, \(\lambda\) and \(\omega^\gamma\) are distinct nontrivial characters of the cyclic group of order \(q\). The sum is nonconstant: multiplying by \(\lambda^{-x}\) and summing over \(x\) would give \(qu=0\bmod p\) if it were constant. Thus some point on the line passes the visible unit test. An extra \(q\)-digit can then ensure \(v_q=2\) while preserving that unit read. This repair explains why the bounded-menu obstruction does not extend to the whole chart. It gives local compatibility, with no residual covariance estimate.

Run `python3 -I -B verify.py` for all literal prime-order congruences, nonconstant-character checks, the exact positive norm control and the exact rational zero floor.

The two-axis restoration input is #2076. The floor applies to at most three selected rectangular classes, not to all actual labels. The depth obstruction is a uniformity warning for fixed-cell occupancy, not a bound on the global exception rate.