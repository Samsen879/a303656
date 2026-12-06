# Paired A/B half-trace obstruction and finite split-prime census

Complements #755. On the actual frozen orbit, p=2959609 at k=36906 divides A exactly once. The four half-trace tests are (1,1), (1,1), (1,1), (1081532,1878077) with exponent 2u and u=(p-1)/8; the last values square to -1. The phase repeats mod 123317 and exact valuation persists mod p*123317. The inverse target at k=48020 is also odd valuation. The B control was p=6039289.

The exact census through 15,000,000 uses all primes split in both the Pell field and Gaussian integers. A p congruent to 5 mod 8, or any p with a nontrivial 2-power mask for 2, cannot fail two consecutive tests by w[j-1]=2*y[j]*w[j]. The remaining 40,247 primes and 523 oriented target phases are checked via exact subgroup membership at each of four depths. Counts of oriented failed paths are 30,10,4,0; counts of distinct primes are 15,5,2,0. In particular exactly the two A/B primes permit three failures at this scale. Ignoring the frozen ancestry condition leaves two false four-failure phases at the B prime.

Replay: `python -m pip install sympy`, then `python verify.py`. All arithmetic over the finite fields is exact. This is a local-block result only, not a general bound at larger primes, a result for primes inert in the Pell field, or a certificate for the full tenth offset.
