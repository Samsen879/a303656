# Exact boundary of the shared Pell divisor character family

Use the literal frozen orbit and its 672 positive divisors of gcd(E,S)=600836544 as in #1791. For each divisor j, strip all powers of 2 and 5 from the Pell coordinate Z_j, obtaining D_j. If frozen W has squarefree kernel h, then (h/D_j)=(5/D_j), independently of the phase.

There are 676 active split primes other than 5 through 504820 (last: 504817). Their 672-entry character rows over F2 have rank 671. The row at 5 raises the rank to 672. The unique 336-bit-selection witness annihilates all 676 active rows and pairs to 1 with the row at 5. By reciprocity, any genuine frozen W that is a sum of two squares has at least one squarefree-kernel prime greater than 504820. Prime 5 cannot divide the literal W (it is 4 mod 5).

The next active split prime, 504821, evaluates to 1 on the unique witness. Therefore the one-character obstruction cannot be extended even one more active prime within this exact 672-generator family; changing the mask alone cannot help. This sharp boundary is not a bound on other generators, phase-conditioned rows, or the integer problem itself.

Run `python3 -I -B verify.py`. The code generates all active primes using exact cyclic Pell coset membership and computes every character from separate modular Pell powers, then exhausts the binary rank. No Pell coordinate or enormous product is materialized. The frozen record remains 9 positive controls, 47 negative controls and e=73 as in #1717; no tenth positive. Depends on #1717, #1751, #1791.