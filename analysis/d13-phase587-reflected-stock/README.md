# Close the original D13 phase-587 reflected stock branch

This closes the original j=1, signed key (443713,17), state-1 owner-31 singleton with T²=587 mod4297, exact upper depth two at 53, and both radicands square units at 47. Other scopes stay open.

The exact two-center geometry of [#3489](https://github.com/Samsen879/a303656/pull/3489) partitions the paired interiors into 1,315,953,450 and 1,315,953,591 factors. The original phase-587 physical fringes add 739 and 593 literal addresses, respectively. The verifier checks the original directed cuts, computes the phase-587 products with affine reflection, and independently checks 41,441 original paired terms using separate CRT lists. Phase 418 was used only for bounded controls; it is already covered by #3485.

Cold-replay result: 2,631,908,373 factors, 1,332 unpaired addresses, gcd 1 with the pinned owner-31 stock. The exact modular product is in result.json; its lowercase-hex SHA-256 without a newline is dbfd5cca67a478fa82778b6cafacae51fde126045a106bf552f2bda165f80925. This removes one more fiber from the specified depth-two and 47-unit branch.

## Offline replay

Put the six immutable GitHub sources from INPUTS.txt (by basename) inside inputs/ next to these source files. The checker authenticates every source by SHA-256 and requires g++/GMP.

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py

The result and the literal fringe list must match byte for byte.
