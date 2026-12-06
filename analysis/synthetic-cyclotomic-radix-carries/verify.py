from itertools import product

P = {5:(1,1,1,1), 8:(1,0,0,0), 10:(1,-1,1,-1), 12:(1,0,-1,0)}

def ev(a,c):
    return sum(x*c**i for i,x in enumerate(a))

def step(a,c,p,w,s=0):
    a = list(a)
    h,g = c//2,w//2
    for i in range(3):
        q,r = divmod(a[i]+h,c)
        a[i],a[i+1] = r-h,a[i+1]+q
    if -g-s <= a[3] < w-g+s:
        return tuple(a),0
    q = (a[3]+g)//w
    a[3] -= c*q
    return tuple(x-q*y for x,y in zip(a,p)),q

p = P[5]
x,y = (-2,-3,-3,-3),(2,2,1,1)
assert step((-2,-2,2,2),2,p,2,2) == (x,2)
assert step(x,2,p,2,2) == (y,-2) and step(y,2,p,2,2) == (x,2)
z,q = step((-2,-2,2,2),2,p,4)
assert q == 1 and step(z,2,p,4) == ((-1,0,-1,-1),0)

cycles = 0
for k in range(1,16):
    for x in range(16*k-8,15*k+8):
        y = x-31*k
        assert (x+8)//16 == k and (y+8)//16 == -k
        assert -30 <= x//8 <= 29 and -30 <= y//8 <= 29
        cycles += 1
assert cycles == 120 and (232//8,-233//8) == (29,-30)

for c in range(2,10):
    C,h = c**3,c//2
    offset = -h*(1+c+c*c)
    for p in P.values():
        Q = c**4+ev(p,c)  # Independent scalar oracle.
        w = c+p[3]+(ev(p[:3],c)+C-1)//C
        assert w == (Q+C-1)//C
        for a in product((-c**8,-2,0,2,c**8),repeat=4):
            x,d = ev(a,c)-offset,a
            while True:
                d,q = step(d,c,p,w)
                assert ev(d,c) == x+offset-q*Q
                if not q:
                    assert -(w//2) <= x//C < w-w//2
                    break
                assert q == (x+(w//2)*C)//(w*C)
                x -= q*Q
print("PASS synthetic quartic carry and cycle controls")
