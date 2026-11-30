from math import isqrt

X,s,t,R = 442368,32,368,432
lo,hi = X//4,X//2
T = (hi-lo)//R
assert T*R == hi-lo
h = (t-s)//4
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

for p,q in ((9929,53),(8741,29)):
    assert p%4 == q%4 == 1
    assert all(a%d for a in (p,q) for d in range(2,isqrt(a)+1))
    assert X**2 < p**3 and p**4 <= X**3
    assert X < q**4 <= X**3

    W = []
    for n in range(X+4,2*X+1,432):
        u,w = (n-t)//4,(n-s)//4
        if u>0 and lo<w<=hi and u%p==0 and b[u//p]:
            W.append(w)
    assert all((w-h)%p==0 for w in W)
    mset = [m for m in range(lo//q+1,hi//q+1) if b[m]]
    hit = sum(q*m == w for w in W for m in mset)
    crt = sum((q*m-w)%R == 0 for w in W for m in mset)
    print(p,q,W,hit,crt,T*hit-crt)
