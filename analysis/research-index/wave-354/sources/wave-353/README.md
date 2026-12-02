# A303656 independent theorem index, Wave 353

| Draft | Immutable head | Verified scope |
| --- | --- | --- |
| #2803 | `ea760acc6f671072820b3b48566453d5ec1e4f53` | Lean common-base projection, exact inverse, signed parity and native lattice control |
| #2804 | `dc9a55b956a439f38ebbc5abba07ee4af39cbcaf` | Complete original j10 window \((193,1)\), independently refolded from 1,059 raw receipts |
| #2805 | `98b7f098c3633b2495cda0ef1e2f619ee7a96c34` | Sharp third-moment order on both ordinary windows and a mod-9 conditioned upper bound |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The #787 predecessor has head `20b14e489a35a312410edb2b304f4feae36d5afc`, root tree `6ac7af0a65333829068ed390171e11e9ce901cc3` and a 42-file Wave 352 subtree `42a6087b071ae8542a5baa4cadf623000545ba24`. Six index files and six inherited native inputs were read back by exact Git blob. Priority chains #367, #356, #693 and #765–774 and both explicit-onset frontier files are preserved. [Draft source pins](indices/immutable-pins.json) · [Dependency graph](index/followup-dependencies-353.json) · [Explicit-onset frontier](index/best-onsets.md)

## #2803. Exact projected lattice

For \(\det(w,q)=1\), put \(A=\|w\|^2\), \(C=w\cdot q\), \(X=w\cdot Z\), and \(Y=\det(w,Z)\). Expressing an integer vector in the basis \((w,q)\) gives precisely \(A\mid X-CY\). The inverse is \(((X-CY)/A)w+Yq\), and \(X^2+Y^2=A\|Z\|^2\). The argument covers \(A=1\), and \(C^2\equiv-1\bmod A\) gives the base class \(Y\equiv-Cu_0\bmod A\) at \(X=u_0\). For the base, the rational half-open cut uses the integer floor bounds \(K_-,K_+\) and becomes \(AK_-\le u_0^2+\rho^2\le AK_+\).

For the projected third point, taking the circle and lattice conditions together gives the integral difference coordinates \(b=Y-\rho\), \(a=(X-u_0-Cb)/A\). Subtracting the original norms gives the signed equality \(h_2-\|D_2\|^2-2au_0=2b(V\cdot q)\). Changing \(q\) to \(q+\ell w\) preserves the inverse and changes \(a\) by \(-\ell b\). This preserves the full congruence modulo \(2|b|\) and the three canonical wedges. The Lean equivalence retains the physical cut. The native controls keep both labels of shift 28.

At shifts \(2,28,86\), only \(\rho=20\) is available in \((101,102]\) at the stated pivot. At \(n=102\), \((30,50)\) lifts to \((0,10)\) for both labels of shift 28 and gives \(a=-18,b=30\). The reflected point \((30,-50)\) is on the circle and inside the relaxed difference disk but fails \(34\mid X-21Y\). Cold Lean 4.28.0 checked 55 declarations and both controls. A separate adjugate-based test checked 17,328 signed lattice panels. Six source modules reproduce the #2797 mathematical chart as formalized in #2801, byte for byte. No bulk asymptotic is inferred. [Cold Lean receipt](receipts/2803-lean.txt) · [Reused modules](indices/reused-2801-2802.json) · [Independent arithmetic](independent.py)

## #2804. The two adjacent native ranges

The external `D13_fixed_U_qp3_j10_window193_raw.zip` has SHA-256 `0dafb2091010bdea0876bfe6e71a32cc95b515e8fc03f2eb0c4657e4ade3da4d`. The delta keeps all 1,059 individual SHA-256 pins. The fold binds the clip identity, worker, exact plan and original native rank to every receipt. It recomputes each endpoint and both steps in the signed physical progression, raw and inner commitments, per-mask counts and products, visits, both interval products, and the whole product. At the worker boundary, index 22,817,085,170,879 is immediately followed by 22,817,085,170,880, with one native step in physical \(e\). The two independent product groupings agree. The six stock blocks pass exact primewise order tests. The pinned allocation graph has edges \((29,30),(29,33),(30,32)\), and its least product cover uses blocks 29 and 30 with 2,363 bits. The native certificate supplies completeness of the allocation graph and the original dual terminal streams.

| Assigned clip range | Receipts | Terminal addresses | Range gcd |
| --- | ---: | ---: | ---: |
| \([0,530)\) | 530 | 101,605,652 | 1 |
| \([530,1059)\) | 529 | 101,348,191 | 1 |

The whole gcd is 1 with 202,953,843 terminal addresses. The complete result and compact fold match byte for byte at whole result SHA-256 `6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf`. Withholding only clip 530 reproduces the published omission bytes, leaving 1,058 receipts, missing range \([530,531)\), and null second-range and whole gcds. The first range remains complete with unit gcd. The ledger now has **65 nonempty exclusions, five rank-empty windows and four nonempty windows open**, all within the original fixed-\(U\), signed j10 domain. The open keys are \((1,1),(1,17),(17,1),(17,17)\), totaling 36,940 declared clips. This audit refolds the external spools without launching either native engine. [Raw receipt pins](indices/native-receipts.json) · [Independent fold](independent_native.py) · [Replay log](receipts/2804-independent.txt)

