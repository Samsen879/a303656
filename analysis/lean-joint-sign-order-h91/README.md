# H91 joint sign-and-order certificates

The input is the two-address reduced-native menu from A303656 [PR #2733](https://github.com/Samsen879/a303656/pull/2733). Its [published verifier](https://raw.githubusercontent.com/Samsen879/a303656/8231a4e65ff68fb2f150643c8dc0288f5426e39d/analysis/h91-exact-order-sign-trie/verify.py) at commit `8231a4e65ff68fb2f150643c8dc0288f5426e39d` matched source SHA-256 `dcc87b3f6db70936b3629032ed97f491ba26aa8402a02e9f17dcbfd4dab182a0`. The pinned export includes the modulus, assigned residues, oriented exponents, intercepts, ordered signs, and both complete primary-order vectors.

The reusable theorem takes any finite menu of whole alternatives and any finite list of Boolean coordinate tests. Bit i of the intersection is set exactly when the same menu entry i passes every test. Filtering a duplicate-free list of addresses by a nonempty intersection provably counts each surviving address once. Multiple surviving bits are distinct witnesses for a single address.

On the pinned menu, Lean computes each signed local order by the exact gcd formula, proves that the published local tests agree with full exact order on both addresses, and checks these results.

| Intercept | Local masks at 29, 137, 293, 1187, 9 | Surviving joint witnesses |
| ---: | --- | --- |
| 9665807472 | 225, 30, 255, 255, 153 | none |
| 7487244648 | 225, 135, 255, 255, 153 | `(A,++)` and `(B,--)` |

These are **two joint witnesses at one surviving address**. The first four bits correspond to A and the next four to B, each in sign order `++,+-,-+,--`. A false certificate gives the failed intercept the other address's mask 135 at modulus 137 and claims terminal mask 129. This preserves the counts of all signs and of both order alternatives separately at every primary coordinate. The Lean checker rejects the false joint mask. The kernel also verifies that the failed intercept's `++` order, 3,130,119, properly divides both target orders.

## Replay

From a fresh extraction, use Lean 4.28.0 Std and Python 3.8 or newer.

```sh
LEAN=lean sh replay.sh
```

The script verifies hashes, compiles clean sources, audits theorem dependencies, accepts the original certificate and rejects the forged certificate. An independent Python standard-library replay checks the assigned residues, modular order conditions and the cap gcds at the supplied `p²`. To additionally compare the exact upstream source bytes and literal tables, run `python3 -IB oracle.py --upstream /path/to/verify.py`.

Lean checks the finite joint-mask logic and exact-order arithmetic for the supplied native coordinates. The independent Python calculation uses the published assigned residues as inputs.
