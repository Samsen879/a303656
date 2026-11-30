from fractions import Fraction as F

D = [0,2,3,4,6,8,9,10,12,14,15,16]
bad3 = (3,6,12,15,21,24)
for r in (71,179):
    assert [d for d in range(18)
            if (r-pow(5,d,27))%27 not in bad3] == D
    assert [sum((t-pow(5,d,7))%7 in (1,2,4) for d in D)
            for t in range(7)] == [3,6,3,9,3,6,6]

def powers(p, n):
    x = 1
    while x <= n:
        yield x
        x *= p

def masses(X, n):
    old = shallow = even = F(0)
    rows = []
    for c,a in enumerate(powers(3,n)):
        for d,b in enumerate(powers(5,n)):
            s = a+b
            if s > n:
                break
            m = n-s
            if m%8 not in (1,5) or m%27 in bad3:
                continue
            w = (2*X-max(X,s))/X
            old += w
            if c < 3 or m%7:
                continue
            shallow += w
            z, v = m, 0
            while z%7 == 0:
                z //= 7
                v += 1
            rows.append((s,m,v,w))
            if v%2 == 0:
                even += w
    return old,shallow,even,rows

old,sh,ev,rows = masses(F(719,2),719)
assert sh == ev == 1 and rows == [(82,637,2,F(1))]
print("small",rows[0][:3],sh,ev)

X = F(2*5**108+3**156,2)
assert 2*3**152 <= 5**108 and 2*5**107 <= 5**108
for r in (71,179):
    a = next(r+216*j for j in range(7) if (r+216*j)%7==2)
    n = int(2*X)-(int(2*X)-a)%1512
    assert X < n <= 2*X
    old,sh,ev,rows = masses(X,n)
    assert ev <= F(29,175)*sh
    assert sh-ev >= F(1825,39816)*old
    print(r,len(rows),sum(w<1 for _,_,_,w in rows),
          ev*10**6//sh,(sh-ev)*10**6//old)
