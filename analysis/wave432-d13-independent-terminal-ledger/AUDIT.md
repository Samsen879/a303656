# Independent audit of the D13 two-key terminal ledger

Audit targets the exact [#3153 head](https://github.com/Samsen879/a303656/commit/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43), with [#3144](https://github.com/Samsen879/a303656/commit/b3031fab2bbddced4ebc673fb05d6ef6567f410f), independent [Wave 431 #3151](https://github.com/Samsen879/a303656/commit/5ec70b6f2d198701d48dd7446727927bebdb0e98), and [scope bridge #3152](https://github.com/Samsen879/a303656/commit/5a4da8c41a7c1e5bb671d31b12aaf0ac789db3f3).

It verifies 32 blob IDs and four byte-exact rehydrated JSON values, connects the original 74→54→53→50→38 prefix to the signed 38→2→0 ledger, reconstructs all 16 chunk geometries and base counts for (1,1), and independently checks the true mod-239 positive witness on the last short tail and the depth-one mod-17 adverse witness for (17,17). The 6,327 and 8,245 terminal-first-stock candidates were all individually checked against block 31; all 14,572 gcds are 1. Both signed projections and the combined receipt agree byte-for-byte. This audit uses the sealed terminal index sets; it does not rerun the full native C++ enumeration or prove the broader SourceCoverage premise.

To replay with the pinned named originals and prior auditor scripts in the assembled evidence root:

```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B A303656_Wave432.py ASSEMBLED_EVIDENCE_ROOT | cmp ROOT_REPLAY.txt -
```

The checker pins the dependency files itself. The verdict is only for the original receiver 1694572635, fixed U, low s, j=9, signed stock and height scope. Do not generalize it to unrestricted D13.
