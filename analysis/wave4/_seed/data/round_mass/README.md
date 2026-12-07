# Planning census: round masses (heuristic data, not a certificate)

Produced by the planning session on 2026-12-07 to size the lane-A bet. See
dossier §4.

| File | What |
|---|---|
| `round_mass.py` | Inert `p ≤ X`: `h3, h5, H_p`, `top(p)` = largest prime factor of `h3·h5`. Round masses with crude weights `1/H_p` and `1/p`. Usage: `python3 round_mass.py 10000000` (needs numpy; about 3 s). |
| `round_mass_crude_1e6.json`, `round_mass_crude_1e7.json` | Outputs at `X = 10⁶` and `10⁷`. |
| `round_mass_exact.py` | Same rounds, with **exact** largest-fibre weights `w_p^c` for `p ≤ PEXACT` (cyclic FFT of length `p`) and crude `1/H_p` above. Usage: `python3 round_mass_exact.py 10000000 30000` (about 40 s). |
| `round_mass_exact_1e7_p30000.json` | Output used in the dossier §4 table (per class: first moment, sum of squares, tails, head mass, largest rounds). |
| `smooth_rounds.py`, `smooth_rounds_1e7.txt` | Primes `≤ 10⁷` in rounds `ℓ = 3, 5, 7`, listed as `(p, h3, h5)` (first 25 per round printed). Needs sympy. |

Caveats:

- `X` is finite.
- Above `PEXACT` the weights are upper bounds.
- The sum of squared round masses equals `Σ E[α_k²]` only if traces of distinct
  primes are nearly independent (obstacle O1).
- Codex X05 extends this census to `10⁹`, with both coordinate orders.
