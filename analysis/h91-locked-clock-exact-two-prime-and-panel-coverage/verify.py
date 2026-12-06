import hashlib, math, pathlib, runpy, sys
from fractions import Fraction as F
p=pathlib.Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(p))
E,S,pell,mul,W=(r[k] for k in ("E","S","pell","mul","W"))
r["frozen_controls"]()
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
Q=1621*(10079*1439*90227)**2
def read(a,m):return W(pell(E+S*(t0+T0*a),m)[1])%m
def valuation(a,p):
    assert a
    h=0
    while a%p==0:h+=1; a//=p
    return h
def orbit(p):
    start=pell(E+S*t0,p)
    v=start
    step=pell(S*T0,p)
    labels=[]
    for i in range(1,p+2):
        if W(v[1])%p==0:labels.append(i-1)
        v=mul(v,step,p)
        if v==start:return i,labels
    raise AssertionError((p,"unclosed orbit"))
def char(v,p):return pow(v%p,(p-1)//2,p)
def factors(v):
    fs=[]
    k=2
    while k*k<=v:
        if v%k==0:
            fs.append(k)
            while v%k==0:v//=k
        k+=1 if k==2 else 2
        assert k<=90229
    if v>1:fs.append(v)
    return fs

ds=[]
for p,d,rows in (
  (5399,2699,[(562,491,788,4529484,3530),(1850,1068,4611,5405248,4127)]),
  (10531,2633,[(1191,2731,9346,16831327,7132),(2404,2369,1185,17172197,4386)])):
    assert char(11,p)==p-1 and math.gcd(p,Q)==1
    assert orbit(p)==(d,[row[0] for row in rows])
    x,z=pell(S*T0*d,p*p)
    assert x==1 and z%p==0 and z!=0
    for a,g,slope,b,g2 in rows:
        assert read(a,p*p)==g*p
        assert ((read(a+d,p*p)-g*p)//p)%p==slope
        assert b==a+d*(-g*pow(slope,-1,p)%p)
        assert read(b,p**3)==g2*p*p
    ds.append(F(2*p,d*(p+1)))
    print(p,d,rows)

assert math.gcd(2699*5399,2633*10531)==1
I=ds[0]*ds[1]
U=sum(ds)-I
assert ds==[F(5399,7287300),F(10531,13865378)]
assert I==F(56856869,101041169099400) and U==F(151544875253,101041169099400)
print("all depth union:",U,"overlap:",I,"complement:",1-U)
sf=factors(S); tf=factors(T0)
assert len(sf)==98 and tf==[197,229,719,761,811,1439,1621,5039,10079,90227]
sin=[p for p in sf if p>2 and char(11,p)==p-1]
tin=[p for p in tf if p>2 and char(11,p)==p-1]
assert len(sin)==51 and len(tin)==7
assert all(orbit(p)[1]==[] for p in sin+ [3,5,11,23])
for p in tin:
    if p in (1439,10079,90227):
        assert orbit(p)==(1,[0]) and read(0,p**3)%p**2==0 and read(0,p**3)!=0
        assert pell(S*T0,p**3)==(1,0) and valuation(Q,p)==2
    else:
        assert orbit(p)[1]==[]
print("exponent support: 51 inert primes in S, seven in T0; no forced odd cofactor")
for u,v in [(11426974581847,(1,2)),(5657542509113,(0,2))]:
    assert u%25799==2806
    assert tuple(valuation(read(u,p**3),p) for p in (25799,51599))==v
print("shared lower-prime digit controls: (1,2) and (0,2)")

u=11097626709264779216486
stride=22973101116504351702187
g=5399*10531
m=10613616319991922918028744
x,y=4925978926505699460561351,1168404913621012873837240
mod=Q*g*g*m
w=read(u,mod)
assert w%(Q*g*g)==0 and w//(Q*g*g)==(x*x-11*y*y)%m
assert (g*x%88,g*y%88)==(3,0)
assert pell(S*T0*stride,mod)==(1,0)
print("signed local survivor: exact cofactor residue is constant on the full progression")
