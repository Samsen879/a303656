from math import lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)

def res(m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-h)%M for h in hs]
    assert all(z%G==0 for z in ds)
    n0=D*32045
    return (n0%m,*((n0+z//G)%m for z in ds))

assert tuple(D*32045%m for m in marks)==(16,2,0,73,0,0)
assert [res(p*p) for p in (5,13,17)]==[
    (5,5,9),(26,26,26),(221,257,72)]

def gv(z,pi):
    a,b=z
    c,d=pi
    p=c*c+d*d
    k=0
    while (a*c+b*d)%p==0 and (b*c-a*d)%p==0:
        a,b=(a*c+b*d)//p,(b*c-a*d)//p
        k+=1
    return k

def angle(z):
    return [gv(z,(a,b))-gv(z,(a,-b))
            for a,b in ((2,1),(3,2),(4,1))]

hs=[3**a+5**b for a,b in ((2,2),(0,2),(2,0),(0,0))]
zs=((1,1),(1,3),(1,5),(3,5))
assert hs==[34,26,10,2]
assert [h+x*x+y*y for h,(x,y) in zip(hs,zs)]==[36]*4
assert 34<36<=2*26
assert angle(zs[0])==[0,0,0]
assert [angle(z) for z in zs[1:]]==[
    [1,0,0],[0,1,0],[0,0,1]]
print("native conditional determinant: ±1; literal controls: ranks 3 and 2")
