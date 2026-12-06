#!/usr/bin/env python3
"""Independent local descent and rational-point obstruction for the actual B+ square pullback."""
from itertools import product
from math import prod

def squarefree_classes(ps, signs):
    return {sgn*prod(q for q,use in zip(ps,bits) if use)
            for bits in product((0,1),repeat=len(ps)) for sgn in signs}
def screen(A,B,ds,p,n):
    modulus=p**n
    sq={r*r%modulus for r in range(modulus)}
    charts=[(u,1) for u in range(modulus)]+[(1,v) for v in range(0,modulus,p)]
    return {d for d in ds if any((d*u**4+A*u*u*v*v+(B//d)*v**4)%modulus in sq
                                for u,v in charts)}
E=(-6160,9487500); Ep=(12320,-4400)
initial=screen(*E,squarefree_classes([2,3,5,11,23],[1]),2,4)
assert initial==squarefree_classes([3,5,11,23],[1])
dual=screen(*Ep,squarefree_classes([2,5,11],[1,-1]),2,6)
dual=screen(*Ep,dual,3,2)
assert dual=={1,-11}
assert 9487500//3795==50**2 and 3125//5==25**2
classes={prod(q for q,use in zip([3795,5,3,11],bits) if use)
         for bits in product((0,1),repeat=4)}
def parity(x): return tuple(vp(x,p)[0]%2 for p in (3,5,11,23))

def vp(x,p):
    assert x
    a=0
    while x%p==0: x//=p;a+=1
    return a,x
assert len({parity(x) for x in classes})==16

def lift_roots(a,p,digits):
    roots={0}; mod=1
    for _ in range(digits):
        roots={r+k*mod for r in roots for k in range(p)
               if ((r+k*mod)**2-a)%(p*mod)==0}
        if not roots: break
        mod*=p
    return sorted(roots)
def simple_squares(A,B,d,p):
    for z in range(1,130):
        for u,v in ((1,z),(z,1)):
            F=d*u**4+A*u*u*v*v+B//d*v**4
            if not F: continue
            f,unit=vp(F,p)
            if f%2: continue
            for root in lift_roots(unit,p,9):
                z0=p**(f//2)*root
                if not z0 or z0*z0==F: continue
                dp=vp(z0*z0-F,p)[0]; dr=vp(2*z0,p)[0]
                if dp>2*dr:
                    yield u,v,z0,dp-dr
def hilbert(x,y,p):
    a,u=vp(x,p); b,v=vp(y,p)
    if p==2:
        u%=8;v%=8
        n=((u-1)//2)*((v-1)//2)+a*((v*v-1)//8)+b*((u*u-1)//8)
        return (-1)**(n%2)
    def chi(w): return 1 if pow(w%p,(p-1)//2,p)==1 else -1
    return (-1)**((a*b*((p-1)//2))%2)*chi(u)**(b%2)*chi(v)**(a%2)

signs=[]
for p in (2,3,5,11,23):
    assert next(simple_squares(*E,11,p),None)
    for u,v,z,prec in simple_squares(*E,3,p):
        f=20*z-10*u*u+9900*v*v
        if not f: continue
        if prec+vp(20,p)[0] >= vp(f,p)[0]+(3 if p==2 else 1):
            h=hilbert(f,11,p)
            signs.append(h)
            print("p,u,v,z,local Hilbert:",p,u,v,z,h)
            break
    else: raise AssertionError(p)
assert signs==[1,1,1,-1,1]

def add(P,Q,p,A,B):
    if P is None:return Q
    if Q is None:return P
    x,y=P; u,v=Q
    if x==u and (y+v)%p==0:return None
    l=((3*x*x+2*A*x+B)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l-A-x-u)%p
    return z,(l*(x-z)-y)%p

A,B=Ep
def size(p):
    sq={x*x%p for x in range(1,p)}
    f=[x*(x*x+A*x+B)%p for x in range(p)]
    return 1+sum(1 if v==0 else 2*(v in sq) for v in f)
assert size(7)==8 and size(47)==40
p=47
P=(1,89%p); T=(0,0)
assert (P[1]**2-P[0]*(P[0]**2+A*P[0]+B))%p==0
pts=[None]
for _ in range(10): pts.append(add(pts[-1],P,p,A,B))
assert pts[-1] is None and len(set(pts[:-1]))==10 and pts[5]==T
gs=[]
for i,Q in enumerate(pts[:-1]):
    if Q is None: m,w=1,1
    else:
        x,y=Q; X0=x+88
        t=((2*y-176*X0+24288)*pow(X0*X0-12144,-1,p))%p
        m,w=(1+t)%p,((X0*t*t+176*t-2)*pow(2,-1,p))%p
    assert (w*w-(3036*m**4-6160*m*m+3125))%p==0
    a,b,C=10*(m*m+1),45-44*m*m,20*m*m
    di=pow(11*a*a+b*b,-1,p)
    X=((11*a*C+b*m*w)*di)%p
    Y=((b*C-a*m*w)*di)%p
    g=((X+m)*pow(22,-1,p))%p
    if i==5:
        assert (m,w,X,Y)==(p-1,p-1,1,0)
        assert (b*C+a*m*w)%p==40 and (X-m)%p==2
    gs.append(g)
assert gs==[30,23,45,11,29,0,38,10,26,46]
assert all(pow(x,23,47)==46 for x in gs if x) and pow(-25,23,47)==46
print("10 disks, exact g residues:",gs)
print("PASS: rank descent inputs, one nontrivial pairing, and 47-adic obstruction")
