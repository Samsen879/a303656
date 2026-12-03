# Original fixed-$U$ $qp_3$, $j=9$, high-$s$ normal form

The receiver has $U$ tag 1694572635. The sector has positive trace,
negative lower square root, high $t$, and blocks 34 and 36 in $d$.
Keep the original closed height intervals for $e,k$. Put
$H=f_{34}f_{36}$, $g=3^{22610}$, $F=qp_3$, $C=f_{28}p_2$ and
$R=R_{\mathrm{stock}}/(qp_2p_3)$. Use the original $N=FPRC$, $\sigma$
and $A$. The exact reads are

$$
 ek=N,\quad d=He,\quad t=gk,\quad T=gk-13He>0,\quad L<0,\qquad
 L^2=\sigma-T^2,\quad M^2=L^2+52A,\quad v_3(L)=9.
$$

One may choose $M>0$ since $A>0$. The signed tags are
$e\bmod96\in\{1,17\}$.

## Proof

In this original $qp_3$ sector, $F\mid e$ and $\gcd(e,C)=1$.
Cancellation and the disjoint stock give $s=\gcd(e,P)\mid P$ and
$e=Fsu$ with $u\mid R$. The source's independent pure-$F$ exclusion
gives $u>1$ for a surviving original candidate. Every prime of $R$ is
at least $B=296728550909$ by the archived stock-floor certificate.

Write $E_U$ for the original upper endpoint. High-$s$ means
$s>\lfloor E_U/(FB^2)\rfloor=1588372$. Thus $Fsu\le E_U$ forces
$u<B^2$. If $u=ab$ with $a,b>1$, a prime of each factor divides $R$.
Both factors are at least $B$, even if those primes coincide. Hence
$u$ is prime. The single-factor bound is
$s\le\lfloor E_U/(FB)\rfloor=471315330545295571$.

For $E=Fs$, the remaining exact high-$s$ system uses the following data.

1. Choose $s\mid P$ in that high-$s$ interval and a prime $p\mid R_i$ for
   its unique owner $i\in\{29,30,31,32,33,35\}$. The block order gives
   $p\equiv1\pmod{O_i}$.
2. Require $\max(B,\lceil E_L/E\rceil)\le p\le\lfloor E_U/E\rfloor<B^2$.
   Put $e=Ep$, $k=(P/s)(R/p)C$. Check the original $k$-cut,
   the signs, both exact square equations and exact depth, together
   with any other upstream candidate conditions.
3. For tag 1 and tag 17 respectively, $e\bmod 3^{19}$ is
   390121420 and 772140047. The exact lower square and $v_3(L)=9$
   imply $gk=0\pmod{3^{19}}$ and $L^2=3^{18}\pmod{3^{19}}$.
   The checker tests the two roots and their units directly. For the same
   mod-3 sign, the difference of two roots multiplied by their unit sum
   vanishes modulo $3^{19}$, so the root is unique. If $r_\phi$ is the
   signed target modulo $Q=32\cdot3^{19}$, then
   $p\equiv E^{-1}r_\phi\pmod Q$ since the sign implies $E$ is a unit
   at 2 and 3. The exact CRT compatibility condition with the owner order
   is $Fs\equiv r_\phi\pmod{\gcd(Q,O_i)}$. Height, stock membership and
   squares remain separate tests.

| Owner | Order | Shared modulus | $s$ for tag 1 | $s$ for tag 17 |
| --- | ---: | ---: | ---: | ---: |
| 29 | 2448 | 144 | 49 | 113 |
| 30 | 2736 | 144 | 49 | 113 |
| 31 | 5168 | 16 | 1 | 1 |
| 32 | 7344 | 432 | 49 | 113 |
| 33 | 8208 | 432 | 49 | 113 |
| 35 | 46512 | 144 | 49 | 113 |

The quotient is exact by multiplication. Conversely, the divisibilities
reconstruct $ek=N$, $\gcd(e,P)=s$ and the original row when the exact
reads and the upstream obligations are supplied. Primality gives an
owner in the stock product. Pairwise coprimality gives uniqueness.

## Replay boundary

- Lean proves both directions of the exact quotient-and-square
  interface. StockFacts carries the prime floor and the consequences of
  owner order. The forward direction takes the pure-$F$ exclusion as an
  explicit premise. An extra predicate carries upstream original
  candidate conditions. The native phase predicate can be instantiated
  with ScopeEntry.signedPhase9. Its derivation from the exact lower
  square is the ordinary argument above.
- The Python stdlib checker verifies the pinned input bytes,
  reconstructs the receiver, $N$, split multiplicities, the two
  height cuts and the signed roots. It checks each reduced stock divides
  $\Phi_{O_i}(3)$ and is coprime to $O_i$. For one of its prime divisors,
  $X^{O_i}-1$ is squarefree modulo the prime, so a root of its
  $O_i$-th cyclotomic factor cannot be a root of a factor with proper
  divisor order. This gives the exact order.
- The floor's progression products and the pure-$F$ exclusion are
  inherited from the pinned caps archive and its predecessors.
  High-$s$ one-prime exclusion remains open.
- The archived adverse control is an in-height divisor with exact
  $ek=N$, $u=1$, tag 17, and $s=137213152757453504378975397521$.
  It passes the local $j=2$ residue and both exact radicands lie
  strictly between consecutive squares. It tests the need for source
  eligibility before applying the nonpure premise. The separate
  synthetic high-$s$ Lean row has $e=385$, $k=247$, $p=11$ and exact
  signed depth-nine squares. Changing its upper constant rejects the
  witness. The example $121=11^2$ tests the strict prime-square boundary.

The [original caps source bundled in #2691](https://github.com/Samsen879/a303656/pull/2691)
contains the order-caps archive at head
34e9a45740dab59c18303239e30d568f2b555aa5. The [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supplies the independent source pins and original $e$ bounds. The
[#3021 proof](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/PROOF.md)
gives the signed transfer in the low-$s$ setting.

## Cold replay

In an empty directory apply D13-source-coverage-audit.patch
(SHA-256 21bc84fe5faa6fc94a6127b48b21b72cd07883bb39990f5f7de80c6bb955353c)
and then this patch. Use Lean 4.28.0, release commit
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. Set LEAN to the versioned
binary if necessary.

~~~sh
git apply /path/to/D13-source-coverage-audit.patch
git apply /path/to/D13-high-s-one-prime.patch
bash replay-high-s.sh /path/to/D13_fixed_U_mixed_q_order_caps.zip /path/to/handoff.json
~~~
