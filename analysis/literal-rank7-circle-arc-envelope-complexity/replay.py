from math import isqrt

N = 3**540 + 5**270 - 3**113 - 5**200 + 7986363
C, rem = divmod(N,441*39929)
assert rem == 0 and C.bit_length() == 832 and N%27 == 9
T = 3**540 - 3**113 + 7986363

lo = isqrt(9*N)//5
lo += 25*lo*lo < 9*N
hi = isqrt(16*N)//5
assert 25*(lo-1)**2 < 9*N <= 25*lo**2
assert 25*hi**2 <= 16*N < 25*(hi+1)**2

def count(h):
    F = 5**h
    r,m = 1,5
    for _ in range(2*h-1):
        r += m*((T-r*r)//m*3 % 5)
        m *= 5
    assert m == F*F and (N-r*r)%m == 0
    x = r+m*((9-r)*pow(m,-1,27)%27)
    K0,rem = divmod(N-x*x,9*m)
    assert rem == 0 and K0%3 == 1 and x%27 == 9
    left = -((x-lo)//(27*m))
    right = (hi-x)//(27*m)
    slots = [j for j in range(5) if (K0-6*x*j)%5 in (1,4)]
    assert len(slots) == 2
    return sum(max(0,(right-j)//5-(left-1-j)//5) for j in slots)

assert (9*5**(3*61))**2 <= 4*N < (9*5**(3*62))**2
assert 243*5**(5*73) <= 8*N < 243*5**(5*74)
counts = [count(h) for h in (90,89,88,87,86)]
assert counts == [3,76,1887,47172,1179300]
assert [(k+2)//3 for k in counts] == [1,26,629,15724,393100]

x,y = 2000007,1999995
positive = x*x+y*y
negative = positive+12*3**5*5**4
assert (positive,negative) == (8000008000074,8000009822574)
assert negative%49 == 7
assert x%27 == 9 and y%15 == 0
assert isqrt(negative-x*x) == y
x2 = x+27*5**4
assert 9*negative <= 25*x*x < 25*x2*x2 <= 16*negative
assert x*x+y*y < negative < x2*x2+y*y
assert all((u*u+y*y-negative)%(3**5*5**4) == 0 for u in (x,x2))

print(counts)
print("same-residue positive and odd-inert negative verified; literal C UNKNOWN")
