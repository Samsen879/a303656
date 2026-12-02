# Exact symmetric-six parabolic trace for the native p=1009 origin arithmetic

For the raw original Kloosterman trace K_x, Sym^6 has character K_x^6−5pK_x^4+6p²K_x²−p³. Its parabolic trace subtracts the one boundary eigenvalue at zero; the local dimensions and purity are the standard symmetric-power input from [Fu and Wan](https://arxiv.org/abs/math/0409372). The resulting character sum is a rational integer by cyclotomic Galois invariance. The rank-two weight-seven trace bound is 2p^(7/2), smaller than half the product of the two certified auxiliary primes. Consequently the exact CRT result is 12756554930=12530p².

The standard parabolic determinant p^7 becomes p after removing the internal p^3 twist on each eigenvalue. With the final p^-1 twist, the corresponding polynomial is 1−12530*T/p²+T²/p, and its values at -1 and +1 have exact 2-adic lengths 2 and 5. The combinatorial occurrence count is separately reproduced for the trivial and symmetric-six summands of the eight literal 18-fold tensors.

Replay: `python3 -I -B check.py`. This proves the exact main-origin arithmetic input, not that the entire indicated block injects into the original global compact fibre; the specialization and supported quotient map remain separate geometric checks. No signed-root absence is claimed.
