# Frozen H91 Gaussian-norm chart obstructions

See [proof and exact scope](PROOF.md). Reproduce with `sha256sum -c SHA256SUMS` and `python3 -I -B verify_h91.py`. The verifier checks the frozen nine identities, all 47 negative gates and the exact e=73 residue, all 20 power-chart obstructions, and the rank-zero translated +25 calculation.

[Finite-menu note](FINITE_MENU.md) is a separate existential corollary using Zannier's geometric Hilbert irreducibility theorem; it is not implemented by the checker. These statements exclude rational parametrizations, not pointwise norm solutions, and do not produce a tenth witness. Original transfer ZIP SHA-256 `ea051d64a1ddf67e4bed3419bad535152ab9c0185f4a9c74280e962fbf2123ef`.
