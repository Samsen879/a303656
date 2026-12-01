# Quantify exact periodic character savings for H91 collision chains

**A periodic character panel can remove at most one starting index from each frozen collision capacity when its period is at most \(R(E)+1\).** A literal four-prime panel attains that saving at the first pair and triple boundaries. It moves the first panel-admissible pair from \(B=F(0)\) to \(B+12\), and moves the first panel-admissible triple terminal by a 171-digit amount. Independent original-\(W\) checks exclude both new boundary candidates.

### Why a periodic panel has limited capacity savings

Use the exact successor lower bound from the spacing theorem:
\[
n_t=E+St,\qquad R(n)=\left\lfloor
\frac{\lfloor\sqrt{n/800}\rfloor-5}{6}\right\rfloor,\qquad
F(t)=t+1+\left\lfloor\frac{n_tR(n_t)}S\right\rfloor .
\]
Since \(R\) is nondecreasing and \(n_{t+1}-n_t=S\), we have
\[
F(t+1)-F(t)\ge D,\qquad D=R(E)+1.
\]

Consider any comparison panel of period \(P\le D\) that accepts pairs with identical residues modulo \(P\). This includes periodic character signatures with unknown entries. Let \(\Phi(t)\) be the first integer at least \(F(t)\) congruent to \(t\bmod P\). Then
\[
F(t)\le \Phi(t)\le F(t)+P-1\le F(t+1)-1.
\]
By induction, \(\Phi^j(t)\le F^j(t+1)-1\). All vertices of this chain have the same residue modulo \(P\), so all its comparisons pass.

Thus if spacing alone permits \(A_j(H)\) starting vertices for chains with \(j\) later members in \([0,H)\), **every one except possibly the last survives the panel**. This is a bound on what the panel can certify. Actual kernel repetitions can be rarer.

The leading hyperedge count for spacing-compatible partitions also survives every fixed periodic panel. In the earlier block construction, round each block start up to a multiple of \(P\). Equal offsets then have equal residues, while rounding adds at most \(P-1\) per step. Since \(F(t)\sim c t^{3/2}\), this overhead does not change the leading count for fixed edge size \(k\). The same argument works for growing common periods \(P=o(H^{(2/3)^{k-2}})\). Improving that leading bound requires information beyond such comparisons.

### Exact four-prime savings on the frozen orbit

I used the original \(W\) residues at \(677,313,5483,65267\). Their Pell-step periods are \(13,157,2741,32633\), with certified common period \(182561435173<D\). Zero characters are treated as unknown. The starting index \(0\) has four nonzero characters, so every possible mate must match these signs wherever its own value is known.

Each local allowed residue list comes from a complete Pell-state cycle. To find the first joint admissible index at or after \(x\), the replay jumps to the maximum of the four local next-admissible indices. Every joint solution is at least that maximum, so the search skips no joint solution and never needs to flatten the common period.

Let \(B_1\) be the first joint admissible index at or after \(B=F(0)\), and \(C_1\) the first at or after \(F(B_1)\). The exact results are:
\[
 B_1=B+12,\qquad C_1=F(B_1)+9.
\]
The difference \(C_1-F(B)\) has **171 digits** and begins `13367359195396447540`. Starts at \(t\ge1\) cannot reach either boundary, since \(F(1)>B_1\) and \(F^2(1)>C_1\). Also, increasing the middle vertex above \(B_1\) pushes the third vertex beyond \(C_1\), by the gap bound \(D>P\).

The original evaluator supplies two further exclusions:

| Pair | Prime | Original \(W\) residues | Result |
|---|---:|---:|---|
| \((0,B_1)\) | 457 | \(27,275\) | Opposite characters |
| \((0,C_1)\) | 97 | \(5,85\) | Opposite characters |

Therefore **all kernels are distinct through \(B_1\), inclusive**, and **maximum kernel multiplicity is at most two through \(C_1\), inclusive**. These conclusions use genuine arithmetic beyond spacing. They do not assert a repeat at the next index.


### Replay

Run `python3 -I -B replay.py protected.py`. Assuming earlier quadratic spacing #2022, a short-period panel can save at most one starting vertex per capacity. The exact four-prime panel and two independent separators extend pair and triple boundary finite exclusions. Root replay of original W and protected 9/47/e73 passed; no tenth target.
