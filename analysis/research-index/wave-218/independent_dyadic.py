"""Check the literal F residues and Newton controls by separate algebra."""
from itertools import product
from math import comb
from pathlib import Path

params={}
p=Path("sources/2050/replay.py")
exec(p.read_text().split("\ndef mul")[0],params)
t,a,J=(params[n] for n in ("t","a","J"))
G=[a]+[0]*26+[1]
G[20]=-1

def mul(f,g):
    out=[0]*(len(f)+len(g)-1)
    for i,u in enumerate(f):
        for j,v in enumerate(g):
            out[i+j]+=u*v
    return out

def rem(f,g,m):
    d=len(g)-1
    f=[u%m for u in f]+[0]*max(0,d-len(f))
    for i in range(len(f)-1,d-1,-1):
        u=f[i]%m
        for j,c in enumerate(g[:-1],i-d):
            f[j]=(f[j]-u*c)%m
    return f[:d]

def ev(f,x):
    u=0
    for c in reversed(f):
        u=u*x+c
    return u

def sig(v):
    s=(v&-v).bit_length()-1
    return s,(v>>s)%8

# The square map is linear over the binary field. Invert its 27 columns.
basis={}
def bits(f):
    return sum((x%2)<<i for i,x in enumerate(f))
for j in range(27):
    z=bits(rem([0]*(2*j)+[1],G,2))
    root=1<<j
    while z:
        n=z.bit_length()-1
        if n not in basis:
            basis[n]=(z,root)
            break
        u,w=basis[n]
        z,root=z^u,root^w
assert len(basis)==27
forms=[]
for k in range(1,128):
    r,z=0,k
    while z:
        u,w=basis[z.bit_length()-1]
        z,r=z^u,r^w
    root=[r>>i&1 for i in range(27)]
    q=rem([-v for v in mul(root,root)],G,4)
    if not any(q[8:]) and not q[7]%2 and ev(q,t)%4 in (0,1):
        assert r<16 and sum(root)%2==0
        forms.append(k)
assert forms==[5,17,20,65,68,80,85]

# Start from H rather than the already reversed coefficient formula.
Jx=[J[-1]]
for j in reversed(J[:-1]):
    Jx=mul(Jx,[-t,1])
    Jx[0]+=j
F=mul([t,-1],mul(G,Jx))[::-1]
assert len(F)==35 and F[0]%128==112 and F[1]%2==1
for u in range(1,128,2):
    for depth in range(1,8):
        v=ev(F,(1<<depth)*u)%128
        if depth<4: assert sig(v)[0]==depth
        if depth==2 and u%4==1: assert v%16==12
        if depth==4 and u%4==1: assert sig(v)[0]==5
        if depth==5 and u%4==1: assert v==80
        if depth==6: assert v==48
        if depth==7: assert v==112
        if v and sig(v)[0]<4 and sig(v)[0]%2==0 and sig(v)[1]==1:
            assert u%4==3
print("literal coefficient census and rational residue gates",forms)

def ring_mul(z,w,m):
    x,y=z
    u,v=w
    return ((x*u+2*y*v)%m,(x*v+y*u)%m)

def ring_ev(f,z,m):
    w=(0,0)
    for a in reversed(f):
        w=ring_mul(w,z,m)
        w=((w[0]+a)%m,w[1])
    return w

def root(target):
    # Newton iteration in the ring with theta^2=2.
    m=2**21
    z=(0,0)
    D=[i*v for i,v in enumerate(F) if i]
    for _ in range(6):
        x,y=ring_ev(D,z,m)
        d=pow(x*x-2*y*y,-1,m)
        inv=(x*d%m,-y*d%m)
        u,v=ring_ev(F,z,m)
        a,b=ring_mul((target[0]-u,target[1]-v),inv,m)
        z=((z[0]+a)%m,(z[1]+b)%m)
    assert ring_ev(F,z,m)==target
    return z

b,w=root((0,0))
assert w==0 and b%128==112
K=[0]*34
K[-1]=F[-1]
for j in range(32,-1,-1):
    K[j]=F[j+1]+b*K[j+1]
assert [c%8 for c in K[:6]]==[7,0,1,0,0,6]
r,zero=root((4096,0))
u,v=root((6,4))
assert zero==0 and v
true_outer=mul([-r,1],[u*u-2*v*v,-2*u,1])
assert [c%32768 for c in true_outer]==[29248,4324,1644,1]
assert sig(true_outer[0])==(6,1)

L=[-256,32,4,1]
assert sig(ev(L,b))==(8,1)
assert ev(L,4)%256==0 and ev(F,4)%16==12
print("exact lifted norm controls",sig(true_outer[0]),sig(ev(L,b)),b%128)

# For any depth-eight Newton shape, L(8Y)/256 mod 2 is Y^2+Y+1.
# Irreducible and separable; a lift in the unramified field has odd F valuation.
for degree in (3,5):
    vals={tuple([256*c,32*f,4*g]+[4*z]*(degree-3)+[1])
          for c,f,g,z in product((1,3,5,7),repeat=4)}
    for cs in vals:
        scaled=[v*8**i for i,v in enumerate(cs)]
        assert all(v%256==0 for v in scaled)
        assert [v//256%2 for v in scaled]==[1,1,1]+[0]*(degree-2)
for x in range(2):
    assert (x*x+x+1)%2
assert F[0]%16==0 and F[1]%2==1
print("depth 8 necessarily has unramified quadratic outer roots and v2(F)=3")

# Lift the example in Z_2[w] with w^2+w+1=0; scale back to an outer root.
def unramified_eval(f,z,m):
    u,v=0,0
    x,y=z
    for c in reversed(f):
        u,v=(u*x-v*y+c)%m,(u*y+v*x-v*y)%m
    return u,v

sample=[-1,1,1,2]
u,v=0,1
for j in range(1,10):
    m=2**j
    candidates=[(u+m*x,v+m*y) for x,y in product((0,1),repeat=2)
                if unramified_eval(sample,(u+m*x,v+m*y),2*m)==(0,0)]
    assert len(candidates)==1
    u,v=candidates[0]
value=unramified_eval(F,(8*u,8*v),2**11)
assert value[0]%16==0 and value[1]%16==8
print("example depth-eight lift mod 1024 and ordinate mod 16",(u,v),
      tuple(v%16 for v in value))
