# Fixed-U j=9 high-s owner 35, signed tag 1

This receipt excludes one further sector of the original fixed-U
one-prime complement, owner 35 with original $e\bmod96=1$.
It uses the inherited source-to-quotient implication, pure-stock
exclusion and prime floor $B=296728550909$. It keeps the signed
original cut, the exact quotient condition and both square
obligations used in the owner-35/tag-17 receipt.

## Frozen input and selection

The checker imports the exact prior inventory code. It reconstructs
the original $e,k$ heights, the stock split and the same 3,260
bounded known divisors. The ordered all-sector lane digest must be
5f4760dc3cbd6fad89712a00436b7f0031918a9e2bde226039898bfded38347b,
the exact digest in the prior receipt. There is a separate
digest of the 3,260 ordered divisors. The raw bound is
$1588372<s\le471315330545295571$.

The scheduler scores the eleven previously open sectors. For each
signed owner lane, it computes the small-modulus residue masks using
the frozen denominator cancellation. An empty mask gives zero visits.
For a wheel of period $D$ with sorted accepted offsets $B_0$ and
lane length $n=qD+r$, the predicted visits before the other masks
are exactly $q|B_0|+|\{b\in B_0:b<r\}|$. The score adds the primary
and alternate wheel visit counts. This estimates the index work
without walking these addresses or checking stock membership in the
other sectors. Ties are ordered by numeric owner and signed tag.

The minimum is owner 35, signed tag 1, with 14,851,112 primary
visits and 6,064,160 alternate visits. Its 274 raw lanes comprise
467,595,358 projected addresses. Each lane occurs in the receipt,
including those with zero survivors.

## Exhaustive audit

A genuine candidate in these lanes has an exact $e=Fsp$, $e k=N$
and prime $p\mid R_{35}$. Let $\ell$ be one of the frozen selector
primes below $B$, and remove the exact $\ell$-part $a$ of $E=Fs$
before inversion. Write $d=(E/a)p\bmod\ell$. The original
trace $T=gk-13He$ then satisfies
$Td=g(N/a)-13H(Ep)d\bmod\ell$. The primary test is the frozen
inverse calculation. The independent test uses the numerator
$w=g(N/a)-13H(Ep)d$ directly and tests

$$
\sigma d^2-w^2,\qquad (\sigma+52A)d^2-w^2
$$

as squares modulo $\ell$. The residue $d$ is nonzero for a real
prime in the prescribed range, so scaling by $d^2$ preserves both
square-residue conditions, including zero. The reduced denominator
is used even at a marked 17. These are necessary conditions on the
original square witnesses.

The primary wheel combines 11, 41 and 47 and visits full periods plus
a clipped tail. The independent path forms direct CRT idempotents for
23, 37 and 61, and visits each residue progression by its own step.
The two paths separately test the other masks. Replay compares the
local masks and the complete ordered surviving indices for every lane.

Exactly 5,278 addresses pass the necessary tests. The checker takes
each surviving integer's gcd with the pinned reduced $R_{35}$ and
gets 1 for every address. It also compares a rolling modular fold
with the residue of the direct integer product, and obtains gcd 1.
A genuine remaining prime would be a nonunit in both checks.

The receipt binds each original lane and both the global and per-lane
ordered survivor lists. It records the digest after removing the
actual last survivor $s=85063271233,\ j=2826,\
p=1643445092793051073$. The omission changes the digest even though
unit gcd would persist. The positive local control uses
$s=1886881,\ j=126667,\ p=72559523937950942853601$. It meets the
projected tag-1, height, order and square-residue constraints, while
its exact quotient and stock membership fail. The separate original
$j=2$ exact-quotient control still fails both integer-square tests.

The open sectors are tags 1 and 17 for each of owners 29, 30, 31,
32 and 33. Owner 35, tag 17 retains its prior independently verified
receipt. For the original stock and height provenance see the
[archived caps source](https://github.com/Samsen879/a303656/pull/2691)
and [exact height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Cold replay

This patch uses Python 3.9 or newer and the standard library.
The two predecessor source files retain their exact byte hashes.
In a clean directory apply just the needed files and then the new
patch.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply /path/to/D13-high-s-owner35-tag1.patch
bash replay-owner35-tag1.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Use --estimate-only on audit_next_sector.py for the scheduler alone.
The standard replay regenerates the exact modular residue and canonical
per-lane receipt and compares it byte-for-byte with the supplied receipt.
