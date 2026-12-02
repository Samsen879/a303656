from math import gcd, isqrt

def rationals(lo,hi,scale,bound):
    assert 0<=lo<=hi and scale>0 and bound>=1
    for a in range(lo//scale,hi//scale+1):
        if lo<=a*scale<=hi:
            yield a,1
        stack=[(a,1,a+1,1)]
        while stack:
            x,q,y,r=stack.pop()
            if y*scale<=lo*r or x*scale>=hi*q or q+r>bound:
                continue
            u,v=x+y,q+r
            if u*scale<lo*v:
                k=min((lo*q-x*scale-1)//(y*scale-lo*r),(bound-q)//r)
                assert k>=1
                stack.append((x+k*y,q+k*r,y,r))
            elif u*scale>hi*v:
                k=min((y*scale-hi*r-1)//(hi*q-x*scale),(bound-r)//q)
                assert k>=1
                stack.append((x,q,y+k*x,r+k*q))
            else:
                yield u,v
                stack.append((x,q,u,v))
                stack.append((u,v,y,r))

def band(C,W,B,M):
    assert C*B*B>W*W and B<=M<2*B
    S=4*B*B
    lo=isqrt((C*B*B-W*W)*(S//B)**2)
    hi=isqrt(C*S*S)+1
    total=checked=0
    hits=[]
    for a,z in rationals(lo,hi,S,M):
        total+=1
        if z<B:
            continue
        d=C*z*z-a*a
        if 0<d<=W*W:
            checked+=1
            w=isqrt(d)
            if w*w==d:
                hits.append((a,z,w))
    return total,checked,hits

def exhaustive(C,W,Zmax):
    count=checked=0
    hits=[]
    B=1
    while B<=Zmax:
        a,b,h=band(C,W,B,min(2*B-1,Zmax))
        count+=a
        checked+=b
        hits.extend(h)
        B*=2
    return count,checked,hits

def transfer(C,c,a,z,w):
    N=C-c*c
    assert a*a+w*w==C*z*z and gcd(a,z,w)==1
    if (a+c*z)%N==0:
        a=-a
    v=a+c*z
    u=c*v+N*z
    assert u*u-C*v*v==N*w*w
    return u,v,w

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and isqrt(C)**2!=C
assert exhaustive(C,2**212,2**1024)==(170454,59053,[])
assert (isqrt(C-2**424)-2370)*2**1024>2**1439
assert (C-2370*(isqrt(C)+1))*2**1024>2**1855

for scale in (6,31):
    for lo in range(0,50,3):
        for hi in range(lo,60,7):
            for B in (1,8,20):
                brute={(a,b) for b in range(1,B+1)
                       for a in range((lo*b+scale-1)//scale,hi*b//scale+1)
                       if gcd(a,b)==1}
                test=list(rationals(lo,hi,scale,B))
                assert set(test)==brute and len(test)==len(brute)

assert (4,1,17) in exhaustive(305,17,32)[2]
assert transfer(305,6,4,1,17)==(329,10,17)
assert 21%7==0 and 21%49!=0 and not exhaustive(21,4,64)[2]
print("literal exclusion and exact controls passed")
