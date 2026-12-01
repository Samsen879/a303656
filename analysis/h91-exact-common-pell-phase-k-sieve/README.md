# Joint phase sieve for fixed-k H91 norm charts

Write F_k(q)=1+4k−k²+(20k−4)q. We test the integer equation B²=F_k(Z²) on the genuine orbit X+Z√250=(39480499+2496966√250)^n. This is the full integer Pell orbit up to signs; the elementary unit reduction is given in #2215.

At primes 13 and 31, the two values of Z² occur according as 3 divides n or not; the nonzero values are 3 and 19 respectively. At primes 19 and 41, the two values occur according as 2 divides n or not; the nonzero values are 6 and 10. Requiring the same phase for each prime pair leaves 198 of 403 classes and 381 of 779 classes respectively. The two phase conditions combine freely modulo 6, and CRT on k combines the two independent prime pairs. Thus exactly 75438 of 313937 k classes pass this four-prime necessary sieve; 238499 whole k classes are excluded from having an integer Pell point. For example k≡12 passes each prime separately but the common phase fails in each pair.

The frozen E,S are both divisible by 6, so the other phases are unavailable. Only 23562 k classes pass the corresponding fixed-zero-phase sieve on the frozen progression. Passing a sieve is not a global solution.

The certificate also constructs an exact nonzero two-square norm at the actual *unrestricted* Pell input n=8 and three distinct fixed charts from its Gaussian coordinates. Their classes modulo 313937 are 193827, 73374 and 279256. The first two cannot meet the frozen orbit, by 13. The third passes the four-prime frozen panel but is vetoed by 17: Z=0 mod 17 throughout the frozen orbit, where the chart requires B²≡5. Thus these genuine nonfrozen Pell norms are controls, not a tenth frozen witness.

Run `python3 -I check.py` with the Python standard library. The exact Gaussian identities, phases and frozen controls are all checked without primality assumptions on the norm.
