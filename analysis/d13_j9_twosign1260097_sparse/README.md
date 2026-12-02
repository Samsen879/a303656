# Fixed-U D13 j=9, both original signs at s=1260097

This delta closes precisely ((1260097,1)) and ((1260097,17))
at (j=9). It starts from the exact count-only shortlist in
[#3031, a3a57cd](https://github.com/Samsen879/a303656/commit/a3a57cd304f7408fdf56d6f6b37eea5b3f875337).
The fixed receiver is 1694572635.

| Key | Signed projected addresses | Pre-final count | After 7 and 13 | Exact stock divisors |
|---|---:|---:|---:|---:|
| (1260097,1) | 778,030,035 | 12,507 | 9,948 | 0 |
| (1260097,17) | 778,030,035 | 12,653 | 10,013 | 0 |

Each sign has four live bands with different literal endpoints.
All surviving orientations use the two distinct blocks (31,33).
Every one of the 19,961 final products has gcd 1 with both
authenticated stocks and a nonzero remainder against their
exact product. This exhausts the actual allocations of both keys.

There is one CRT wheel for the common denominator. The exact
pre-final sum is 25,160, below the 30,000 cap. Before stock work,
the code rebuilds the true signed bands, checks all allocations
and fixed local gates, and reproduces both archived counts.
No native addresses are enumerated.

The controls include in-height gate-passing points for both signs
that fail the literal original (N/e) test. Each point fails the
opposite signed phase. Small direct physical residue checks agree
with the translated joins around each band opening and first hit.

## Replay

Collect the public files listed in [INPUTS.md](INPUTS.md).
Python 3.11+ with its standard library is sufficient.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp receipt.json -
```

[PROOF.md](PROOF.md) gives the phase and stock argument, the
separate unit checks at 17 and 19, and the original exact square
obligations. The replay preserves any nonunit receipt and uses
the literal (N/e) for an unresolved stock product. Both signs
have zero such products in this pinned run.
