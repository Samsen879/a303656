The automatic focus selector proves that the minimum local certificate modulus for **\(H=730=3^6+1\) is \(2,032,128\)**. It finds the common two-label focus **\(\{6,126\}\)** across all dyadic branches. Three affordable row tuples certify that **no empty or singleton common focus** can close the same cutoff. The result includes a literal witness:
\[
870890=128^2+924^2+3^6+1.
\]

## Selecting a focus from failed quota tests

Fix one dyadic branch and let \(R\) be its remaining earlier numerical shifts. A common focus \(C\) partitions \(R\) into \(C\cap R\) and \(R\setminus C\). The two-quota test minimizes the product of the odd row moduli needed to supply enough rejection incidences in both groups. It uses integer products and processes each physical prime once, so it can choose at most one residue per prime.

A quota test that passes the budget supplies an actual affordable row tuple. Let \(m_h\) be its number of rejections of \(h\in R\), and put
\[
d_h=m_h-1,\qquad D=\sum_{h\in R}d_h.
\]
That tuple passes the two quotas for exactly the focuses satisfying
\[
\boxed{0\le \sum_{h\in C\cap R}d_h\le D.}
\]
The first inequality supplies the focus quota. The second supplies its complement. A successful common focus must avoid this interval for the tuple’s branch, so one failed test can discard many candidates at once.

This gives a deterministic procedure for any finite family of candidate focuses. First test the scalar quota on every dyadic branch. A branch closed by the scalar test is closed under every partition. Use the affordable tuples from the other branches to filter candidates. Then test the first surviving candidate across the remaining branches. Any failure removes the current candidate and every other candidate passed by its tuple. The procedure terminates with either a focus that closes all branches or a portfolio of affordable tuples that defeats the entire candidate family. A positive certificate is checked by rerunning the quota tests with the returned focus. A portfolio is checked directly from its residues, distinct primes, product costs and incidence counts.

## Native result and singleton obstruction

The \(H=730\) endpoint has **28 distinct earlier numerical shifts**, from 29 source labels. The duplicate is \(28=3+25=27+1\). At the strict cutoff \(2,032,127\), there are 62 dyadic branches. The scalar quota closes 57. With candidate focuses of size at most two, the selector tries two common candidates after its initial filtering and returns \(\{6,126\}\). The largest quota table has 42 entries.

The literal witness uses \(490\bmod512,\ 59\bmod81,\ 13\bmod49\). Their product is \(2,032,128\), and together they reject all 28 earlier shifts.

For the singleton obstruction, start with the 29 candidates consisting of the empty focus and all singletons. Each row in the following table gives a dyadic branch and an affordable odd tuple. Odd entries are written as \((\text{modulus},\text{residue})\). The final column counts candidates passed by that tuple after the preceding removals.

| Dyadic row | Odd tuple | Total product | Candidates removed |
|---|---|---:|---:|
| \(26\bmod32\) | \((9,2),(49,1),(121,18)\) | 1,707,552 | 23 |
| \(90\bmod128\) | \((81,20),(49,12)\) | 508,032 | 4 |
| \(130\bmod256\) | \((81,20),(49,11)\) | 1,016,064 | 2 |

This is a gap for **one common singleton focus across all dyadic branches**. It concerns the quota relaxation. The exact two-label proof excludes all smaller local congruence certificates. As a calibration, the same selector recovers the previously verified focus \(\{6,126,128,134,244\}\) at \(H=268\).

The finite catalogue is complete for this modulus test. Truncate each useful row to the deepest first-rejection precision it uses. At an odd inert prime this precision is even, and the residue shares a prefix with an earlier shift. Try the occupied child digits, including the endpoint’s digit, and one empty child representing all empty children. At \(2\), first rejection at precision \(e\) requires \(h+3\cdot2^{e-2}\bmod 2^e\) for an earlier \(h\). Split primes give no local rejection. Within each prime, replacing a row by a cheaper superset of its rejection mask preserves the lower-bound test.



## Replay

Run `python adaptive_focus.py` to verify optimality and the singleton obstruction on the two exact endpoints.
