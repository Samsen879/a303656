R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p=79

def pell(n,m):
    def mul(a,b):
        y,z=a
        w,v=b
        return (y*w+250*z*v)%m,(y*v+z*w)%m
    a,b=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def A(k,m):
    _,z=pell(2*(R+M*k),m)
    u=z*pow(3,-1,m)%m
    return (1+30*u*u)%m


from math import isqrt,lcm
def unit(D):
    a0=isqrt(D); m=0; den=1; a=a0
    p0,p1=0,1; q0,q1=1,0
    while True:
        p0,p1=p1,a*p1+p0; q0,q1=q1,a*q1+q0
        if p1**2-D*q1**2==1: break
        m=den*a-m;den=(D-m*m)//den;a=(a0+m)//den
    hi=1 << (( (2*p1).bit_length()+2)//3+1);lo=2
    while lo<hi:
        u=(lo+hi)//2
        if u**3-3*u<2*p1:lo=u+1
        else:hi=u
    t,z=2*p1,2*q1
    if lo**3-3*lo==2*p1 and (lo*lo-4)%D==0:
        w=isqrt((lo*lo-4)//D)
        if w*w*D==lo*lo-4 and (lo-w)%2==0 and w:
            t,z=lo,w
    m=isqrt(t-2);w=isqrt((t+2)//D)
    eta=(m,w) if m*m==t-2 and w*w*D==t+2 and (m-w)%2==0 else None
    return (t,z),eta
def protected(p):
    assert p>3 and all(p%i for i in range(2,isqrt(p)+1))
    assert pell(M,p)==(1,0)
    x=A(0,p)
    return 5*x%p,(5*x-4)%p
def row(D,e,eta,p,sign):
    mul=lambda a,b: ((a[0]*b[0]+D*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    e=tuple(x*pow(2,-1,p)%p for x in e)
    v=(1,0) if sign==0 else tuple(x*pow(2,-1,p)%p for x in eta)
    target=protected(p)[sign];start=v; allowed=set();n=0
    squares={x*x%p for x in range(p)}
    while True:
        if (target-(2*v[0])**2)%p in squares:allowed.add(n)
        n+=1;v=mul(v,e)
        if v==start:break
        assert n<=2*(p+1)
    return n,allowed
fields=[D for D in range(5,12001,8)
        if not any(D%(p*p)==0 for p in range(2,isqrt(D)+1))]
inert=[D for D in fields if pow(D,39,79)==78]
assert (len(fields),len(inert))==(1216,597)
assert sum(unit(D)[1] is not None for D in inert)==260

from collections import Counter
from pathlib import Path
import json
table=json.loads(Path(__file__).with_name("certificates.json").read_text())
assert set(map(int,table))==set(inert)
stats=Counter()
for ds,branches in table.items():
    D=int(ds)
    e,eta=unit(D)
    assert e[0]**2-D*e[1]**2==4 and e[0]%2==e[1]%2
    assert len(branches)==2
    if eta is not None:
        assert eta[0]**2-D*eta[1]**2==-4 and eta[0]%2==eta[1]%2
    for sign,ps in enumerate(branches):
        if sign and eta is None:
            assert ps==[]
            continue
        assert 1<=len(ps)<=3 and len(set(ps))==len(ps) and all(p<=4000 for p in ps)
        rows=[row(D,e,eta,p,sign) for p in ps]
        L=lcm(*(o for o,_ in rows))
        if len(ps)==2:
            from math import gcd
            (a,sa),(b,sb)=rows
            g=gcd(a,b)
            assert {n%g for n in sa}.isdisjoint(n%g for n in sb)
        else:
            assert L<=12000 or len(ps)==1
            assert not any(all(n%o in allowed for o,allowed in rows) for n in range(L))
        stats[len(ps)]+=1
assert stats=={1:304,2:546,3:7}
assert sum(stats.values())==857
print("1216 fields; 619 eliminated at 79; 597 checked, with 857 sign certificates", dict(sorted(stats.items())))
