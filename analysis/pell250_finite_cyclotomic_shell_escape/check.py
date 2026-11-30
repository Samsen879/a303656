from math import gcd, isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def raw(k,q):
    z=pell(2*(R+M*k),q)[1]
    return (500*z**4+180*z*z+2)%q

def shell(ell):
    u,v=(2,0),(0,1)
    a,b=1,1
    for _ in range(2,(ell+1)//2):
        x,y=v
        z,w=u
        u,v=v,(-3284*y-z,x-356*y-w)
        a+=v[0]
        b+=v[1]
    return a,b,a*a-356*a*b+3284*b*b

ell,p=37,14207
a,b,N=shell(ell)
assert N%4==1 and N%p==0
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
d=3552
assert d==32*3*37 and pell(4*d,p)==(1,0)
assert all(pell(4*(d//q),p)!=(1,0) for q in (2,3,37))

k0=887172806406562
m=R+M*k0
assert pell(4*m,p)!=(1,0) and pell(4*ell*m,p)==(1,0)
x=2*pell(4*m,p)[0]%p
assert (a+b*x)%p==0 and raw(k0,p*p)==12579*p

H,r=659*1319**2,660370
assert k0%H==r and gcd(M*H,ell)==1
assert pell(2*M*H,1319**3)==(1,0)

def escape(mod):
    return r+H*((-R-M*r)*pow(M*H,-1,mod)%mod)

k1=escape(37)
assert k1==14905192857 and raw(k1,p)==2
bound=37**40
assert bound<=N+1<bound*37
k2=escape(bound)
assert k2==56981341397878606647298434383437740586345940933535068816752953990458974
assert (R+M*k2)%bound==0 and raw(k2,p)==2

assert all(raw(k,1319**3)==761*1319**2 for k in (k0,k1,k2))
q=4259**2
assert pell(M,q)==(1,0)
assert all((2*raw(k,q)+69)%q==4259*4017 for k in (k0,k1,k2))
print("Primitive-order hit, whole-shell escape, and e=73 verified")