## #2805. Sharp third-moment order and the mod-9 envelope

With \(W\) the actual integer window length and \(N\) the number of eligible exponent labels through \(U\), the full third moment and its all-distinct-numerical-shift part are each \(\asymp WN^3\) on both ordinary windows. The upper bound restricted to \(n\equiv j\bmod9\) is \(O((W/9)N_j^3)\), with \(N_j\) the actual labelled count after excluding residues with \(\gcd(9,j-s)=3\). For \(c\ge2\), the six phases of \(5^d\bmod9\) give all units. All six pass at \(3\mid j\). At a unit \(j\), the three opposite mod-3 phases and the exact mod-9 match pass. The first two \(c\)-rows and the boundary of the logarithmic rectangle cost \(O(\log U)\) labels. Thus \(N_j/N\to1\) or \(2/3\), respectively. The factor \(8/27\) for unit classes belongs to the label-count envelope with an implicit constant. There is no residue-specific limiting coefficient or matching residue-specific lower bound claimed.

For a distinct-shift triple, take \(n>\max s_i\) and start the progression at its first allowed point \(\nu\). Extend to \(M=\lceil W/q\rceil+1\) terms for \(q=1\) or \(9\). Put \(d_i=\gcd(q,j-s_i)\). After eligibility, \(d_i\in\{1,9\}\) and \(f(d_i k)=f(k)\) for the nonnegative \(f=1*\chi_4\). The primitive forms on \(M<z\le2M\) are \((q(z-M-1)+\nu-s_i)/d_i\). Their degree-three product has coefficient norm \(O(U^3)\), and the pair resultants agree up to sign with \(q(s_i-s_j)/(d_i d_j)\). Corrected Henriot New Theorem 5 applies with \(\alpha=1/2,\delta=1/6,\epsilon=1/3000\), since \(M\asymp U\) and \(f(a)f(b)f(c)\) has the required coprime-product growth. Its sieve begins at \(p>3\). The original shifts \(2,4,6\) furnish a genuine fixed prime at 3, and the small prime factors are bounded individually. [Henriot’s primary erratum, pp. 375–377](https://doi.org/10.1017/S0305004114000280) · [Original definitions](https://arxiv.org/abs/1102.1643)

For a nonzero exponent vector of maximum \(e\), the corrected local density is at most \(p^{-e}\) by divisibility of a primitive linear. In the three-distinct-root case, only one positive exponent is possible. The coefficient of \(p^{-1}\) after multiplying by \(1-3/p\) is \(3(f(p)-1)=3\chi_4(p)\), giving a bounded good-prime reference product. A prime dividing \(q\Delta\), where \(\Delta=\prod_{i<j}|s_i-s_j|\), costs at most \(1+C/p\) relative to that reference at \(p>3\). This follows by bounding each local tuple with maximum \(e\) by \((e+1)^3p^{-e}\) and summing over \((e+1)^3-e^3\) such tuples. The \(p=2,3\) factors are bounded by the same necessary divisibility bound. The possible \(n=\max_i s_i\) term is a separate zero atom with two nonzero norm factors.

To average the joint gap factor, the fixed-label row argument expands the small-prime part over squarefree \(d\) and uses one allowed exponent class mod \(\operatorname{ord}_{d/3^{v_3(d)}}(3)\) for each fixed 5-exponent. The \(c=0,1\) rows add \(O(\log U)\) labels. The weighted reciprocal order sum is convergent by grouping \(d/3^{v_3(d)}\) by dyadic order and bounding each cumulative reciprocal divisor sum using \(\prod_{i\le V}(3^i-1)\). This row bound also holds for the cubed gap factor after increasing \(C\). Hölder with exponent 3 on the *same* ordered distinct triple set gives \(O(N_j^3)\) for the product of the three edge weights. No independent-edge assumption enters. The two repeat pieces from #2802 cost \(O(WN^3/\log U)\) and are bounded by that same expression on each restricted window because they are nonnegative and \(N_j\asymp N\).

Finally the canonical wedge gives first moment \((\pi/8+o(1))WN\) using the two exact endpoint cuts and total shifted-length loss \(O(U\log U)\). Jensen gives the lower third-moment order, which persists for all-distinct shifts after subtracting the repeat pieces. This establishes order of magnitude with no limiting coefficient or generic rank-two main term. The pinned replay and independent tests checked 2,835 exact corrected local densities, both full labelled mod-9 ledgers and the 12 ordered witnesses at the doubled shift-28 zero atom. [Analytic proof](sources/2805/PROOF.md) · [Pinned replay](sources/2805/ROOT_REPLAY.txt) · [Independent arithmetic](receipts/independent.txt)

## Offline replay

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --lean /path/to/lean-4.28.0/bin/lean --raw-archive /path/to/D13_fixed_U_qp3_j10_window193_raw.zip
```

The bundle carries the Wave 352 local seal as parent. The external archive is only needed for the requested optional native refold. The portable delta contains the raw receipt manifest and compact complete and omission results. GitHub was read only.
