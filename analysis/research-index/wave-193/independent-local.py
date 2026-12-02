import ast
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path

here=Path(__file__).resolve().parent
tree=ast.parse((here/'sources/1911/h91_crossphase.py').read_text())
x={}
for n in tree.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        k=n.targets[0].id
        if k in ('E','S','BASE'):
            x[k]=ast.literal_eval(n.value)
E,S,BASE=(x[k] for k in ('E','S','BASE'))

def pell(n,m):
    a,b=1,0
    x,y=BASE
    while n:
        if n&1:
            a,b=(a*x+250*b*y)%m,(a*y+b*x)%m
        x,y=(x*x+250*y*y)%m,2*x*y%m
        n//=2
    return a,b
def poly(z): return 100*z**4+36*z*z+5
assert [pell(E,p)[1] for p in (128,3,5,11,53)]==[0,0,3,0,40]
assert all(pell(S,p)==(1,0) for p in (128,3,5,11,53))
assert all(1444608%p==325248%p==pell(E,p)[1] for p in (128,3,5,11,53))
p=15139
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert poly(325248)%(p*p)==6083*p
valid={1,2,5}
assert {(r-11*d)%8 for r,d in product(valid,repeat=2) if (r-d)%2}=={3,7}
assert pow(10,5,11)==10

def gmul(a,b):
    x,y=a;u,v=b
    return x*u-y*v,x*v+y*u
def gdiv(a,b,exact=True):
    x,y=a;u,v=b
    d=u*u+v*v; A=x*u+y*v; B=y*u-x*v
    if not exact:
        return (2*A+d)//(2*d),(2*B+d)//(2*d)
    if A%d or B%d:return None
    return A//d,B//d

def recover(z,D,J):
    T=50*z*z+9
    assert T<11*D and D<=T//2 and J*J+1==D*(11*D-T)
    a,b=(J,-1),(D,0)
    while b!=(0,0):
        q=gdiv(a,b,False); t=gmul(b,q)
        a,b=b,(a[0]-t[0],a[1]-t[1])
    u,v=a[0],-a[1]
    r,s=gdiv((J,-1),a)
    assert u*u+v*v==D and r*v-s*u==1 and r*u+s*v==J
    A,B,C=11*u*u-r*r,11*u*v-r*s,11*v*v-s*s
    assert A*C-B*B==-11 and A+C==T
    n=A-C,2*B
    opts=[(gdiv(n,q),q) for q in ((5,0),(3,4),(3,-4)) if gdiv(n,q) is not None]
    assert opts and all(sum(k*k for k in xy)==poly(z) for xy,q in opts)
    return opts[0]
pair,div=recover(1444608,11450051110522,15728611349665)
assert sorted(map(abs,pair))==[6919190044510,19688492713153] and div==(5,0)
pair,div=recover(4,89,123)
assert sorted(map(abs,pair))==[30,159] and div!=(5,0)
good=[]
for z in range(2,40,2):
    T=50*z*z+9; W=poly(z)
    Ds=[]
    for D in range(T//11+1,T//2+1):
        h=11*D*D-T*D-1
        if h>=0 and isqrt(h)**2==h:
            Ds.append((D,isqrt(h)))
    b2=any(isqrt(W-a*a)**2==W-a*a for a in range(isqrt(W)+1))
    assert bool(Ds)==b2
    if b2:
        assert any(D%5==2 and J%5==0 for D,J in Ds)
        recover(z,*Ds[0])
        good.append(z)
print('exact Gaussian controls and independent bounded search',good)

C= (3**540+5**270+7986363-3**113-5**200)//(441*39929)
s=isqrt(C)+452
P=s*s-C
assert C%8==1 and P%8==7 and gcd(C,P)==gcd(C,s)==1 and (C//(P+1)).bit_length()==407
r=pow(2,(P+1)//4,P)
assert r*r%P==2
r=s*r%P
least=min(r,P-r)
assert least*least>184**2*2*C
# Literal parity in the primitive exponent-two branch is stronger
# than the generic C-or-2C alternative.
assert [(x,y) for x in range(8) for y in range(8) if (x*x+7*y*y)%8==1]==[(x,y) for x in (1,3,5,7) for y in (0,4)]
print('exact 184 sqrt bound, 407-bit factor cap and literal parity verified')

# Use the pinned input builder for its large integers, then independently
# check the atomization, branch inversions and all combinatorial counts.
src=(here/'sources/1912/replay.py').read_text().split('accepted = ')[0]
namespace={}
exec(compile(src,'pinned-1912-inputs','exec'),namespace)
A,R,free,halves,P0,F=(namespace[k] for k in ('A','R','free','halves','P0','F'))
assert all(gcd(g,h)==1 for i,(g,_,_) in enumerate(free) for h,_,_ in free[:i])
assert all(gcd(g,2*3*13*prod(P0))==1 for g,_,_ in free)
def count(half,b):
    dp=[1]+[0]*b
    for q,e,s in half:
        tmp=[0]*(b+1)
        for i,n in enumerate(dp):
            for j in range(e+1):
                k=i+abs(s-j)
                if k<=b:tmp[k]+=n
        dp=tmp
    return sum(dp)
c4=[count(h,4) for h in halves]
c6=[count(h,6) for h in halves]
assert c4==[67343,59536] and c6==[2451032,2007328]
assert 32*prod(c6)==157440805199872
for h in halves:
    assert sum(2 if e==2 else 1 for _,e,_ in h)<=64
for h,j,aa in product((1,3),(0,22610),product((0,1),repeat=3)):
    K=13*2**h*3**j*prod(p**b for p,b in zip(P0,aa))
    assert A%K==0
    menus=[]
    for p in F:
        g=169*K*K%p; u=(A//K)**2%p
        if p<10000:
            out={w for w in {i*i%p for i in range(1,p)}
                 if (g*w+u*pow(w,-1,p)+R)%p in sorted((26%p,(-26)%p))}
        else:
            assert (g==0)!=(u==0)
            out=set()
            for v in (26,-26):
                z=(v-R)%p
                if z:
                    w=(z*pow(g,-1,p) if g else u*pow(z,-1,p))%p
                    if pow(w,(p-1)//2,p)==1:out.add(w)
        assert out==set(namespace['local'](K%p,A//K%p,p))
        menus.append(len(out))
    assert menus==[1,2,4,2,4,2,2]
assert all(prod(F[:5])*p<2**64 for p in F[5:])
print('71 complete coprime atomization and branch menus; DP totals',c4,c6,32*prod(c6))
