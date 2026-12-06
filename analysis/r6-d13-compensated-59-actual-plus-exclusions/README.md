# D13: turn the new plus-only sieve into 59 literal full-minus exclusions

I found a new, degree-compensated family of **59 actual plus divisors**. Every member is excluded from seven rows for **every** minus divisor. Of those, **53 are also excluded from six rows**, with arbitrary minus divisibility and marker allocations. All 59 fail the inert gate when \(v_{19}(a)=1\). The family has nonempty real ordinary-height intervals, and two members of the resulting integer search domain were checked in the original Gaussian coordinates.

### The family and its obstruction

Start with the original fixed plus axes \(d,e=S/d\) from the `1903393371` sector. Write \(f_n=\Phi_n(3)\) and define
\[
D'=\frac{e\,\gcd(d,f_{16})\gcd(d,f_{48})\gcd(d,f_{5168})}
             {\gcd(e,f_{2736})\gcd(e,f_{139536})},
\qquad
D=3^{22603}\frac{244739633\,D'}
 {3^{22597}\gcd(D',17\cdot193\cdot97\cdot577\cdot769)} .
\]
The lowercase-hex SHA-256 of \(D\) is `049f233eb6e2e687eb93caf3ecf4bb521944079f04a34e8c7af99acf21a54b8f`.

Independently toggle the following whole factors. A sign \(+\) takes a factor from \(S/D\) onto \(D\), and a sign \(-\) takes it off \(D\).

| \(n\) | 304 | 432 | 912 | 2736 | 5168 | 7344 | 15504 | 46512 | 139536 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sign | + | − | − | + | − | − | − | − | + |
| \(g_n=\deg\Phi_n\) | 144 | 144 | 288 | 864 | 2304 | 2304 | 4608 | 13824 | 41472 |

For each subset, put \(\delta=\sum \mathrm{sign}(n)g_n\), and compensate the factor exchange by \(3^{-\delta}\). Retain exactly \(0<22603-\delta<22610\). The factors are pairwise coprime and start wholly on the named axes, so the 59 retained masks give distinct actual divisors \(D_m\mid S\).

This compensation preserves \(D_m\bmod13,19,73\). In fact
\[
f_n\,3^{-g_n}\equiv1\pmod{13},\pmod{19},\pmod{73}
\]
for every named factor. One way to see the mechanism is to write \(n=16s\) and use
\[
f_{16s}\,3^{-4\varphi(s)}
 =\prod_{k\mid s}(3^{4k}+3^{-4k})^{\mu(s/k)}.
\]
At the three primes the summand has period dividing 9. Each named \(s\) is divisible by 19 or 27. The Möbius terms cancel in the first case using \(19\equiv1\bmod9\), and in the second because both exponents in each paired term are multiples of 9. Also \(9\mid\varphi(s)\), so the remaining power of 3 in \(f_n3^{-g_n}\) is a unit of value 1 at all three primes.

The compensation also preserves the real scale. The exact bounds \(0.999<f_n3^{-g_n}<1.001\) give \(0.98<D_m/D<1.02\). A single strict integer inequality then puts every plus trace \(R_m=169D_m^2+(S/D_m)^2\) below \(26(V-A)\). Hence each word leaves a real interval of minus axes with \(B<U\le V\).

- **19:** Every word has \(D_m\equiv5\pmod{19}\), in forbidden character class 7. If \(v_{19}(a)=1\), the forced square \(U^2\equiv11\pmod{19}\) violates inert entries \(1,3,5,7\).
- **73:** Every word has \(R_m\equiv52\pmod{73}\). Since \(v_{73}(A)=1\), the minus contribution modulo 73 is a nonzero square in either allocation. Row 73 would require that square to be \(68\) or \(47\), and both are nonsquares.
- **Full base-row count:** The numbers of masks with exactly \(1,2,3,4,5\) impossible original rows are **\(6,25,19,8,1\)**. Thus 53 masks permit at most five rows. The only remaining six-row candidates are masks **`0, 15, 480, 491, 497, 499`**, in zero-based bit order from the table. They must omit 73 and use \(v_{19}(a)=0\) or 2. I checked that their other six rows have nonempty square-precision local menus. Their actual minus-divisor matching remains open.

### Direct integer controls

Mask `3` rules out rows \(73,1181,29,5501,53\) for every minus divisor. From the exact minus axis \(a_0\) of tag `1903393371`, the following two literal exchanges \(a=a_0u/v\) give ordinary-height integer controls on that mask. Both use the original \(3-2i\) orientation, both Gaussian norm identities and both heads.

| \((u,v)\) | Tag | \(v_{19}(a)\) | \(\lfloor10^4(25+U^2)/(25+B^2)\rfloor\) | Inert result |
|---|---:|---:|---:|---|
| \((4469,2603)\) | `3510504347` | 0 | 11533 | All 42 pass |
| \((19441,14255)\) | `2358305179` | 1 | 10174 | Fails exactly \(19\) at entries \(1,3,5,7\) |

Both controls have zero exact marked rows. They verify that the obstruction applies on actual integer axes with the ordinary height and norm conditions.


Run `python3 -I -B replay.py` to check the entire finite actual plus family and reconstruct both literal control axes with the frozen #2347 verifier source. The 59 seven-row and 53 six-row exclusions quantify over every actual minus divisor for these specified plus words only. The six remaining words are not witnesses. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`; related #2351 (plus-only filter) and #2347 (fixed-axis seed). No weakening of exact marks, heads, original norms, or height is made in the two literal controls.
