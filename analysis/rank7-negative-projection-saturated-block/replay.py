from math import gcd, isqrt

def norm(a): return sum(x*x for x in a)

def mul(a,b,n):
    x,y=a
    u,v=b
    return (x*u-y*v)%n,(x*v+y*u)%n

def power(a,e,n):
    z=(1,0)
    while e:
        if e&1:
            z=mul(z,a,n)
        e//=2
        if e:
            a=mul(a,a,n)
    return z

def sat(n,g):
    return gcd(n,power_int(g,n.bit_length(),n))

power_int=pow

def depths(n,a,K):
    prev,out=1,[]
    for _ in range(K+1):
        t=sat(n,a[1])
        assert t%prev==0
        out.append(t//prev)
        prev=t
        a=mul(a,a,n)
    return out

def scalar_roots(n,z,w,E,K):
    assert n>1 and n%2 and E%2
    assert all((norm(a)+1)%n==0 for a in (z,w))
    A,B=power(z,E,n),power(w,E,n)
    left,right=depths(n,A,K),depths(n,B,K)
    ans=[]
    for r,Dr in enumerate(left):
        for s,Ds in enumerate(right):
            D=gcd(Dr,Ds)
            if D==1 or r==s>0:
                continue
            a,b,h=(A,B,s) if r<=s else (B,A,r)
            todo=[(D,0)]
            for j in range(h):
                nxt=[]
                for D,k in todo:
                    g=mul(a,power(b,k,D),D)
                    D0=sat(D,power(g,1<<(h-j-1),D)[1])
                    if D0>1:
                        nxt.append((D0,k))
                    if D0<D:
                        nxt.append((D//D0,k+(1<<j)))
                todo=nxt
            for D,k in todo:
                assert k%2==0
                x,y=mul(a,power(b,k,D),D)
                G=gcd(y,D)
                assert sat(D,G)==D and (x*x+1)%G==0
                while (x*x+1)%D:
                    x=(x-(x*x+1)*pow(2*x,-1,D))%D
                ans.append((D,x,k,G))
    return left,right,ans

def gaussian_gcd(a,b):
    while b!=(0,0):
        x,y=a
        u,v=b
        d=u*u+v*v
        r=(2*(x*u+y*v)+d)//(2*d)
        s=(2*(y*u-x*v)+d)//(2*d)
        a,b=b,(x-r*u+s*v,y-r*v-s*u)
    return a

def primitive(D,x):
    z=gaussian_gcd((D,0),(x,1))
    assert norm(z)==D and gcd(*z)==1
    return z

def projections(v):
    n=norm(v)
    vectors=[v]
    for h in ((1,-1,1),(1,-1,-1)):
        a,r=divmod(sum(x*y for x,y in zip(v,h)),3)
        assert r==0
        vectors.append(tuple(x-2*a*y for x,y in zip(v,h)))
    out=[]
    for w in vectors:
        assert norm(w)==n
        for j in range(3):
            if gcd(w[j],n)==1:
                out.append(tuple(x*pow(w[j],-1,n)%n
                                 for i,x in enumerate(w) if i!=j))
    assert all((norm(a)+1)%n==0 for a in out)
    return out

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q)

def lift_pair(z,p):
    x,y=z
    h,rem=divmod(x*x+y*y+1,p)
    assert rem==0 and x%p
    out=((x-p*h*pow(2*x,-1,p))%(p*p),y)
    assert (norm(out)+1)%(p*p)==0
    return out

P=projections((1,4,24))
Q=projections((1,4,12))
assert 593==8**2+23**2 and 161==7*23 and 161%49!=0
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (7,23,593))
assert all(depths(593,power(z,37,593),4)[2]==593 for z in P[:2])

# 混合对照：包含重复的分裂块，也包含奇惰性因子。
p=593
M=p*p*161
z,w=(tuple(crt(x,p*p,y,161) for x,y in zip(lift_pair(a,p),b))
     for a,b in ((P[3],Q[0]),(P[4],Q[1])))
left,right,good=scalar_roots(M,z,w,111,4)
assert left==[1,p*p,1,161,1] and right==[1,1,1,M,1]
assert good==[(p*p,228382,4,p)]
D,x,k,G=good[0]
assert gcd(D,M//D)==1 and M//D==161
assert sorted(map(abs,primitive(D,x)))==[368,465]
print("mixed",D,"initial root modulus",G,"remaining",M//D)

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
D=C-2370**2
a,b=D,pow(2,(D-1)//4,D)
assert (b*b+1)%D==0
while b*b>D:
    a,b=b,a%b
v=(b,isqrt(D-b*b),2370)
assert norm(v)==C
seeds=projections(v)
E,K=15015,4
assert len(seeds)==9
assert [depths(C,power(z,E,C),K) for z in seeds]==[[1]*5]*9
assert scalar_roots(C,seeds[0],seeds[3],E,K)[2]==[]
print("literal",len(seeds),"no captured block")
