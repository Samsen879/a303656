**The plus-interior endpoint join can enforce the dyadic head before reconstructing a plus word.** It then admits at most one ordinary-height phase **per word**. The refined quotient itself is not a singleton lookup: two nonreciprocal plus29 words collide at an actual minus endpoint.

### Endpoint criterion

Fix a literal minus endpoint \(ab=A\). Write \(d=D3^\ell\) with \(1\le\ell<N\), and let \(r\) be half the minus coordinate of 2-adic valuation one. The dyadic head is equivalent to \(r^2\equiv d^4\bmod32\). Thus \(r^2=1\) or \(17\bmod32\) prescribes \(\chi_2(d)=s\), where \(\chi_2\) is \(+1\) on \(\pm1\bmod8\) and \(-1\) on \(\pm3\bmod8\).

Let \(P=956353\), \(Q=5301533\), and \(\bar M=1962124896\). The existing quotient \(\psi\), reduced modulo \(\bar M\), is well-defined on pairs of squared residues by taking either square root in each coordinate. Its kernel on the square groups is \(\langle(9,9)\rangle\), of order 646. For a candidate root pair \(u,v\) of the two large base-row equations, the exact lookup is
\[
\left(\psi(D,D)\bmod\bar M,\ \chi_2(D)\left(\frac DQ\right)\right)
=
\left(\psi(u,v)\bmod\bar M,\ s\left(\frac vQ\right)\right).
\]
Here the arguments of \(\psi\) are read modulo \(P,Q\). The first entry enforces a common squared phase. The second enforces its dyadic parity because \(\chi_2(3)=(3/Q)=-1\). Both entries multiply or add cleanly across the two plus halves.

Height can also enter the half-table query. If \([l,h]\) is the exact interval for \(d\), and \(\ell_{\min},\ell_{\max}\) are the extreme interior phases of the required parity, then
\[
\left\lceil l/3^{\ell_{\max}}\right\rceil\le D\le
\left\lfloor h/3^{\ell_{\min}}\right\rfloor.
\]
For each right-half product, division gives a range query on a sorted left bucket. A retained word must still hit the **exact** phase class and pass the original rows and inert gates. The physical \(d\)-interval lies inside \((\sqrt S/2,2\sqrt S)\). Two phases of the prescribed parity differ by a factor of at least nine, giving the per-word uniqueness.

### Native controls

The replay compares the refined lookup against direct sweeps of all 646 squared phases on the coarse matches. Each query covers all 805,306,368 plus29 allocations through the \(98{,}304\times8{,}192\) half tables.

| Frozen minus endpoint | Coarse words | With dyadic parity | Inside parity–height envelope |
|---|---:|---:|---:|
| #2147 control | 6 | 0 | 0 |
| `1462114907`, N6 exchange \(+53,-22\) | 4 | 4 | 0 |
| `1462114907`, N6 exchange \(+50,-27\) | 2 | 2 | 0 |
| `1696183643`, N6 exchange \(+31,-28\) | 2 | 2 | 0 |
| `1696183643`, N6 exchange \(+31,-29\) | 2 | 2 | 0 |

The exchange indices are zero-based in the frozen minus menu. At the #2147 endpoint, plus word `439080712` requires squared phase 248 modulo 646. Its ordinary-height phase is 283, which passes both heads and both Gaussian identities but misses the large-row gate. At the \(+53,-22\) endpoint, words `238971123` and `246541220` both occupy refined key \((347121453,+1)\). They are neither equal nor reciprocal. Thus the complementary endpoint algorithm needs a bucket of words rather than a singleton record.

**A rational lift requires a constructive local certificate.** At every tested prime, specify a valuation split of the exact product and a unit lift at the required precision. Compute the complementary coordinate from the product and check the rows and inert gates on that pair. If a local primitivity constraint is imposed, it belongs in this certificate. The two large rows and the dyadic head alone do not supply it.

The #2147 endpoint gives a native obstruction: modulo 1181 its minus trace is 850 and \(S\equiv262\). Both discriminants for \(z^2-(\pm2-850)z+262^2\) are nonsquares. In contrast, the \(+31,-28\) endpoint has a verified rational plus pair with exact product \(S\), ordinary height, both heads, both Gaussian identities, all seven prime-square rows, and all 42 inert checks. Both plus coordinates are units at the row and inert primes. The height floor is `10187` on the scale of 10000. This rational pair lies outside the integer plus29 stock and does not give a seventh.



Extract the exact N6 archive attached to [#2140](https://github.com/Samsen879/a303656/pull/2140), SHA-256 `f5697570fac980f7df906f2a6ade68ce2856706672cdaa3265929ae29413d6b0`. Check `sha256sum -c SHA256SUMS.txt` in its `n6` directory, and run `python3 -B -u /absolute/path/to/verify.py` from there. Distinguish interior-minus singleton #2170 from this many-word endpoint bucket.
