# Signed stock CRT and physical windows

This Lean 4.28.0 module transfers the arithmetic of Q6c §§3 and 8 to an
independent small stock. The source note has SHA-256
`ed1e1d1da3e0894110b865b90d6621c6dc7087389b69d736f6b910fb2574f220`
(`A303656_Q6c_research.md`). The module imports the existing, unchanged
`ClippedCRT.lean` and uses no Mathlib.

## Statements

- `peel_prime_power` peels the minimum of the two supplied exact local
  exponents. Each residual exponent loses that minimum and the stock exponent
  loses twice that minimum. `peel_form` scales the product by $c^2$
  and the trace and endpoint by $c$. Given a normalized trace unit,
  `peeled_trace_gcd` identifies $c^2$ with the raw trace-square/stock gcd.
- `stock_forward` takes actual block divisibilities $J\mid d,K\mid t$
  and an inverse of $T=t-13d$ modulo both squared blocks. It proves the
  paired classes $V\equiv+(T+26Si)\pmod{J^2}$ and
  $V\equiv-(T+26Si)\pmod{K^2}$, for $S=dt,V=t+13d$. The period
  is the lcm of the squared blocks, equal to $$JK$^2$ for nonnegative
  coprime blocks. No primality of the blocks is required.
- `all_scaled_lifts` is an iff between list membership and simultaneous
  satisfaction of both stock classes and the signed closed raw window. It uses
  the exact ceiling and floor after dividing the raw bounds by $c>0$.
  The class can be supplied by any verified common root. The list theorem
  preserves every lift without duplication, including when the period is one.
- In `Strong` the plus sign places $V-T$ at depth at least $s$;
  the minus sign places $V+T$ at depth at least $s$.
  If $3^\delta\Vert T$ and $s>\delta$, `weak_depth` proves that
  the other factor has depth exactly $\delta$.
  In one fixed ordered allocation and one fixed sign, any two such points
  differ by a multiple of `lcm(stockPeriod, 3^s)`. A closed normalized
  window with upper minus lower strictly below that spacing has at most one.
- For exact recovery, $E=V^2-T^2-52S$. Both block moduli divide $E$.
  The 3-adic gate gives $3^{s+\delta}\mid E$ if this power also divides
  $52S$. If $A\le T^2\le B$ and $A+52S\le V^2\le B+52S$,
  then $|E|\le B-A$. If this error bound is strictly less than the
  lcm of the two precisions, $E=0$. With $0<T<V$ and literal
  $26\mid V-T, 2\mid V+T$, the exact factors follow.
  `recover_exact_stock` also recovers the normalized block gcds and
  factor quotient when the two block coefficients are units and
  $S=JKN$ with $N$ coprime to $JK$.

The window, allocation, inverse and depth facts are theorem inputs. In
particular, the forward implication from supplied peeled coordinates and a
trace unit leaves the unrestricted Q6c raw gcd classification external.
The strong branch must be justified by the actual designated factor, or
checked locally as a necessary filter. Combining local conditions with a
spacing bound proves uniqueness only. Exact S-side recovery additionally
checks the residual and integer divisibilities. The A-side radicand, the
original two-square and circle predicates, allocation completeness over the
archived input, and the frozen numerical certificates are outside this module.

## Independent controls

Raw $H=1715=35\cdot49=5\cdot7^3$; both genuine factorizations have raw
7-depths $(1,2)$. The common peel is $c=7$, so the still noncoprime
pair $c,H_1$ has gcd 7. The normalized split $5,7$ has squared
CRT period 1225. Both examples use $S_1=252315$, $s=3$, and
$\delta=1$.

| Branch | Raw V window | Peeled stock lifts | Correct sign survivor |
|---|---|---|---|
| Plus | [15394, 26011] | 2399, 3624 | 3624 |
| Minus | [109138, 119755] | 15791, 17016 | 17016 |

The wrong sign is empty in each original toy window. A signed modulus-one
case includes zero and both clipped signed endpoints. A weakened check admitting
the shallow sign alone falsely accepts 7299 at the required deep precision.
In a widened plus window, 863574 passes the stock, strong, weak and 26/2
gates, but $E=745746920100\ne0$ despite the modulus 99225 dividing it.

## Replay

With Lean 4.28.0 on PATH (or elan using the included `lean-toolchain`):

```sh
sh replay.sh
```

The script verifies file hashes, builds from sources in a fresh temporary
directory and checks declaration-level axioms. Numerical controls use kernel
`decide`. The proof and controls use only `propext`, `Classical.choice`
and `Quot.sound` where these are needed.
