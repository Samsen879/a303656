# A303656: strict all-43 refund above the actual asymptotic bound

For actual integers in the window X<n≤2X the exception proportion for the original equation has limsup **<224.201827084073 ppm**. Per fixed slice mod 216 the sharp uniform upper bounds proved here are **225.001625411569 ppm** for even residues and **226.886806759915 ppm** for odd residues. The worst slices are still 71 and 179. The improvement over #1529 is 0.000200215105 ppm. It is not a pointwise representation or zero-density result.

This is an asymptotic result only. The separate Pro candidate effective finite-start proof is not included or asserted here. We use the exact unchanged [#1529 baseline](https://github.com/Samsen879/a303656/pull/1529) and the existing #208/#212 actual-integer bridge. The #1592 exact score input is compared byte for byte with pinned head 27496280c675f3af9ed72a1aeb078505c6a8a8a2; SHA256 7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8. #1529 uses mod 43 for support/variance but does not deduct the Jensen slack. We deduct from the original unrefunded score exactly once. See all43-proof.md, projection-gate.md and independent-audit.md.

Root rebuilt all 36 projection-marker minima (124,960 states per phase) with a separate exact C++ implementation and re-enumerated all 695,533,608 physical slice-address occurrences without using the delivered Pro code. The independent Codex lane additionally rechecked the support/variance gates and all physical addresses.

```sh
g++ -O3 -std=c++17 marker.cpp -o marker && ./marker
OPENBLAS_NUM_THREADS=1 python3 -I -B replay.py
```

The replay uses NumPy for bounded integer grids; final score arithmetic is exact. Controls do not replace the analytical zero-event transfer.