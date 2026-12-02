# Complete signed fixed-U phase 47 by coprime-block interpolation

The original fixed receiver is 1694572635. Retain the positive-R trace,
negative-L, high-t bridge and the 192-bit complement sector with original
blocks 34 and 36 absent from k. Write

    H=f[34]f[36], e=N/k, d=H e, t=g k, g=3^22610.

The independently replayed bridge pins the original ordinary-height
interval [EL,EU], the actual relation e|N, and the two signed radicands

    L^2=sigma-(g k-13 H e)^2, M^2=L^2+52A.

It splits N into the prime f[28], a known part P, and a residual stock
R_stock with six pairwise coprime exact reduced blocks, indexed
29,30,31,32,33,35. Here the residue product modulus R_stock is distinct
from the positive source trace R=g k-13 H e. The prime f[28]>EU, so
every eligible e=s r with s|P and r|R_stock. The byte-pinned predecessor
excludes the r=1 case.

For an exact phase j=v3(L)=v3(M)=47, the original radicands give

    sigma-(13 H e)^2 = 3^94 mod 3^95.

The Hensel roots are both simple, since 13 H and e are units at 3.
There are exactly two roots modulo 3^95. Intersect with e=1 or 17 mod
96, then clip to [EL,EU]. The two original progressions each have
1,917,878,398 addresses and step 32*3^95. The verifier checks both
height endpoints of each of the two clipped progressions.

Compute their exact products separately modulo the six reduced
blocks. For each of the first five blocks use interpolation with
D=65,536, a full count of 29,264, and a tail of 32,894. For block 35
split the list into two consecutive halves of 958,939,199 terms,
using D=32,768, a full count of 29,264, and a tail of 16,447 in
each half. These are partitions of the same original progressions.
A single full-stock interpolation process was killed on the replay
host. The split worker avoids that larger integer convolution.

For D>=4 and c complete blocks, each nonzero integer denominator
used by the native interpolation has absolute value at most

    max(D,D^2/2+D/4,D/2+D(c-1)).

Indeed the right-shift denominators at a doubling from h to 2h are
in the range [(1-D)h,h+D(c_h-1)]. At intermediate stages h<=D/4
and c_h=2h+1, and at the final stage h=D/2, c_h=c. The left shift,
factorials and inverse scale add only integers of magnitude at most D.
The two chosen layouts give bounds 2,147,500,032 and 958,906,368,
both below the inherited least-residual-prime bound 4,230,241,393.
Thus all required inverses exist. The exact Lagrange shift and
no-carry integer convolution are documented in the nested proof,
with the exact same byte-pinned C++ source included here.

Every one of the fourteen computed products has unit gcd with its
assigned modulus. Multiply the two block-35 halves and combine the
six residues by CRT. The result is the actual modular product of
each original progression, and both products have unit gcd with
R_stock. Thus any literal candidate e in the layer would have r=1,
contradicting the predecessor. This closes the full phase, including
the branches without any block 22, 23 or 24, on exactly this bridge.

The checker reconstructs both original seven-row controls 1694572635
and 337744603 with ordinary height, both heads, signed Gaussian norms
and their difference, all 49 exact valuations and 42 inert checks.
It also verifies the genuine signed mixed negative at j=2, detects
its true p3 factor in the corresponding short product, and compares
a literal 20,493-term j=47 prefix to an independent Python integer
product. The previous large j=48, j=49 and p2*p3 scans are not re-run
by this entry. No new representation or unrestricted D=13 result
is claimed.

The SHA-256 hashes of the lowercase hexadecimal CRT residues, without
0x, are:

    side 1:  4310e745aa4a56d39c7354181aaa26b51ea24865c8335e8896431fceda525d87
    side 17: 0f463e392358cc90734d83370342ccef3fca3c71e2efa2782d448e038ed31bb5
