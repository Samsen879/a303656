# Verify two-sided primitive clock constraints in fixed Xi

At least five physical clock rows require a literal block that omits the required depth on both sides. Two actual p² lifts impose exact bracketed carry conditions and under the explicit base silence hypothesis require two distinct primitive-order depths in one block. Local CRT control does not divide the literal norm; no sixth true row.

The literal residuals give a **two-sided primitive-divisor constraint** that allows shared prime powers. Any qualifying fixed-\(\Xi\) partition must have at least five physical clock coordinates where **one literal block has clock-omitting prime support on both sides**. Four rows force this already modulo \(p\), for every known-prime allocation: \(1181,5501,956353,5301533\).

Two additional cases distinguish genuine primitive-index depths. Under the base-clock hypothesis stated below, they force two **distinct** primes in the same literal block, one with primitive index prime to the clock and one with primitive index divisible by the clock exactly once. No new numerical factor was found. The five verified rows stand, and the sixth remains open.

### Two-sided support from the actual readouts

Write \(C_i=X_iE_i\), and \(D=uX_1X_2\), where \(u\) is a subproduct of the four known primes. The \(X_i,E_i\) may share prime powers. For \(q\mid C_i\), put \(a_q=\operatorname{ord}_q(3^4)\). Call a side **silent at depth \(e\)** for an odd clock \(p\) if \(p^e\mid a_q\) for every prime on that side. Since \(4a_q\mid q-1\), a silent side contributes \(1\bmod p^e\). For the modulus-\(128\) head, the corresponding condition is \(32\mid a_q\).

If each block has a silent side, the only possible \(D\) residues are
\[
 u,\quad uC_1,\quad uC_2,\quad uC_1C_2 .
\]
Consequently, if all four values fail a physical row, at least one block must have a clock-omitting prime on **each** side. The replay checks the four alternatives at every physical coordinate for each of the same 16 allocations \(u\). The minimum is five failures. A CRT control for \(u=353\) attains exactly five, preserves both heads, all seven \(p^2\) marks and all six inert reads, and lies in the exact ordinary-height inequality for rational \(U\). It fails \(D\mid R\), so it establishes sharpness of the local count only.

### Two exact depth transitions

These are the only allocation/row pairs where at least one of the four values passes modulo \(p\) and all fail modulo \(p^2\):

| \(u\) | \(p\) | Unique passing base choice | Its lift mod \(p^2\) | Label with excessive valuation | Legal lift |
|---:|---:|---|---:|---:|---:|
| 385829 | 73 | \(uC_2\) | 330 | 5 | 403 |
| 1372393753 | 53 | \(uC_2\) | 1519 | 1 | 1572 |

Fix either pair and suppose each block has a silent side at depth one. The unique base choice forces those sides to be \(X_1\) and \(E_2\). Each \(C_i\not\equiv1\bmod p\), so the opposite side in each block contains a prime \(q'\not\equiv1\bmod p\).

Write \(X_1\equiv1+ps_1\), \(E_2\equiv1+ps_2\bmod p^2\). Then the exact next digit is
\[
 D\equiv uC_2\bigl(1+p(s_1-s_2)\bigr)\pmod{p^2}.
\]
The forbidden values of \(s_1-s_2\) are **\(\{0,2,5,47\}\)** at 73 and **\(\{0,10,11,12\}\)** at 53. These are composable digit tests: on a base-silent side \(S\),
\[
 s(S)\equiv\sum_{q\mid S}v_q(S)\frac{q-1}{p}\pmod p .
\]
This formula retains actual multiplicities when prime powers are shared. Since zero is forbidden, at least one base-silent side contains a prime \(q\equiv1\bmod p\) with \(q\not\equiv1\bmod p^2\). For that prime, \(v_p(a_q)=1\). The opposite-side witness \(q'\) in the same block has \(v_p(a_{q'})=0\), so \(q\ne q'\) even in the shared-power chamber.

This translates directly to primitive Gaussian index. For \(z=13+4i\) and either splitting orientation, set \(k_q=\operatorname{ord}_q(\bar z/z)\). The literal norm factors give \(\bar z/z=\pm T^{\pm1}\bmod q\), and \(T=(3^4)^{8721}\). For odd \(p\),
\[
 v_p(k_q)=\max(0,v_p(a_q)-v_p(8721)).
\]
Neither 73 nor 53 divides \(8721\). Thus the two witnesses occupy the disjoint primitive-index families \(p\parallel k_q\) and \(p\nmid k_{q'}\). Each belongs to its actual homogeneous cyclotomic factor \(\Phi_{k_q}(z,\bar z)\) or \(\Phi_{k_{q'}}(z,\bar z)\). If the base-silent hypothesis fails, the alternative is already a two-sided depth-one omission in a literal block. The theorem does not assign the witnesses to a numerical factor of either residual.

### Standalone standard-library replay

Run `python3 -I -B check.py` in this directory.

```text
universal base bilateral [1181, 5501, 956353, 5301533]
physical minimum 5
exact carries [(385829, 73, 330, [5], 403), (1372393753, 53, 1519, [1], 1572)]
forbidden carry 73 [0, 2, 5, 47]
forbidden carry 53 [0, 10, 11, 12]
local height controls 3
known depth control 353 11 88 88
known depth control 1093 7 7 7
known depth control 3557 7 889 889
```
