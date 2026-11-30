Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)

def read(m):
    M=G*m
    H,*h=[(pow(3,a,M)+pow(5,b,M))%M
          for a,b in ((C,C),(K+U,U),(K,U+W))]
    ds=[(H-x)%M for x in h]
    assert all(x%G==0 for x in ds)
    n0=D*32045
    return (n0%m,*((n0+x//G)%m for x in ds))

ps=(5,13,17,29)
assert 32045==5*13*17*29
rr=[read(p*p) for p in ps]
assert rr==[(5,5,9),(26,26,26),(221,257,72),(435,145,709)]
rows=[tuple(int(x%p==0) for x in row) for p,row in zip(ps,rr)]
assert rows==[(1,1,0),(1,1,1),(1,0,0),(1,1,0)]
for p,want in ((2,(1,1)),(7,(6,1)),(13,(10,2))):
    observed=[]
    for i,d in ((1,7540),(2,13)):
        x=read(d*p)[i]
        assert x%d==0
        observed.append(x//d)
    assert tuple(observed)==want

def gv(z,pi):
    a,b=z
    c,d=pi
    p=c*c+d*d
    k=0
    while (a*c+b*d)%p==0 and (b*c-a*d)%p==0:
        a,b=(a*c+b*d)//p,(b*c-a*d)//p
        k+=1
    return k

def vals(z,pis):
    return tuple(gv(z,(a,b))-gv(z,(a,-b)) for a,b in pis)

hs=[3**a+5**b for a,b in ((4,0),(2,2),(0,2))]
assert hs==[82,34,26] and 82<132<=164
zs=((7,1),(7,7),(5,9))
zt=((5,5),*zs[1:])
for coords in (zs,zt):
    assert [h+a*a+b*b for h,(a,b) in zip(hs,coords)]==[132]*3
assert tuple(vals(z,((2,1),(7,2))) for z in zs)==(
    (2,0),(0,0),(0,1))
assert tuple(vals(z,((2,1),(7,2))) for z in zt)==(
    (0,0),(0,0),(0,1))

hs=[3**a+5**b for a,b in ((0,2),(2,0),(0,0))]
zs=((1,3),(1,5),(3,5))
assert [h+a*a+b*b for h,(a,b) in zip(hs,zs)]==[36]*3
assert [vals(z,((2,1),(3,2),(4,1))) for z in zs]==[
    (1,0,0),(0,1,0),(0,0,1)]
print("native support rows and both literal controls pass")
