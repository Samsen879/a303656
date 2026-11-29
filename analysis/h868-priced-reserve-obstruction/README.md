# A three-reserve threshold via priced dominance and exact union bounds

At \(H=868=3^5+5^4\), **two reserve primes are insufficient at any modulus, while three suffice**. Both head rows, at 2 and 3, may vary or be omitted. With at most three inert reserve primes \(p\ge7\), the exact minimum modulus is **\(22{,}191{,}345{,}792\)**. A certificate attaining it holds at
\[
8{,}024{,}723{,}518=868+10017^2+89019^2.
\]
It rejects all 32 distinct earlier shifts.

### Reusable pruning rule

A head state is \((D,m)\), where \(D\) is the set of shifts still uncovered after the head rows and \(m\) is their modulus product.

- **For feasibility**, discard a head state if another leaves a proper subset of \(D\). The same reserve rows finish the smaller set.
- **For minimum modulus**, the replacement head must also cost at most \(m\). Keeping this price condition preserves the lower bound. The head primes and reserve primes are disjoint, so the replacement introduces no prime conflict.
- **For a modulus budget \(M\)**, let \(c_p(D)=\max_a|\{h\in D:h\equiv a\bmod p\}|\). A proposed set \(Q\) of distinct reserve primes must satisfy
  \[
  m\prod_{p\in Q}p^2\le M,\qquad \sum_{p\in Q}c_p(D)\ge |D|.
  \]
  The first inequality charges the actual prime set. The second follows because an inert row rejects shifts in only one class modulo its prime. An exact union test on the surviving triples then handles overlap. One can tighten the same rule by using the largest *physical* rejection mask available at \(p\) up to modulus \(\lfloor M/(m\prod_{q\in Q\setminus\{p\}}q^2)\rfloor\). The result here uses the cheaper geometric version.

For a native example of why the budget matters, the head \(24\bmod32,\ 2\bmod9\) costs 288 and leaves \(\{4,6,52,126,244,628\}\). Three primes can supply capacity six, but the cheapest such triple is \(7,23,59\), with total cost \(288(7\cdot23\cdot59)^2=25{,}986{,}528{,}288\), above the optimum. Capacity also permits false positives: the head of cost 5,184 leaving \(\{2,6,126,134,626,706,734\}\) has capacities \(3,3,2\) at \(7,11,19\), yet no choices of their classes cover the set.

### Exact finite proof

The complete head catalogue gives 725 distinct residual sets and only 26 inclusion minima. Of these, 25 contain a triple of shifts whose pair differences have no allowed prime divisor. Such a triple needs three separate rows. The remaining residual is \(\{26,86,634,854\}\). The shift 86 cannot share a reserve row with any of the others. The other three cannot share one row because \(\gcd(634-26,854-26)=4\). This excludes two reserve primes before considering prices or higher digits.

For the price proof, any three-prime completion costs at least \((7\cdot11\cdot19)^2\) beyond the head. At the proposed optimum that restricts head cost to 10,368. There are 573 residual states in that price range, reduced to 245 by priced dominance. The counts below are for head–triple combinations across those states.

| Budget | Affordable triples | Pass capacity | Cover by residue classes |
|---|---:|---:|---:|
| At most \(22{,}191{,}345{,}792\) | 8,879 | 16 | 2 |
| Strictly below it | 8,863 | 13 | 0 |

At equality, the rows \(62\bmod128,\ 58\bmod81,\ 35\bmod49,\ 9\bmod121,\ 7\bmod361\) all hold at the stated witness. They preserve the endpoint and reject every earlier shift. The optimized quantity is the **certificate modulus**. The displayed integer is an attained witness.

For completeness, the head enumeration uses the full-depth bounds. Let \(L_p\) be the maximum pair valuation among the earlier shifts and endpoint together. At 2, only \(a=h+3\cdot2^{e-2}\bmod2^e\) can add a rejection at depth \(e\). Stop at \(E=L_2+4\). A deeper row leaves at most one unresolved element \(z\) after projection. If it must be rejected, \(z+3\cdot2^{E-2}\) does so while preserving the other elements’ two unit bits. At 3, only even depths add rejections, and it suffices to test all three digits above each occupied parent prefix. Stop at the first even \(E\) with \(E-1>L_3\). A deeper rejection of the lone unresolved shift \(z\) is reproduced by \(z+3^{E-1}\). Lifts adding no rejection have a cheaper projection. The resulting head cutoffs are 12 and 8, and the replay checks every residue through both cutoffs.

The reserve palette retains the allowed prime factors of all differences among the shifts and endpoint, plus the first three other allowed primes. A prime outside the difference factors covers at most one shift, so any such primes can be replaced by cheaper ones from that list for the geometric lower bound. The replay builds the resulting 36-prime palette from scratch.

Run `python3 verify.py`. The lower bound uses all possible head masks and a necessary geometric reserve test; the attained upper bound uses actual legal physical rows at full depths.
