from itertools import combinations
from math import isqrt

X, Y = 2**18, 128
M = 2*X//9
prime = bytearray(b"\1")*(M+1)
prime[:2] = b"\0\0"
for p in range(2,isqrt(M)+1):
    if prime[p]:
        prime[p*p::p] = b"\0"*((M-p*p)//p+1)
small = [p for p in range(3,Y+1,4) if prime[p]]
large = [p for p in range(Y+1,M//(Y+1)+1) if p%4==3 and prime[p]]
pairs = {p*q for p,q in combinations(large,2) if p*q <= M}
norm = {a*a+b*b for a in range(isqrt(M)+1)
                for b in range(a,isqrt(M-a*a)+1)}

def even(m,p):
    k = 0
    while m%p == 0:
        m //= p
        k += 1
    return k%2 == 0

labels = [3**c+5**d for c in range(4,X.bit_length()+1,2)
                   for d in range(5,X.bit_length()+1,18)
                   if 3**c+5**d < 2*X]
N, E, T = [0]*7, [0]*7, [0]*7
for n in range(11,2*X+1,216):
    if n <= X:
        continue
    j = n%7
    N[j] += 1
    for s in labels:
        if s >= n:
            continue
        assert (n-s)%216 == 45
        m = (n-s)//9
        b = m in norm
        e = int(all(even(m,p) for p in small))-int(b)
        assert e == (m in pairs)
        E[j] += e
        T[j] += b
assert N == [174,174,173,173,173,173,174]
assert E == [9,24,22,17,14,17,18]
assert T == [279,476,475,471,371,367,474]
print(len(labels), N, E, T)
