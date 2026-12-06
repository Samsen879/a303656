from fractions import Fraction as F

D0 = {0,2,3,4,6,8,9,10,12,14,15,16}
bad3 = {3,6,12,15,21,24}
for r in (71,179):
    assert {d for d in range(18)
            if (r-pow(5,d,27))%27 not in bad3} == D0
assert max(3*sum(d<k for d in D0)-2*k for k in range(19)) == 2
assert pow(3,66,7*23) == 1 and pow(3,66,529) != 1
assert pow(5,198,7*23) == 1
assert pow(4,2,11) == 5  # both label summands are squares at 11

A = [[0]*23 for _ in range(7)]
best = (F(1),0,0,0)
for k in range(1,306):
    d = k-1
    if d%18 in D0:
        for c in range(0,66,2):
            a = (pow(3,c,7)+pow(5,d,7))%7
            b = (pow(3,c,23)+pow(5,d,23))%23
            for u in range(7):
                if u != a:
                    A[u][b] += 1
    if k >= 108:
        best = min(best, min((F(A[u][v],k),k,u,v)
                             for u in range(7) for v in range(23)))
assert best == (F(12,37),111,0,0)
assert 2*3**152 <= 5**108 and 2*5**107 <= 5**108
assert F(152*110,3)+2*109 < F(3*150*108,8)

def powers(a,n):
    t = 1
    while t <= n:
        yield t
        t *= a

X = F(2*5**108+3**156,2)
s0 = 5**108+3**156
for r in (71,179):
    q = 216*7*529
    a = next(r+216*j for j in range(7*529)
             if (r+216*j-s0)%529 == 23 and (r+216*j-s0)%7 != 0)
    n = int(2*X)-(int(2*X)-a)%q
    assert X < n <= 2*X
    old = extra = F(0)
    late = 0
    for c,x in enumerate(powers(3,n)):
        for y in powers(5,n):
            s = x+y
            if s > n:
                break
            m = n-s
            if m%8 not in (1,5) or m%27 in bad3:
                continue
            w = (2*X-max(X,s))/X
            old += w
            if c >= 3 and m%7 and m%23 == 0 and m%529:
                extra += w
                late += w < 1
    assert extra >= F(16,3663)*old and late > 0
    print(r,extra*10**6//old,late)

joint = F(1825,39816)+F(16,3663)
assert joint > F(1,20)
print(best,joint)
