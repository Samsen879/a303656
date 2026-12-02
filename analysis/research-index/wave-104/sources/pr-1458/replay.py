from math import lcm, isqrt

Q = 103*131*151
P = 127*Q
G,D = 72*P*P,16*Q*Q
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
labels = ((C,C),(K+U,U),(K,U+W))

def diffs(m):
    M = G*m
    v = [(pow(3,a,M)+pow(5,b,M)) % M for a,b in labels]
    ds = [(v[0]-z) % M for z in v[1:]]
    assert all(z % G == 0 for z in ds)
    return tuple(z//G for z in ds)

mods = (64,27,103,127,131,151)
assert G == 2*(6*P)**2 and diffs(1) == (0,0)
assert C > K+U > K > 0 and C > U+W > U > 0
assert 32045 == 2**2+179**2
assert tuple(D*32045 % m for m in mods) == (16,2,0,73,0,0)
assert G*D*((2+lcm(*mods)*2**100)**2+179**2) < 2**512
assert C > 512

for p,rs,reps in (
    (103,(94,20),((1,14),(1,15))),
    (131,(130,39),((1,28),(0,63))),
    (151,(60,72),((1,19),(0,26))),
):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    assert D%p**2 == 0 and diffs(p) == rs
    assert tuple((x*x+y*y)%p for x,y in reps) == rs
    a,b = rs
    q = b*pow(a,-1,p)%p
    char = lambda x: pow(x%p,(p-1)//2,p)
    ct = sum(char(1+s*s)==char(q) for s in range(p))
    ct += char(1)==char(q)  # 竖直方向
    if p == 103:
        k = next(k for k in range(1,p) if k*k%p==q)
        x,y = reps[0]
        assert ((k*x)**2+(k*y)**2)%p == b
    else:
        assert char(q) == p-1 and ct == (p+1)//2
    print(p,rs,char(q),ct)

ss = [3**a+5**b for a,b in ((2,2),(0,2),(2,0))]
assert ss == [34,26,10] and 34 < 36 <= 68
assert [h+1+y*y for h,y in zip(ss,(1,3,5))] == [36]*3
print("same-coordinate control:",ss,36)
