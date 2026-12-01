The full Kummer words force **four additional denominator primes** on the original degree-seven binomial chart. For a reduced \(k=a/b\) realizing the designated class, the exact condition at the eight primes tested is
\[
\begin{aligned}
29\cdot37\cdot41\cdot53\cdot61\cdot89&\mid b,\\
73\mid b\quad&\text{or}\quad a\equiv b\pmod{73},\\
97\mid b\quad&\text{or}\quad a\equiv48b\pmod{97}.
\end{aligned}
\]
The forced divisor is \(12{,}658{,}413{,}841\). In particular, **the entire integral-\(k\) branch is excluded** for this chart. At the two surviving unit residues, the full word and the ordinate both lift over the entire residue disk. Thus the eight-place panel still has simultaneous rational parameters. It leaves the global \(T\) and the original \(C\) **UNKNOWN**.

### Full-word calculation

Keep the original \(F(d)=G(t+d)J(d)\), \(H(X)=(t-X)G(X)J(X-t)\), and put \(A_0=-F(0)\). In the odd model \(z=A_0/(X-t)\), the target at these split places is the Kummer word of \(z\). The support polynomial of \(X^7=k\) transforms to
\[
(tz+A_0)^7-kz^7.
\]
Take its monic part after reduction. If its degree drops, the missing point is at the odd model’s infinity and contributes zero to the divisor class. If \(k\equiv0\), the support reduces to seven copies of one point, so its word is that of one copy. These rules cover those exceptional residues alongside all ordinary ones.

For a monic branch factor \(q\) of the odd model \(h\), remove \(q\) from the support polynomial before evaluating its unit characters. Add the branch-divisor word separately. Its coordinate at another branch factor is the character of \(q\); at \(q\) itself it is the character of \(h/q\), since the derivative formula supplies a square factor \(q'^2\). All eight primes are \(1\bmod4\), so the sign convention for these evaluations has no effect.

| Prime | Integral residues passing the ordinate residue test | Residues matching the full target word as well |
|---:|---:|---|
| 29 | 14 | none |
| 37 | 5 | none |
| 41 | 8 | none |
| 53 | 7 | none |
| 61 | 16 | none |
| 73 | 13 | \(1\) |
| 89 | 22 | none |
| 97 | 13 | \(48\) |

The first count admits zero ordinate values modulo \(p\). This makes it a necessary screen even at branch residues. At \(73\) and \(97\), the matched residues have no zero ordinate component, so their square units lift and the word stays fixed. If \(v_p(k)<0\), every seventh root \(X\) has negative valuation. Then \(H(X)\) is \(-J_6X^{34}\) times a principal unit, hence a square in each local component, and all seven points reduce to \(z=0\). Their word is the target. This explains why the projective denominator classes survive and proves the stated eight-place characterization.

A simultaneous control is
\[
k=\frac{34241009439906}{12658413841}.
\]
It meets all eight local conditions, and \(X^7-k\) is Eisenstein at 2. At 11, however, the residue \(X=2\) has ordinate value \(H(2)\equiv6\), a nonsquare. The same rational parameter therefore gives a strict separation between the joint full-word panel and a global ordinate.

### Compact inline replay

Append this block to the earlier literal polynomial replay defining `t`, `G`, `J`, `JX`, `mul`, and `ev`. It uses SymPy for finite-field factoring. No Jacobian point counts or floating-point arithmetic enter the check.

Run `python3 -B full_kummer_words.py` with SymPy. Root exact local controls passed; independent proof review pending. Scope: the designated target class in the degree-seven chart, not all rational divisors.
