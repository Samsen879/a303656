# Actual divisor-exchange exclusion around the new literal D=13 witness

Neither missing row can be added in the certified exchange ranges around tag `3605247835`. The exclusion uses **actual divisors of the anchor and its complement**, so it covers internal factor splits beyond the earlier 44-block menu.

I fixed \(d\), the original \(3-2i\) orientation, \(v_2(a)=1\), \(v_3(a)=22610\), and the allocations of \(73\) and \(956353\). Both allocations of \(5301533\) are covered. Write \(a/a_0=u/v\) in lowest terms, where \(a_0\) is the five-row anchor.

| Row sought | Placement of \(5301533\) | Exhaustive denominator bound | CRT addresses | Candidates with \(v\mid a_0\) | Also \(u\mid A/a_0\) |
|---|---|---:|---:|---:|---:|
| \(1181\) | Either | 91,706,245,089 | 1,638,400 | 1 | 0 |
| \(5301533\) | Retained in \(a\) | 6,144,332,328,685 | 819,200 | 0 | 0 |
| \(5301533\) | Transferred to \(b\) | 6,144,332,328,685 | 204,800 | 300 | 0 |

All 300 denominator hits in the transfer branch also fail the \(5301533\) row already modulo that prime, evaluated with the complementary factor correctly transferred. The five-row control run, with neither missing row required, recovers \(u=v=1\) and verifies the literal anchor.

### Why the search is exhaustive

The original coordinate join gives \(u/v\equiv1\bmod13\). The dyadic head gives \((u/v)^2\equiv1\bmod32\). For every retained row prime, the unit ratio \(x=u/v\) solves
\[
169a_0^2x^4+(R-26\sigma)x^2+b_0^2=0\pmod p,
\qquad R=169d^2+e^2,\quad \sigma\in\{-1,1\}.
\]
I lifted the eight roots at \(29\) to **exact** row residues modulo \(29^2\). Each root has four distinct forbidden next digits, giving \(8(29-4)=200\) residues. The other rows enter the CRT at base precision. The actual divisor gate is empty in all three searches, before any remaining exact-row or inert gate could remove a point.

The key to the transfer branch is to extract the compulsory factor from the denominator. Let \(f=5301533\) when that factor moves into \(b\), and \(f=1\) otherwise. Put \(v=ft\). For a CRT address \(c\bmod M\), choose \(s=1\) or \(2\) nearest \(u/v\), and set
\[
\delta=u-sv,\qquad z=f(c-s)\bmod M.
\]
Then \(zt-\delta\) is divisible by \(M\). Since \(\gcd(u,v)=1\), the fraction \((zt-\delta)/(Mt)\) is reduced as a fraction with denominator \(t\). If \(2t|\delta|<M\), Legendre’s criterion puts it among the convergents of \(z/M\). The code reconstructs \(u,v\) from each convergent and checks the two independent divisibilities.

The exact height interval gives \(1/2<u/v<5/2\), so \(|\delta|\le v/2\). This proves the stated denominator bounds and also excludes all height-compatible exchanges satisfying the wider, position-dependent condition \(2v|u-sv|<fM\). When \(5301533\) transfers, omitting its modulus divides \(M\) by \(5301533\), but the compulsory factor in \(v\) multiplies \(f\) by the same amount. That is why the two denominator bounds agree.

For a literal scope control, the reduced exchange \(70523/56795\) gives tag `1621374171` with the original orientation, both norms, ordinary height, both heads, and all 42 inert conditions. It changes the gcd with the old whole atom \(\Phi_{323}(3)\) from \(1\) to \(647\), an internal split outside the old menu. It passes none of the seven physical rows. Larger exchanges outside the certified inequality, changes in the held allocations, and unrestricted minus divisors remain open.

Run `python3 -I exchange13.py` with no argument for native anchor and real internal-split checks. Then run separately with argument `0`, `1181`, `5301533` and `-5301533` for the complete CRT+continued-fraction replays; stdout agrees with the four included receipts. The verifier is standard-library only and reconstructs the witnesses without stock files. The result only excludes the original held chart at the stated reduced height and denominator gates.
