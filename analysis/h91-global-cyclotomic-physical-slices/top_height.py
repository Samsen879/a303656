from math import gcd, isqrt, prod
from pathlib import Path
import re

E,S=map(int,re.findall(r'const Z [ES]\("([0-9]+)"\);',
                       Path("physical.cpp").read_text()))
g=gcd(E,S)
d=S//(657*g*275)
ps=(13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
    107,109,113,127,131,137,151,163,167,173,179,181,193,211,227,
    233,239,251,263,271,281,283,293,307,313,331,347,359,367,379,
    419,431,439,443,463,467,479,487,503,547,563,587,593,643,
    739,751,787,839,991,1051,1187,1423,1447,1451,1459,1543,
    1747,1879,2011,2083,2143,2179,2203,2243,2467,2539,3011,
    4007,4243,4259,17923)
assert S==657*g*275*d and d==prod(ps) and len(set(ps))==89
assert all(all(p%i for i in range(2,isqrt(p)+1)) for p in ps)
phi=prod(p-1 for p in ps)
assert phi.bit_length()==754 and 450*phi>2**762
