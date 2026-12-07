# Prime-pool handoff to X04

X02 recovered the full F1 pools by factoring `gcd(9^N−1,25^N−1)` and keeping prime factors `p > 3` with `p ≡ 3 (mod 4)`. The complete factorizations and exact `(ord_p 9, ord_p 25)` pairs are recorded under `data/F1-*/pool.json`. The independent checker verifies the factorizations by multiplication and trial division, and verifies each period by modular exponentiation.

At input discovery, the base tree and the remote Wave 4 refs exposed no X04 `instances.json`. The X04 task specifies historical base-2 and alpha-line encodings. X04 can compare the shared exponent-3465 prime candidates and periods using the exported F1-3465 pool, applying its historical filters separately. A match of exponent labels alone does not establish equality of the two instance definitions.

The X04 branch then published commit `52b47a0e8cd369716cb5ee2d290e2f1c071312e6`. Its alpha-line instance `analysis/wave4/codex/X04/instances/b_h3_3465.json` (Git blob `f312b6a70659ea19efba4ccca61b0958707e1a16`) contains 28 primes. Filtering its `(p,h3)` records by `pow(25,3465,p)==1` produces exactly the 18 X02 F1-3465 primes and agrees on all 18 stored `h3` values. The extra X04 primes and their `h5` values are

| p | h5 |
|---:|---:|
| 271 | 27 |
| 547 | 273 |
| 1051 | 525 |
| 2971 | 1485 |
| 3851 | 1925 |
| 4951 | 2475 |
| 10627 | 5313 |
| 24151 | 12075 |
| 25411 | 12705 |
| 347887 | 19327 |

The pinned X04 base-2 pools for 630 and 6930 have 19 and 31 primes. They share 9 of the 10 F1-315 primes and 16 of the 18 F1-3465 primes, respectively. Their modulus is a base-2 order, so the overlap does not validate either native two-dimensional pool.

Replay from the X02 checkout after fetching the X04 branch.

```sh
git fetch origin refs/heads/wave4/X04-unknown-instances
python3 - <<'PY'
import json
from subprocess import check_output

ref = "52b47a0e8cd369716cb5ee2d290e2f1c071312e6"
path = "analysis/wave4/codex/X04/instances/b_h3_3465.json"
x04 = json.loads(check_output(["git", "show", f"{ref}:{path}"]))
with open("analysis/wave4/codex/X02/data/F1-3465/pool.json") as stream:
    x02 = json.load(stream)
assert {p: h for p, h in x04["moduli"] if pow(25, 3465, p) == 1} == {
    int(p): h3 for p, (h3, h5) in x02["periods"].items()
}
PY
```
