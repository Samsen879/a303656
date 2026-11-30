from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(z, w, d=-1):
    a,b = z
    c,f = w
    return a*c+d*b*f, a*f+b*c

def norm(z):
    return z[0]**2+z[1]**2

def ggcd(z, w):
    while w != (0,0):
        n = norm(w)
        a,b = mul(z,(w[0],-w[1]))
        q = (2*a+n)//(2*n),(2*b+n)//(2*n)
        a,b = mul(w,q)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def recover(n, bases, E):
    mod,root,rem = 1,0,n
    blocks = []
    for g in bases:
        x = pow(g,E,rem)
        for j in range(n.bit_length()):
            if rem == 1:
                break
            h = gcd(rem,x*x+1)
            block = gcd(rem,pow(h,rem.bit_length(),rem))
            if block > 1:
                y = x%block
                while (y*y+1)%block:
                    y = (y-(y*y+1)*pow(2*y,-1,block))%block
                root += mod*((y-root)*pow(mod,-1,block)%block)
                mod *= block
                rem //= block
                blocks.append((j,h,block))
            x = x*x%rem
    assert mod*rem==n and gcd(mod,rem)==1 and (root*root+1)%mod==0
    s = isqrt(rem)
    if s*s != rem:
        return None,blocks,rem
    z = ggcd((mod,0),(root,1))
    assert norm(z)==mod
    return (3*s*z[0],3*s*z[1]),blocks,rem

U=21680
A,B=1+30*U*U,1+150*U*U
assert isqrt(1+2250*U*U)**2 != 1+2250*U*U
assert A%79**2==0 and A%79**3!=0
T=5*A//79**2
Delta=157*T*T+152*T-1
assert Delta-isqrt(Delta)**2==1020795
pair,blocks,left=recover(A*B,[2],7*23*3*625*271**2)
assert blocks==[(0,173797,2259361),(6,70503360001,70503360001)]
assert left==79**2 and norm(pair)==9*A*B
print("off-orbit coordinates:",pair)

def pell(e,n):
    a,b=(1,0),beta
    while e:
        if e&1:
            a=tuple(x%n for x in mul(a,b,250))
        b=tuple(x%n for x in mul(b,b,250))
        e//=2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

p,k=6039289,37628
E=(p-1)//8
m=R+M*k
assert prime(p) and E%2==1 and 8*E==p-1
assert m%4==M%4==0
Y,Z=pell(2*m,p)
U=Z*pow(3,-1,p)%p
assert (Y,U)==(5754230,2553361)
Z=pell(2*m,p*p)[1]
u=Z*pow(3,-1,p*p)%(p*p)
assert (1+150*u*u)%(p*p)==5594443*p
bases=(2,3,5,7,U,Y,*pell(m,p),*pell(m//2,p))
assert all(pow(g,2*E,p)==1 for g in bases)
assert recover(p,bases,E)[0] is None
g=pell(m//4,p)[0]
r=pow(g,E,p)
assert (g,r)==(1446260,4590389) and (r*r+1)%p==0
assert norm(recover(p,[g],E)[0])==9*p
assert pell(p*(p-1),p*p)==(1,0)
print("native split prime, exact quotient, root:",p,5594443,r)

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
    v=(c*target(pell(2*R,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta's even second coordinate implies 64|t.
# The fixed rows above imply p^4|t at each protected odd prime.
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
