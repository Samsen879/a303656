# Audit both sixth physical rows in the exact frozen-axis D=1 menus

**Neither missing row gives a sixth row in the tested \(D=1\) families.** Both options have genuine local lifts. The obstruction is retaining the five existing rows on the same actual divisor allocation.

The \(5301533\) branch did produce three ordinary-height integer targets with both large rows \(956353,5301533\), both heads, both original Gaussian norm certificates, and all 42 inert checks. Their **complete** profiles were \(\{956353,5301533\}\), \(\{956353,5301533\}\), and \(\{29,956353,5301533\}\). They are useful controls for the large-row join.

### Exact scopes and results

| Family | Result |
|---|---|
| Fix each of the four certified minus divisors. Vary all 21 refined plus factors and the entire \(3\)-phase \(0\le k\le22610\). | Of 606,168 height-projected plus records, the only records retaining the five rows even modulo the primes are the original \(d\) and \(S/d\) for each target. These give the same \(U\). |
| Fix either of the two certified plus divisors. Vary all 48 active minus factors and place each of \(956353,5301533\) independently on either side of the minus split. | The \(956353,5501\) join returned 2,489 projected pairs. None retained all five old rows at prime level. |
| Same minus family, targeting \(5301533\). | The \(956353,5301533\) join returned exactly three projected pairs. All three have exact ordinary height and pass both physical large rows, but each loses old rows. |

The last two searches share one sorted half-menu per missing prime. Changing the fixed plus divisor or large-prime allocation changes the CRT query and height interval, while the half-menu residues remain the same. The result covers the stated frozen-axis families. Simultaneously changing both axes outside those families remains open. The earlier \(D=13\) witness and fixed \(\Xi\) are separate.

### Why the two lift options differ

For fixed plus contribution \(T=d^2+(S/d)^2\), write \(a=Kz,\ s=A/a\), and put \(w=z^2\). An anchor row requires
\[
K^2w^2-(2\sigma-T)w+(A/K)^2=0\pmod p,\qquad \sigma\in\{-1,1\},
\]
with \(w\) a nonzero square. At \(5501\), \(A\) is a unit, so this is a genuine quadratic in \(w\). At \(5301533\), \(v_p(A)=1\). Exactly one minus factor is a unit, and the row equation reduces to its squared value being \(2\sigma-T\). On the two certified plus divisors, \(5501\) admits just one sign per shelf and \(5301533\) admits both.

At the physical lift, write \(U=\sigma+pb\). The forbidden values of \(2\sigma b\bmod p\), computed from the original labels, are:

| \(p\) | Hit labels, one-based | Forbidden values |
|---:|---|---|
| 5501 | 4, 5, 6, 7 | 3058, 2888, 5083, 2398 |
| 5301533 | 1, 2, 4, 7 | 3404344, 4293179, 2544938, 76778 |

In particular, the large-row obstruction is joint. The three literal controls below pass this physical lift, and all three pass the inert screen.

| Chamber | Minus addresses | \(U\bmod2^{32}\) | Complete profile |
|---:|---:|---:|---|
| 4 | 8864762, 4286858 | 3856145243 | 956353, 5301533 |
| 1 | 9240582, 9921798 | 3453682843 | 956353, 5301533 |
| 5 | 12651520, 5927212 | 2542542235 | 29, 956353, 5301533 |


### Replay

Build `g++ -O3 -std=c++17 batch.cpp -o batch` then run `python3 -I -B six.py`, `python3 -I -B six.py 5501` and `python3 -I -B six.py 5301533`. Both input sources and the exact replay receipts are included. Three exact C++/Python root replay runs scan the scoped frozen-axis families. Neither 5501 nor 5301533 gives the sixth row within those menus. Three real large-row controls keep both original norm coordinates, both heads and all 42 inert guards, but lose old rows. The joint move of both axes remains open.
