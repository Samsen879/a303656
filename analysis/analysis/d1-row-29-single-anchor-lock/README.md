# Isolate the D=1 row-29 single-anchor lock and verify a literal repair

**Row 29 and inert 19 can coexist on an actual joint move from `1038281819`.** The target `809432987` passes both gates, both heads, all 42 inert checks, ordinary height, and both original integer Gaussian norm identities. Its complete physical profile is **\(\{73,29,53,956353\}\)**. It loses 5501 and 1181, so it does not retain the quartet.

I found two exact obstructions to retaining the whole quartet and adding 29 in this part of the \(D=1\) chart.

### Single-anchor component lock

Write \(L=a^2+(A/a)^2\) and \(R=d^2+(S/d)^2\). At `1038281819`, the plus trace is \(R\equiv4\bmod29\). The entire possible minus trace set at 29 is
\[
\{0,1,4,11,18,25,28\}.
\]
Row 29 requires \(L+R\equiv\pm2\bmod29\). With \(R=4\), this would require \(L=27\) or \(23\), so **no minus divisor can repair 29 on that plus shelf**.

The stronger result allows both axes to move. Keep just the minus trace \(L\equiv371900\pmod{956353}\) of `1038281819`, and require the 956353 base row with either sign. Among all 435,899 height-projected records in the 21-factor plus catalog, only addresses `30904984583` and `40223071224` survive. They are the original \(d\) and \(S/d\), both with \((R\bmod29,R\bmod19)=(4,5)\). Thus any repair in this catalog must change the minus contribution at 956353, even if the 956353 physical row itself is retained.

### Unlocked joint search with 19 split

The source has \(v_{19}(A)=2\), with one factor of 19 in each minus divisor. I retained that allocation while varying the first **38** active minus factors other than 19, around the source cut, and all four placements of \(956353,5301533\). The plus axis used the full 21-factor catalog.

In this split, \(L\equiv0\pmod{19}\), so inert 19 reduces to the exact plus gate \(R\bmod19\in\{6,8,10\}\). The corresponding **necessary plus gate for row 29** is \(R\bmod29\in\{2,3,26,27\}\). These are independent of the remaining minus allocations.

| Stage | Records |
|---|---:|
| Height-projected plus catalog | 435,899 |
| Plus support for row 29 | 186,825 |
| Also passes the split-19 gate | 124,995 |
| Also has local minus-trace support at every required row | 33,875 |
| After identifying reciprocal plus records | 16,938 |
| Height-projected minus records across the four chambers | 1,692,886,828 |
| Joint matches at \(956353,5501,1181,73,29\) | **0** |

The local support filter includes 53. Therefore the zero join excludes **six physical rows with inert 19** in this family. It does not exclude every five-row target with inert 19 when 53 is dropped.

The positive control `809432987` changes both axes, with \((R\bmod29,R\bmod19)=(27,10)\) and \(L\bmod956353=280223\), crossing the component lock. It lies in \(1.0781\le n/H<1.0782\). Its \(U\bmod p^2\) reads in the order \(73,29,53,956353\) are `(1534, 521, 2598, 863190828859)`.


### Replay

Run `python3 -I -B link.py control` and `python3 -I -B link.py lock`; optional `full` requires building `fold.cpp` as fold. Root exact lock and control replays: a fixed 956353 minus trace permits only two reciprocal plus divisors in the specified catalog, neither supports row 29; an unlocked literal four-row repair retains 73/29/53/956353 and all inert gates, but loses 5501/1181. Full 1.69-billion projected scan is supplied, not rerun at root. No sixth.
