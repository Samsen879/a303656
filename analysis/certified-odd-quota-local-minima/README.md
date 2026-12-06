A **single branch on the dyadic row, followed by an integer quota bound on the odd rows**, certifies both exact minima. The \(H=268\) proof uses at most 45 quota entries at a time, compared with 12,546 retained union masks in the full-catalogue proof. For the nearby endpoint \(H=248\), a single quota suffices in every branch.

| Endpoint \(H\) | Minimum physical modulus | Literal target \(n\) and square coordinates | Dyadic branches | Largest quota table |
|---:|---:|---|---:|---:|
| \(268=3^5+5^2\) | **3,415,104** | \(544880=H+54^2+736^2\) | 44 | 45 |
| \(248=3^5+5\) | **508,032** | \(371714=H+171^2+585^2\) | 42 | 21 |

Both minima agree with the full union-mask catalogue. At the strict cutoffs, the full-catalogue checks retained 12,546 and 5,651 masks, respectively. The replay below proves the lower bounds without that computation. The scope is the minimum modulus of a local congruence certificate excluding every earlier numerical shift.

## The compact certificate

**Branch only at \(2\).** For a proposed modulus cutoff \(B\), enumerate the undominated legal dyadic rows, including the option to omit the row. In a branch of cost \(q\), let \(R\) be the earlier numerical shifts still needing rejection. The odd-prime budget is \(\lfloor B/q\rfloor\).

**Charge incidences to one or two disjoint groups.** Partition \(R=C\sqcup D\). An odd row with rejection mask \(A\) gets score \((|A\cap C|,|A\cap D|)\). A true cover must achieve total scores at least \((|C|,|D|)\). This is a necessary condition because repeated rejections are counted with multiplicity.

Compute the least product reaching these quotas by processing each odd physical prime once. For each score pair at that prime, retain the cheapest row with that score. Update a table of minimum products indexed by the two saturated counts, using either zero or one row at the new prime. The recurrence reads the previous table, so it cannot buy two residues at one prime. Induction proves that the table solves this relaxed problem exactly. If its required entry is above the remaining budget, the branch is impossible.

For \(H=248\), use \(C=\varnothing\). That closes all 42 branches. For \(H=268\), the same scalar quota closes 35 of 44 branches. The other nine all close with the **same** focus group
\[
C=R\cap\{6,126,128,134,244\},\qquad D=R\setminus C.
\]
These are fixed certificate data. The verifier needs no search for a partition.

The scalar relaxation has a genuine gap. For the \(H=268\) branch \(48\bmod64\), the remaining set is
\[
\{6,8,14,28,32,86,126,134,206\}.
\]
The rows \(2\bmod9\) and \(0\bmod49\) give six and three incidences for cost \(441\). Both reject \(14\), and both miss \(6\). The scalar count reaches nine anyway. The two-group quota closes this branch at the actual cutoff.

## Why the row catalogue is complete

A row can be truncated to the deepest first-rejection precision among the shifts it rejects. This preserves its mask and endpoint legality.

- At an odd inert prime, first rejection is an odd valuation \(v\) read at even precision \(e=v+1\). A useful row at that precision shares a prefix modulo \(p^{e-1}\) with an earlier shift. Try the child digits occupied by the earlier shifts or the endpoint, plus one empty digit. Empty digits have identical effects at this precision.
- At \(2\), first rejection at precision \(e\) has residue \(h+3\cdot2^{e-2}\bmod2^e\) for some earlier \(h\). This is the odd unit \(3\bmod4\) at valuation \(e-2\).
- Split primes impose no rejection, since every residue modulo a split prime power is a sum of two squares. A useful odd row has cost at least \(p^2\), giving the finite prime cutoff.

Within one prime, a mask can be dropped if another mask is a superset at no greater cost. The replacement remains endpoint-legal and can only help coverage, so this pruning also preserves the impossibility proof. The new \(H=248\) witness uses \(2\bmod128,\ 5\bmod81,\ 0\bmod49\). The \(H=268\) witness uses \(48\bmod64,\ 2\bmod9,\ 0\bmod49,\ 17\bmod121\). The replay generates all earlier shifts, deduplicating the two source labels for \(28\).



## Replay

Run `python quota_certificate.py` for both strict-cutoff proofs and literal witnesses. The modulus is not the least witness height.
