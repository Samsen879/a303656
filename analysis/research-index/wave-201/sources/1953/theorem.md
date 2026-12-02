**None of the 97 open shelves can add a missing row while retaining all five accepted rows, for any actual plus divisor.** The exact height and mod-128 gates leave 22 live minus depths, all for \(5301533\). Seven can still support a *different* five-row profile locally, by dropping one old row. I checked the exact plus-divisor intervals for all 22 against the refined 20-block catalogue. It produced 30 genuine ordinary-height targets with both heads and all six inert checks, but none passed the missing row even modulo \(5301533\).

### Exact scope and remaining search

| Necessary conditions | Shelves | Minus depths |
|---|---:|---:|
| A projected depth has a missing-row sign | 97 | 109 |
| Also \(T_A(a)+26S\le26V\) | 86 | 86 |
| Also \(T_A(a)\equiv36\pmod{128}\) | 22 | 22 |
| Can retain all five accepted rows at base depth | 0 | 0 |

Here \(T_A(a)=169a^2+(A/a)^2\) and \(V=\lfloor\sqrt{2B^2+25}\rfloor\). The second gate follows from \(T_S(d)\ge26S\). The third uses \(T_S(d)\equiv26\bmod128\) for every actual plus divisor. These counts apply to **all** actual \(d\mid S\). The last gate tests the two exact square conditions for each old row and either sign.

The 22 survivors allow two, three, or four old rows in counts \(3,12,7\). The seven possible mixed five-row cases are below. The listed roots are up to sign modulo \(5301533\).

| Move indices | Depth | Plus roots up to sign |
|---|---:|---|
| \(4,6,8\) | 11832 | 194164, 315126, 1908551, 2417841 |
| \(2\) | 544 | 211875, 481090 |
| \(2,4,6,7\) | 16048 | 211875, 481090 |
| \(2,4,5,6,8\) | 13464 | 211875, 481090 |
| \(0,4,6,8\) | 13056 | 783000, 917285 |
| \(0,4,5,6,8\) | 14144 | 1913130, 2019467, 2532102, 2638439 |
| \(0,2\) | 1768 | 1110251, 1710534 |

Each listed root itself passes the \(p^2\) read when used as a residue modulo \(p^2\). This does not certify a divisor. In every live case, \(a\) and \(A/a\) are divisible by 3, so the original 3-head forces **\(v_3(d)=0\) or \(22610\)**. The exact upper height interval is obtained without real approximations. With \(W=26V-T_A(a)\),
\[
(338d^2-W)^2\le W^2-676S^2.
\]
The other condition on a literal divisor is \((A/a)^2+(S/d)^2\equiv0\bmod13\). These constraints, the listed roots, the next-digit tests, and \(d\mid S\) delimit the remaining search outside the catalogue.

The complete catalogue check found **218** exact height endpoints, **72** with integral coordinates and both heads, and **30** also passing all inert checks. For example, moves \((2,4,6,7)\), depth \(16048\), and plus address `15060395714` give the genuine target \(U\equiv2930169179\bmod2^{32}\) with physical row \(29\). The same minus depth also has a formal CRT address passing four old rows and \(5301533\), plus the local heads and inert reads. The replay verifies both controls separately.

The accepted five-row target is preserved. No missing-row witness was found, and fixed \(\Xi\) is outside this result.

### Standalone replay

Run `python3 -I -B check.py`. Root exact controls pass. Independent audit pending; uses #1942 and #1946. Whole-shelf impossibility concerns keeping all five old rows with a new row; distinct profiles outside the specified 20-block catalogue are not excluded.
