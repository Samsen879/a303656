from fractions import Fraction as F

p,X = 7,2**57
cases = ((3,1,5,7),(3,1,9,19),(3,19,17,21))

def val(n,p):
    if n==0:
        return 100
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def ap(a,d,L,H):
    return (H-a)//d-(L-a)//d

def atoms(p,v,r,h):
    out=[]
    def odd(e,b):
        return [(1,b%p**e,p**e),(-1,b%p**(e+1),p**(e+1))]
    for e in range(1,min(v,2*r),2):
        out.extend(odd(e,0))
    if v<2*r:
        if v%2:
            out.append((1,0,p**v))
        else:
            for e in range(v+1,2*r,2):
                out.extend(odd(e,0))
                out.extend(odd(e,-h))
    return out

for c,d,C,D in cases:
    s,t=sorted((3**c+5**d,3**C+5**D))
    assert s%16==t%16 and c!=C and d!=D
    h=(t-s)//4
    v=val(h,p)
    nclass=next(n for n in (4,220) if (n-t)%16==4)
    uclass=((nclass-t)//4)%108
    assert uclass%4==1 and uclass%3 and (uclass+h)%3
    L,H=(X-t)//4,(2*X-t)//4
    target=ap(uclass,108,L,H)
    for r in (1,2,3):
        A=atoms(p,v,r,h)
        assert len(A)<=4*r
        for u in range(p**(2*r)):
            exact=any(val(z,p)%2 and val(z,p)<2*r for z in (u,u+h))
            assert sum(w for w,b,m in A if u%m==b)==int(exact)
        density=sum((F(w,m) for w,b,m in A),F(0))
        full=F(p,p+1)-F(1,(p+1)*p**v)
        assert 0<=1-density-full<=F(2,(p+1)*p**(2*r))
        assert full/F(p-1,p+1)==sum(F(1,p**i) for i in range(v+1))
        removed=sum(w*ap(uclass+108*((b-uclass)*pow(108,-1,m)%m),
                         108*m,L,H) for w,b,m in A)
        if r<=2:
            print(v,r,h,nclass,density,target-removed)
