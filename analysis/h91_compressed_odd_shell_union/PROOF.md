# Exact finite odd-shell unions by quotient CRT

The source is the frozen H91 Pell panel used in [#3097](https://github.com/Samsen879/a303656/pull/3097), ultimately [#1434](https://github.com/Samsen879/a303656/pull/1434). The optimistic filter passes exactly the addresses that do not have valuation 1 at a panel prime. The goal is to subtract every established odd shell of higher valuation, and then settle any still unresolved address. This is a finite-panel count, not a statement about primes outside that panel.

Each established odd shell has indicator equal to the difference of the indicators of two nested residue classes. Its intersection with another shell is therefore a signed sum of at most four class indicators. CRT, including the exact noncoprime compatibility check, and literal floor differences give the size of the intersection on the inclusive signed window. Connect a pair exactly when that size is positive. A nonempty many-shell intersection must be a clique in this graph. Use inclusion–exclusion on cliques and stop any branch with zero physical intersection, since every extension is a subset. Merge equal signed congruences. This computes the actual union indicator, not the sum of separate shell counts.

For a remaining seed class k=a+mt, pull the complete optimistic filter back to the interval ceil((L-a)/m) ≤ t ≤ floor((U-a)/m). For a congruence k=b mod n in the filter, write g=gcd(m,n). There is no t if g does not divide b-a. Otherwise solve the congruence for t modulo n/g by inverting m/g; modulus one leaves the class unrestricted. Pairwise coprime component periods remain so after taking divisors. Project and merge equal terms, count clipped intersections by exact floors, and evaluate suffix gates directly when an intersection contains a single point. Summing signed seed counts gives the number of union addresses that pass the optimistic filter.

Retain an unresolved terminal class only if it meets the physical window; when its period reaches the inclusive width it contributes at most one address. Check these addresses against the optimistic filter and deduplicate after removing every already-established odd address. Direct modular valuation checks then terminate at the observed first nonzero digit. The exact literal panel pass count is the optimistic count minus the established odd union minus the newly confirmed odd addresses.

| Inclusive window | Established odd union within optimistic passes | Optimistic count | Newly confirmed odd | Literal passes |
|---|---:|---:|---:|---:|
| [-10^12,10^12] | 76,645 | 1,761,212,070,084 | 23 | 1,761,211,993,416 |
| [-10^13,10^13] | 767,227 | 17,612,120,685,383 | 42 | 17,612,119,918,114 |
| [-10^14,10^14] | 7,672,859 | not claimed | not claimed | not claimed |
| [-10^15,10^15] | 76,729,250 | not claimed | not claimed | not claimed |

There are two actual pair overlaps at the widest window and no triple overlap. The overlap at 865571009591549 passes the filter and has depth three at both 823 and 1439. The overlap at -560158064815864 fails the filter. Thus separate shell totals would overcount the restricted union by exactly one. The actual negative and nonnegative halves give 38,364,607 and 38,364,643. The algorithm is not polynomial in the panel size in general: many CRT subsets can stay live and have different periods.

Run `python3 -I -B replay.py --check-cap | sed -E 's/ seconds [0-9.]+$//' | cmp ROOT_REPLAY.txt -` to recompute both optimistic counts and all logic above. Timing fields are removed from the stable comparison. Add `--benchmark-14` to compare physical enumeration at the third window as well; the default independent physical enumeration covers the two narrower windows. The handoff source SHA-256 is `182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2`.

Independent synthetic checks: `python3 -B synthetic.py | cmp SYNTHETIC_REPLAY.txt -` uses 640 signed-window brute cases, including actual triple overlaps in synthetic data, both endpoints, and noncoprime seed/filter projections.
