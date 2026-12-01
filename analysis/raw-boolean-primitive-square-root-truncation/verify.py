from math import gcd, lcm

def factor(n):
    d=2
    out=[]
    while d*d<=n:
        k=0
        while n%d==0: n//=d; k+=1
        if k: out.append((d,k))
        d+=1
    return out+([(n,1)] if n>1 else [])

for m in range(1,12000,2):
    f=factor(m)
    possible=all(e%2==0 for p,e in f if p%4==3)
    direct=[]
    for d in range(1, min(111,m+1),2):
        if m%(d*d)==0 and all(p%4==3 for p,e in factor(d)):
            if all(p%4==1 for p,e in factor(m//(d*d))):
                direct.append(d)
    assert len(direct)==possible
    if m%4==1:
        z=1
        while z**3<=m: z+=1
        if all(p>=z for p,e in f if p%4==3):
            omega=sum(e for p,e in f if p%4==3)
            assert omega in [0,2]
            assert 1-omega//2 == all(p%4==1 for p,e in f)

M,a=20,1
for s in [0,4,8,12,16]:
    for t in [0,4,8,12,16]:
        if t==s: continue
        for d in [1,3,7,9]:
            for e in [1,3,7,9]:
                V=M*lcm(d*d,e*e)
                n=next((n for n in range(a,V,M) if (n-s)%(d*d)==0 and (n-t)%(e*e)==0),None)
                assert (n is not None)==((t-s)%gcd(d,e)**2==0)
                if n is None: continue
                a1,a2=V//(d*d),V//(e*e)
                b1,b2=(n-s)//(d*d),(n-t)//(e*e)
                assert a1*b2-a2*b1==-M*(t-s)//gcd(d,e)**2
                assert (a1+b1)*d*d==n+V-s and (a2+b2)*e*e==n+V-t
print("Odd primitive decomposition, rough parity and CRT determinant verified.")
