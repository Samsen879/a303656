import hashlib,pathlib,runpy,sys
from math import gcd,lcm
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s)); r["frozen_controls"]()
E,S,pell,W,prime=(r[k] for k in ("E","S","pell","W","prime"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
Q=1621*(10079*1439*90227)**2
def trace(pow_,p):
    x,z=pell(pow_,p)
    return 2*x%p
def bnd(p):
    val=pow(10,(p-1)//2,p)
    assert val in (1,p-1)
    chi=1 if val==1 else -1
    N=p-chi
    return N//gcd(N,(20 if chi==1 else 10)*B)
def D(n,t,p):
    # Simultaneously D_j,D_{j+1}; doubling identities.
    a,b=2,t
    for c in bin(n)[2:]:
        aa=(a*a-2)%p; ab=(a*b-t)%p; bb=(b*b-2)%p
        a,b=(aa,ab) if c=="0" else (ab,bb)
    return a
def roottr(p):
    assert prime(p) and p%4==3
    dd=pow((356**2-4*49284)%p,(p+1)//4,p)
    assert dd*dd%p==(356**2-4*49284)%p
    return tuple(sorted({(-356+sign*dd)*pow(2,-1,p)%p for sign in [-1,1]}))
def pre(p,k):
    target=trace(2*A*k,p)
    return target,[(t,D(k,t,p)) for t in roottr(p)]
for p,expected in ((191,1),(156511723,26085287),(3108319,518053)):
    L=bnd(p)
    assert L==expected and pell(2*B*L,p)==(1,0)
    t,rows=pre(p,L)
    if p==191:assert t==2 and rows==[(91,91),(126,126)]
    if p in (191,156511723):assert not any(v==t for _,v in rows)
    if p==3108319:
        assert t==2 and rows==[(1520542,2),(1587421,2)]
        assert prime(3727) and pell(2*B*3727,p)==(1,0) and pell(2*B,p)!=(1,0)
        assert pre(p,3727)==(2,[(1520542,333205),(1587421,452732)])
    print("trace prefilter",p,L,t,rows)
for p,d,labels,firstchild in ((5399,2699,[562,1850],5122),(10531,2633,[1191,2404],2789)):
    assert prime(p) and gcd(Q,p)==1
    assert pell(2*B*d,p)==(1,0) and pell(2*B*d,p*p)!=(1,0)
    assert pell(2*B*p*d,p*p)==(1,0) and pell(2*B*p*d,p**3)!=(1,0)
    rows=[]
    for held in (0,firstchild):
        out=[]
        for a in labels:
            u=a+d*((held-a)*pow(d,-1,p)%p)
            w=W(pell(A+B*u,p*p)[1])%(p*p)
            assert w%p==0
            out.append(w//p)
        assert sum(e==0 for e in out)==(0 if held==0 else 1)
        rows.append(tuple(out))
    print("original depth1 vs held depth2 reads",p,rows)
u1,u2=263049410,5657542509113
p=25799;q=51599
assert u1%p==u2%p==2806 and (u2-u1)%(p*p)!=0
assert W(pell(A+B*u1,p*p)[1])%(p*p)==3379*p
assert W(pell(A+B*u2,p)[1])%p==8230
a=W(pell(A+B*u2,q**3)[1])%(q**3)
assert a%q**2==0 and a
assert pell(p-1,p*p)==(1,665124019)
print("PASS: ambient/exact trace gap, original adjustable depth, and downstream held odd digit")
