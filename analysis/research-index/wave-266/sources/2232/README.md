# Exact larger-radius divisor exchange around the new D=13 anchor

**The wider search found no six-row witness at the fixed \(d\).** The largest certified branch moves \(956353\) into \(a\) and \(5301533\) into \(b\). It covers every reduced exchange denominator through **27,670,342,819,478,377,866** in that branch. The search uses actual divisor tests against the anchor and its complement, so internal splits are included.

I held the original \(3-2i\) orientation, \(v_2(a)=1\), \(v_3(a)=22610\), and the allocation of \(73\) fixed. Here \(P=956353,\ Q=5301533\). The anchor has \(P\mid b_0\) and \(Q\mid a_0\).

| Row sought | Marked-prime placements | Denominator ceiling | Reduced CRT joins | Denominator divides \(a_0\) | Numerator also divides \(b_0\) |
|---|---|---:|---:|---:|---:|
| \(1181\) | \(P\) stays, either placement of \(Q\) | 366,824,980,356 | 6,197,407 | 2 | 0 |
| \(Q\) | Both stay | 49,154,658,629,480 | 12,820,727 | 0 | 0 |
| \(Q\) | \(P\) stays, \(Q\) moves to \(b\) | 56,589,443,514,342,964 | 3,253,034 | 12 | 0 |
| \(Q\) | \(P\) moves to \(a\), \(Q\) stays | 12,017,490,992,887,104 | 814,506 | 0 | 0 |
| \(Q\) | \(P\) moves to \(a\), \(Q\) moves to \(b\) | 27,670,342,819,478,377,866 | 813,201 | 0 | 0 |

The 12 denominator hits in the third branch are all outside the previous Legendre region. They also pass the **exact** \(Q^2\) row when evaluated as modular quotients. Each fails the numerator divisibility test, so none supplies integer coordinates. The 1181 run likewise found one additional denominator hit outside the previous region.

### Normalization and complete lattice enumeration

Write the reduced exchange as \(a/a_0=u/v\). Extract the compulsory factors first:
\[
u=gx,\qquad v=ft,
\]
where \(g=P\) if \(P\) moves into \(a\), and \(f=Q\) if \(Q\) moves into \(b\). Otherwise the corresponding factor is 1. Use the normalized ratio \(x/t\) with bases \(a_0g/f,\ b_0f/g\).

This puts a transferred prime back into the CRT. For example, when \(Q\) moves to \(b\), the original ratio \(u/v\) has a pole at \(Q\), while \(x/t\) is a unit there. The quartic row equation in \(x/t\) applies directly at \(Q\). The coordinate condition retains the **full** residue \(x/t\equiv f/g\bmod13\), and the exact \(29^2\) row still supplies 200 residues. The joins use necessary conditions for all six required rows. Both divisor tests are already disjoint, so the remaining exact rows and inert gates cannot restore a point.

For a CRT address \(c\bmod M\), write \(x=st+\delta\), with \(s=\lfloor2f/g\rfloor\). The pair \((t,\delta)\) lies in the lattice
\[
\delta\equiv(c-s)t\pmod M .
\]
Take the last continued-fraction denominator \(q\le D_{\max}/f\), its signed error \(e\), and the preceding column \((q',e')\). Orient the columns so \(qe'-q'e=M\). Every lattice point has a unique expression
\[
(t,\delta)=i(q,e)+j(q',e').
\]
The height interval bounds \(j=(q\delta-et)/M\) directly. For each \(j\), the height and denominator inequalities intersect in one exact integer interval for \(i\). This covers the whole bounded region, including points beyond the convergents and semiconvergents. The enumeration uses an outward rational enclosure of the height interval, with exact height checked after divisor reconstruction.

I checked the lattice enumerator against direct rectangle enumeration in 4,176 small cases. I also replayed the largest branch using the compact wrapper below and reproduced its full join checksum.

### Replay and receipts

Use the standalone `exchange13.py` from the preceding result as the anchor fixture. Save this wrapper as `wider13.py`. Its arguments after the fixture are `target g f radius`.

| Arguments | Full join SHA-256 |
|---|---|
| `1181 1 1 4` | `7f00a66c588332e5297e1d3232e707819548b15982624b928ebc5b592895bd42` |
| `5301533 1 1 8` | `e73fd7918fc515b65cae673c3a402af22bd5a37aa1b5b17e54a41817a1746677` |
| `5301533 1 5301533 4` | `0bbe202dcadd1bcdcc738aecfa4a0869e39d6bb4743fa0c1188905bf28327b22` |
| `5301533 956353 1 2` | `4614c0f633f46a2e78731efa6a2a8a40f4ab0f3061f4449dd272ea99330223ff` |
| `5301533 956353 5301533 2` | `a22ef20870c84b278ec5ce4505c1f9bbf598dbedf7dc17dbd1553cbb9a1735e4` |

The nonempty denominator-hit ledger hashes are `4e68427eb6582b84dd2bf92db664a8babca6268b2ed5ab083bc811cd44cedc27` for 1181 and `a851b95126e385b703847b7e5547a9e1219687149a372291b9cccc4898e233e8` for \(Q\) transferred with \(P\) held.


Use the pinned `exchange13.py` from [#2224](https://github.com/Samsen879/a303656/pull/2224). Run `python3 -I wider13.py exchange13.py` followed by each of the five listed argument tuples. All five complete join digests and both nonempty denominator-hit ledgers independently reproduced. The excluded wedges do not settle a six-row witness anywhere else.
