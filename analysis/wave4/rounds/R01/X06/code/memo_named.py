"""Independently test the named numerical examples, within the memo's scope."""
from itertools import combinations_with_replacement, product
from math import isqrt
import sys


def first_missing():
    limit=535903
    represented=bytearray(limit+1)
    squares=[n*n for n in range(isqrt(limit)+1)]
    for i,x in enumerate(squares):
        for y in squares[i:]:
            n=x+y
            if n>limit:
                break
            represented[n]=1
    for _ in range(2):
        previous=represented[:]
        for power in (1<<k for k in range(limit.bit_length())):
            for index,known in enumerate(previous[:limit+1-power],power):
                if known:
                    represented[index]=1
    assert represented.find(0,2)==535903
    print("S3 first Platt–Trudgian exception through 535903 reproduced")


def named_residuals():
    seed,target=1151121374334,18836421387
    limit=isqrt(seed)
    flags=bytearray(b"\1")*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p]=bytes((limit-p*p)//p+1)
    primes=[p for p in range(2,limit+1) if flags[p]]
    def obstructed(n):
        if n==0:
            return False
        for p in primes:
            if p*p>n:
                break
            parity=0
            while n%p==0:
                n//=p
                parity^=1
            if p%4==3 and parity:
                return True
        return n%4==3
    powers=[0]+[1<<k for k in range(seed.bit_length())]
    pairs=[seed-a-b for a,b in combinations_with_replacement(powers,2) if a+b<=seed]
    sun=[target-(1<<a)-5*(1<<b) for a,b in product(range(35),repeat=2)
         if (1<<a)+5*(1<<b)<=target]
    assert len(pairs)==898 and len(sun)==1116
    assert all(map(obstructed,pairs)) and all(map(obstructed,sun))
    assert 70584**2+317964**2+1+5**12==106327346978
    assert 85233**2+410247**2+3**17+5**5==175696408586
    print("S3 898 seed choices, 1116 Sun (iii) endpoint choices, two high explicit representations")


if __name__=="__main__":
    globals()[sys.argv[1]]()
