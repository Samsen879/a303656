from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499,2496966)

def pell(e,n):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%n,(x*v+y*u)%n
    a,b=(1,0),beta
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def point(k,n):
    return pell(2*(R+M*k),n)

def B(k,n):
    z=point(k,n)[1]
    return (1+150*(z*pow(3,-1,n))**2)%n

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

p,k0,L=6039289,37628,83879
u=(p-1)//8
assert prime(p) and prime(2267) and prime(37) and L==37*2267
assert pow(250,(p-1)//2,p)==1
o=18*L
assert pell(o,p)==(1,0)
assert all(pell(o//a,p)!=(1,0) for a in (2,3,37,2267))
assert pell(2*M*L,p)==(1,0)
assert all(pell(2*M*L//a,p)!=(1,0) for a in (37,2267))
assert (2*R)%8==(2*M)%8==0 and pell(2*M*L//8,p)==(1,0)

m=R+M*k0
masks=[]
for j in range(4):
    n=2*m//2**j
    y,w=pell(n,p)
    mask=(pow(y,2*u,p),pow(w,2*u,p))
    masks.append(mask)
    if j:
        prev=pell(2*n,p)[0]
        assert mask==(
            pow((prev+1)*pow(2,-1,p)%p,u,p),
            pow((prev-1)*pow(500,-1,p)%p,u,p))
assert masks==[(1,1),(1,1),(1,1),(p-1,p-1)]

assert B(k0,p*p)==5594443*p
Y,Z=point(k0,p)
assert pell(2*M*L,p*p)==(1,3920245*p)
slope=100*pow(3,-1,p)*Y*Z*3920245%p
assert slope==2147149

for e in (1,3,7):
    k,period,scale=k0,L,p
    for j in range(1,e+1):
        mod=scale*p
        old=B(k,mod)
        assert old%scale==0
        digit=(int(j==e)-old//scale)*pow(slope,-1,p)%p
        k+=period*digit
        period*=p
        scale=mod
    n=p**e
    assert period==L*n and k%L==k0
    assert B(k,n*p)==n and pell(2*M*period,n*p)==(1,0)
    y=pell((R+M*k)//4,n)[0]
    root=pow(y,u*p**(e-1),n)
    assert (root*root+1)%n==0 and 2280**2+917**2==p
    print("exact native block:",e,k,period,root)

q,K,H=1525331,18160658398237794025414,127111
assert prime(q) and q%4==3 and H%2==1
assert B(K,q*q)==19790*q*pow(3,-1,q*q)%(q*q)
assert pell(2*M*H,q)==pell(2*M*H*q,q*q)==(1,0)
assert R%64==M%64==32

def target(z):
    return 500*z**4+180*z*z

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed=(3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    v=(c*target(point(0,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta 的第二坐标为偶数，故 64|t。
# 受保护奇素数上 beta^m 为模 p^2 单位元，故 p^4|t。
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
