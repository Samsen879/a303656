# Exact signed-window CRT counts for shared moduli

The count-only join reproduces both frozen H91 pair contractions on \([-332904757,333015868]\). It counts full periods by multiplication and uses binary searches on sorted right-hand residues for the remaining interval. The standalone Python replay uses arbitrary-precision integers and exact fractions. It is checked against brute-force counts on 23,040 small signed-window cases.

### Count-only CRT

For tables modulo \(m,n\), first reduce and deduplicate the entries. Bucket each table by its residue \(r\bmod d\), where \(d=\gcd(m,n)\). Only matching buckets can join. In a matching bucket, write \(x=r+dy\). The exact quotient interval is
\[
\left[\left\lceil\frac{L-r}{d}\right\rceil,\ \left\lfloor\frac{U-r}{d}\right\rfloor\right].
\]
This translation applies to negative endpoints as well.

The quotient moduli \(M=m/d\) and \(N=n/d\) are coprime. Every block of \(MN\) consecutive integers contributes the product of the two bucket sizes, since each pair specifies one distinct CRT class. For the remaining interval \([\ell,u]\), a left label \(a\) admits \(y=a+Mj\) with
\[
\left\lceil(\ell-a)/M\right\rceil\le j\le\left\lfloor(u-a)/M\right\rfloor.
\]
Writing \(v=M^{-1}\bmod N\), the right condition is that \((j+va)\bmod N\) belongs to the sorted set of ranks \(vb\bmod N\). There are at most \(N\) consecutive \(j\)'s, so at most two half-open rank queries count the cyclic interval. For \(N=1\), the sole rank is zero and the code uses \(v=0\). No joined residue table is constructed. [#3045](https://github.com/Samsen879/a303656/pull/3045) · [#3051](https://github.com/Samsen879/a303656/pull/3051)

### Frozen provenance and signed weights

The replay reads the literal \(R_0,M_0\) from the pinned head by embedding their exact values. It takes the first return of the orbit starting at \(B^{2R_0}\) with step \(B^{2M_0}\) as the order \(T\). The starting point is invertible, so this is the order of the step itself. At a root address \(s\), the step for \(s+Tj\) is \(1+pD\bmod p^2\). Its \(j\)-th power is \(1+jpD\bmod p^2\), so one modular finite difference gives the unique first lift. The replay checks that lift by powering again at its absolute address. [Pinned Pell inputs](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/base_plane_verify.py) · [Pinned pair weights](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/verify.py)

Let \(A,B\) denote the left and right root indicators, and \(J\) the left first-lift indicator. For the supplied coefficients \(\beta_r=r/(r+1)\), the frozen pair weight is \((1-A+\beta_pJ)(1-\beta_q B)\). With \(\#\) denoting counts on the signed window, its exact sum is
\[
665920626-\#A-\beta_q\#B+\beta_q\#(AB)+\beta_p\#J-\beta_p\beta_q\#(JB).
\]

| Pair \((p,q)\) | \(\#A\) | \(\#B\) | \(\#J\) | \(\#(AB)\) | \(\#(JB)\) | Signed weighted sum |
|---|---:|---:|---:|---:|---:|---:|
| \(25799,51599\) | 206,503 | 51,624 | 8 | 16 | 0 | \(4293523279799/6450\) |
| \(839,45307\) | 3,178,620 | 1,587,416 | 3,790 | 7,580 | 0 | \(629078282512903/951468\) |

In both pairs the right root period is \(p\). The first-lift residues modulo \(p\) are \(\{8970,7923,14480,2413\}\) and \(\{428,418\}\), respectively. They are disjoint from the corresponding right root tables, so the weighted lift intersection is zero in every window. On one complete period of length \(332781301\), the first pair also recovers the pinned exact mean \(2860809947697/2861919188600\). These are finite counts and finite weighted sums.

### Standalone replay

Run `python3 -I -B replay.py` with Python 3.8 or later. The native checks and small control sweep require only the standard library.
