from math import prod
from itertools import product

inert = (103,131,151)
Q = prod(inert)
P = Q*127
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = m*G
    H,h1,h2 = [(pow(3,i,M)+pow(5,j,M))%M
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

def zero(l,r):
    d,t = dif(l)
    p = r*pow(5,nu,l)%l
    out = {}
    for k in range(l):
        if k in (0,1):
            slopes = [s for s in range(l)
                      if (p*p-d-t*k)%l == 0
                      and ((2*k-1)*(1+s*s)-2*p*s+t)%l == 0]
        else:
            A = (p*p-d-t*k)*pow(k*(k-1),-1,l)%l
            s = ((2*k-1)*A+t)*pow(2*p,-1,l)%l
            slopes = [s] if (A-1-s*s)%l == 0 else []
        if slopes:
            out[k] = slopes
    brute = {(k,s) for k in range(l) for s in range(l)
             if (d+t*k+(1+s*s)*k*(k-1)-p*p)%l == 0
             and ((2*k-1)*(1+s*s)-2*p*s+t)%l == 0}
    assert brute == {(k,s) for k,ss in out.items() for s in ss}
    return out

def project(m,l,mark,r):
    e = 1
    while r%(l*e)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    d,t = dif(M)
    p = r*pow(5,nu,M)%M
    inv = pow(p//e,-1,R)
    out = set()
    for k in range(M):
        for s in range(M):
            A = 1+s*s
            f = (d+t*k+A*k*(k-1))%M
            if f%e:
                continue
            q = f//e*inv%R
            if l==2:
                if (q-p)%2 or (t-A)%2:
                    continue
                v,c = (q-p)//2,(t-A)//2
            else:
                half = pow(2,-1,m)
                v,c = (q-p)*half,(t-A)*half
            if ((c-s*(p+v)+A*k)**2+v*v)%m == mark:
                out.add(k)
                break
    return M,out

def crt(rs,ms):
    M = prod(ms)
    return sum(r*(M//m)*pow(M//m,-1,m)
               for r,m in zip(rs,ms))%M

assert dif(3125)==(1875,704)
assert Q>6*100*625 and 69**2*G<5**32 and 2*5**32<100**2*G
extra = {14:7,22:11,46:23,104:13}
expected = (261992500,-12706713750,12730342500,
            1223942500,-38454545000,-3914776250)

for r,want in zip((2,12,14,22,46,104),expected):
    Z = [zero(l,r) for l in inert]
    if r==2:
        assert Z[1][1]==[40,96]
    I = Q*3125
    ks = [crt((1875,*k),(3125,*inert)) for k in product(*Z)]
    tail = [project(m,l,n,r)
            for m,l,n in ((64,2,16),(27,3,2),(127,127,73))]
    if r in extra:
        l = extra[r]
        d,t = dif(l)
        tail.append((l,{k for k in range(l) if any(
            (d+t*k+(1+s*s)*k*(k-1))%l==0 for s in range(l))}))
    rad = 10**11
    good = [k for x in ks
            for j in range((-rad-x+I-1)//I,(rad-x)//I+1)
            if all((k:=x+j*I)%m in v for m,v in tail)]
    best = min(good,key=abs)
    assert best==want
    print(r,I*prod(m for m,v in tail),
          len(ks)*prod(len(v) for m,v in tail),best,
          prod(max(map(len,z.values())) for z in Z))
