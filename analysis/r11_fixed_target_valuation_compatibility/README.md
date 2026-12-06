# Exact fixed-target compatibility for multiple native odd valuations

For n=3814724065406 the same target has exact inert valuations (1,3,1) at witnesses (7,7,11) for native shifts (78206,390868,1953854) corresponding to (c,d)=(4,7),(5,8),(6,9). All remainders are positive. This is a three-label statement and not a full cover at this n.

For any fixed finite list of native shifts s_i and prescribed positive odd valuations e_i at assigned primes, impose the following independently at each prime p. Let E be the maximum required exponent for that prime and pick s_* attaining it. Write n=s_*+p^E t mod p^(E+1).
- A shallower row e_i<E has exactly that valuation if and only if v_p(s_i-s_*)=e_i, including the usual infinite value at zero.
- A row e_i=E needs s_i=s_* mod p^E and excludes the digit (s_i-s_*)/p^E mod p, including 0 from the anchor.
- If n=a mod B is additionally prescribed, intersect with it at the common p-depth; when B specifies more digits, retain those higher prescribed digits unchanged.

These facts follow immediately from n-s_i=(n-s_*)-(s_i-s_*). A compatible choice at each prime forms a single actual target class by CRT. Taking n larger than all shifts makes every remainder positive. At a prime p>=7 and at most three rows, if the last digit is not constrained, three forbidden digits cannot fill the final fibre.

Three consecutive diagonal labels 3^(c+i)+5^(d+i) cannot all share a witness p>=7: for x=3^c,y=5^d, their two consecutive differences impose 2x+4y=6x+20y=0 mod p. The coefficient determinant is 16, and x,y are units. The original witness therefore uses a genuinely two-prime assignment, with two different depths at the shared prime.

The attached exact check uses Q=27*2^6 and holds n=s_0 mod Q as in the native progression of [#228](https://github.com/Samsen879/a303656/pull/228). It counts 60 CRT classes modulo 502020288. Changing the first row to exponent 3 makes the shared 7-adic fibre empty, as the first two shifts differ by 42 mod 49. The distinct target 4531393885118 is in the same coarser Q*7³*11² class and same actual window 5^18<n<2*5^18. Its middle remainder has even valuation 4 and equals 2128707²+49²; other two odd witnesses persist. This tests exactly why coarse divisibility alone does not encode a negative two-square condition.

Run `python3 verify.py` with assertions on. Nothing here transfers a full free-phase covering cost to a fixed target.
