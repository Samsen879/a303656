# E3 cubic transfer on actual minus owners

The complete receiver is \(U\) of tag 1694572635. The frozen main is
`21ca85cc4eb2058ea165ceedabeb60425532a54d\), and the published original
receipt is [#3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
All five public source blobs are pinned by bytes in `sources.json\).

Write \(j=3^{22609},\,g=3j,\,B=3^{92378}\),
\(A=(B-g)/2,\ S=(B+g)/2,\ A_0=A/g,\ F=f_{34},\ G=f_{36},\
N=S/(gFG)\). In the original quotient \(r=q/(2F)\mid A_0N\), recover
\(\alpha=\gcd(A_0,r),\ z=\gcd(N,r),\ \beta=A_0/\alpha,\ K=N/z\).
Thus \(\alpha\beta=A_0\), \(Kz=N\), and these are literal integer
owners. The two ordinary slots take

| Slot | Axes \((a,b,d,t)\) | Stocks \((e,k)\) |
|---|---|---|
| \(F,\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) |
| \(G,\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) |

The fixed complete \(U\) carries the ordinary height, its two heads,
the 49 valuation checks and the 42 inert checks. All putative
original points also retain \(ab=A,\ dt=S,\ ek=N\), the original
\(F\) head \(K\equiv1\bmod96\), the two signed physical intervals,
\(T>0\), the original Gaussian inverse, and the lower circle
and both exact square differences.

## Exact local projections and the joint test

Use \(E_3=\Phi_{48}(3)=97\cdot577\cdot769\), and let \(p\) be
one of these primes. Each occurs precisely once in the actual
\(N\) and is coprime to \(26AgFG\). Thus exactly one plus axis
vanishes modulo \(p\), and both minus axes are units.

Let \(y\) be the unit plus coordinate in \(F\). If \(p\mid K\),
\(y=gF(N/p)/(K/p)\bmod p\). Otherwise \(y=GK\bmod p\).
The original plus energy term \(169d^2+t^2\) is \(x^2\bmod p\).
When \(p\mid K\), \(x=13y\) on \(F\) and \(x=y\) on \(G\).
When \(p\nmid K\), the weights are reversed. For the given real
slot let \(E_\sigma(\beta)=169a^2+b^2\bmod p\), using
\(\alpha=A_0/\beta\) in the field and the literal table above.
The exact joint condition is
\[
 E_\sigma(\beta)+x^2\equiv26U\pmod p .
\]

The plus-only projection asks for some unit \(\beta\), and gives
the four beta residues when it passes the selected E3 signals.
The minus-only projection asks for some unit active \(x\);
this is equivalent to \(26U-E_\sigma(\beta)\) being a nonzero
square. For a fixed proper mask \(m=\gcd(K,E_3)\), either
square root then gives a unit owner address for \(K/m\bmod p\).
For a prime outside \(m\) the map is multiplication by a unit,
and for a prime inside \(m\) it is inversion followed by
unit multiplication, using the exact \(K/p\) division.
The three separate addresses combine by CRT, and the
previous \(K\) phase and head congruences have coprime moduli.
This is a local projection with the literal mask, and leaves
ordinary stock membership and the physical cuts as separate gates.

## Cubic invariant of actual stock transfers

Write \(\mathcal B_{p,\sigma}(K)\) for the plus-only beta set,
and \(\chi_p(x)=x^{(p-1)/3}\bmod p\).
The allowed set is invariant under \(\beta\mapsto-\beta\)
and has four elements for the two true plus controls.
Since \(p\equiv1\bmod6\), each opposite pair has the same
cubic character. Thus \(\mathcal C_{p,\sigma}(K)=
\chi_p(\mathcal B_{p,\sigma}(K))\) has at most two elements.

An actual transfer from the fixed owners
\((\alpha_0,\beta_0)\) uses \(u\mid\alpha_0,\ v\mid\beta_0\)
and assigns \(\beta_1=\beta_0u/v,\ \alpha_1=\alpha_0v/u\).
The following is necessary for an original point using the
same literal plus \(K\):
\[
 \chi_p(u/v)\ \in\
 \mathcal C_{p,\sigma}(K)\,\chi_p(\beta_0)^{-1}.
\]
This transfer condition holds for all ordinary factors satisfying
the exact division, including unknown factors. It applies whenever
the transferred axes also meet the original phase and cuts.
A cube-neutral transfer at an obstructing prime therefore leaves
the obstruction intact. Requiring the exact beta address
remains stronger than this character condition.

## Native mixed cases and scope

Use the exact E3 plus controls with \(m=443713=577\cdot769\) on \(F\)
and \(m=577\) on \(G\). At \(p=577\) their allowed beta cubes
are respectively \(\{363\}\) and \(\{213\}\).

- **\(F\) raw pair.** Use
  \(\alpha=(b_{\rm anchor}/g)\,668356/1199641\), with the
  divisions checked against the two actual source owners.
  Its beta residue is 387 at 577 and has cube 213.
  The plus and minus owners separately pass all three E3 projections.
  Their paired 577 lane fails: the actual \(K/577\) address is
  575 and the minus owner permits 233 or 344.
  The literal raw pair has both physical cuts, Gaussian integrality,
  \(ek=N\), and both heads for its reconstructed receiver.
  Its fixed-energy difference has exact 3-valuation 4.
  The whole-owner transfer removing \(\Phi_{34884}(3)\)
  from beta and adding \(\Phi_{11628}(3)\Phi_{23256}(3)\)
  is an actual distinct stock pair. Both transferred integers
  are \(1\bmod E_3\), the phase and physical controls still
  pass at the same stated precision, and the joint obstruction
  persists.

- **\(G\) residue-changing transfer.** Two actual minus owners
  at the same literal \(K\) have beta residues 526 and 94
  at 577. Both pass the separate E3 projections at every prime.
  Their actual stock transfer ratio is
  \(1920824407103/1900434014834\), with numerator and denominator
  dividing the opposite original owners. It is 281 modulo 577,
  a cube. Both beta cubes stay 363, outside the required
  class 213. This is an exclusion even though the exact beta
  residues change. The reconstructed receivers of these two
  raw models have 64-heads 17 and 43. Their fixed-energy
  differences have exact 3-valuations 8 and 4.

- **Exact-address boundary.** Another actual \(G\) pair passes
  both projections and all three allowed cubic character sets.
  At 577 its beta residue is 317, outside the four exact
  beta addresses. The cubic transfer rule cannot exclude this
  pair, and the exact joint address does. Its reconstructed
  receiver has 64-head 11.

All these models have actual integer factors, their stated
original two physical cuts, literal \(ek=N\), Gaussian integrality,
and the two original square differences. Their own complete
receivers differ from the fixed \(U\). The 3-adic depths stated
here are finite controls and leave the full \(j^2\) test and
the remaining ordinary zero-phase classes open.

## Offline replay

Use the five byte-pinned inputs in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only the Python standard library is used. The replay regenerates
the three exact field selectors, all local projections of the
ordinary paired controls, and both literal owner transfers.
