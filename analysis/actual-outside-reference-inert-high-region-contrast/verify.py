from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt

w = 3*2**364
k = w + 143995*2**200 + 1
p = 2*k+1
assert w < k < 2**400 and (k-1) % 2**201 == 2**200
assert pow(3,(k-1)//2,k) == k-1
assert pow(9,k,p) == pow(5,k,p) == 1
assert p % 20 == 19 and 40000 < p < 2**367
assert 217*(F(315*372,w)+F(1,2**400)) < F(1,2**340)
assert F(3,32*p**3) > F(1,2**1105)
m_log, x_log = 2*w*w+367, 2**1209
assert x_log//2 > m_log+820 and x_log > 2*m_log+820
print(p.bit_length(),p%20)

for X in (F(65537,2), F(262145,2)):
    hi = int(2*X)
    R = isqrt(hi)
    norm = Counter(a*a+b*b for a in range(-R,R+1)
                   for b in range(-R,R+1) if a*a+b*b <= hi)

    def powers(a):
        out, j = [], 1
        while j <= hi:
            out.append(j)
            j *= a
        return out

    tags = [a+b for a in powers(3) for b in powers(5) if a+b <= hi]
    for r in (71,179):
        cells = defaultdict(list)
        for n in range(r+216*((X-r)//216+1),hi+1,216):
            if n%7 in (0,2,4):
                cells[n%7].append((int(n%11==0),sum(norm[n-s] for s in tags)))
        score = energy = F(0)
        for row in cells.values():
            theta = F(sum(i for i,_ in row),len(row))
            score += sum((i-theta)*v for i,v in row)
            energy += sum((i-theta)**2 for i,_ in row)
        print(X,r,len(tags),score,energy)
