"""Exact arithmetic controls for the three pinned Wave 338 scopes."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import floor, gcd, isqrt, lcm
from pathlib import Path
import ast
import json

ROOT=Path(__file__).resolve().parent


def logs(n):
    x=F(n-1,n+1)
    lo=2*sum(x**(2*i+1)/(2*i+1) for i in range(90))
    return lo,lo+2*x**181/(181*(1-x*x))


def overlap():
    onset=79000000
    lo2,hi2=logs(2)
    lengths=[]
    for b in (3,5):
        lo,hi=logs(b)
        minimum=(F(99,100)*onset*lo2-2*hi2)//hi+1
        maximum=(F(99,100)*onset*hi2-2*lo2)//lo+1
        assert minimum==maximum
        lengths.append(minimum)
    assert lengths==[49345015,33683213]
    c=F(99,100)*F(693147,10**6)*onset
    a,b=F(91,100)*c,F(621,1000)*c
    assert a-16>b-11>0
    cap=1/(b-11)+F(7,40)/(a-16)
    assert cap>=max(1/(a-16)+F(7,40)/(b-11),1/(a-16)+F(1,8)/(b-11))
    Delta=1/a+1/b-cap
    assert Delta>0
    pos=lambda x:max(x,0)
    for x,y,D in product(range(13),repeat=3):
        assert pos(x+y-D)>=pos(x-D)+pos(y-D)
        assert x+y-pos(x-D)-pos(y-D)==min(x,D)+min(y,D)
    p=67108837
    assert p<2**26 and 3**16<2**26
    assert all(p%q for q in range(2,isqrt(p)+1))
    assert p-1==4*3*19*294337 and all(294337%q for q in range(2,isqrt(294337)+1))
    d=p*3**16

    def order(g,m,candidate):
        assert pow(g,candidate,m)==1
        for q in (2,3,19,294337):
            while candidate%q==0 and pow(g,candidate//q,m)==1:
                candidate//=q
        return candidate

    k3,k5=order(3,p,p-1),order(5,d,lcm(p-1,2*3**15))
    assert (k3,k5)==(33554418,320979482214084)
    assert pow(3,16,d)==pow(3,16+k3,d) and pow(3,15,d)!=pow(3,15+k3,d)
    rebates=[]
    for length,transient,k,A in zip(lengths,(16,0),(k3,k5),(a,b)):
        r=(length-transient)%k
        discrepancy=F(r*(k-r),k*length*length)
        rebates.append(1/A-discrepancy)
    r,s=rebates
    assert r>Delta/2>s
    gap=pos(r-Delta/2)+pos(s-Delta/2)-pos(r+s-Delta)
    assert floor(10**18*gap)==8345678551

    # Reconstruct the short reciprocal mass by a direct integral upper bound.
    Z,G=2**26,10**16
    flags=bytearray(b"\1")*(Z//2)
    flags[0]=0
    for p0 in range(3,isqrt(Z)+1,2):
        if flags[p0//2]:
            index=p0*p0//2
            flags[index::p0]=bytes((len(flags)-1-index)//p0+1)
    stock=G
    for i,isp in enumerate(flags):
        if not isp:
            continue
        prime=2*i+1
        power=prime
        while power<=Z//prime:
            power*=prime
        stock=(stock*(prime*power-1))//(power*(prime-1))
    assert sum(flags)==3957808 and stock==160489855171518890
    # Up-convert log(r) after scaling r into atanh's short interval.
    def upper_ln(r):
        j=0
        while r>=2:
            j+=1
            r/=2
        return j*hi2+logs(r)[1]
    def odd_upper(n):
        return sum(F(1,2*j+1) for j in range(1024))+upper_ln(F(n-1,2047))/2
    mass=2*F(stock,G)-odd_upper(Z)-odd_upper(Z//4)
    assert floor(10**9*mass)==13498440271
    assert floor(2*10**18*Delta*mass)==451479697471
    raw=573514406411769030
    assert isqrt((16*raw*10**18)//(783**2))+2==3868747583488028
    for i in (0,1,2,3,4,5,7,8,11,15):
        X=16+F(i,16)
        for shift in (0,1,28,52):
            assert floor(2*X-shift)-floor(X-shift)==floor(2*X)-floor(X)
    print("rank overlap, native orders and excess tick floor",k3,k5,floor(10**18*gap),floor(10**9*mass))


def native727():
    p=727
    stride=550341792
    assert all(p%q for q in range(2,isqrt(p)+1))
    def many(x,n,m):
        y=(1,0)
        while n:
            if n%2:
                y=mul(y,x,m)
            x=mul(x,x,m)
            n//=2
        return y
    def mul(x,y,m):
        return ((x[0]*y[0]+10*x[1]*y[1])%m,(x[0]*y[1]+x[1]*y[0])%m)
    def V(k,m):
        n=581+stride*k
        a,b5=mul(many((7969,2520),99,5*m),many((39480499,12484830),n,5*m),5*m)
        b,rem=divmod(b5,5)
        assert not rem
        d=(a*a-250*b*b)%m
        assert d==pow(31,198,m)
        return (100*b**4+36*d*b*b+5*d*d)%m
    beta=(39480499,12484830)
    assert many(beta,stride,p*p)==(1,668*p)
    assert (25*(V(1,p*p)-V(0,p*p)))%(p*p)==50*p
    first=(-pow(50,-1,p)*404)%p
    second=(-pow(50,-1,p)*274)%p
    cap=first+second*p
    assert (first,second,cap)==(21,169,122884)
    quotients=[]
    for k,e,scale_digit,normalized_digit in ((0,2,404,249),(first,3,274,446),(cap,4,223,294)):
        mod=p**e
        v=V(k,mod)
        assert (25*v)%mod==scale_digit*p**(e-1)
        normalized=v*pow(pow(31,396,mod),-1,mod)%mod
        assert normalized==normalized_digit*p**(e-1)
        quotients.append(normalized_digit)
    size=p*p
    shell=[0,0,0]
    prefixes=[]
    for k in range(size):
        label=0 if k%p!=first else (2 if k==cap else 1)
        shell[label]+=1
        if k in (cap-1,cap):
            prefixes.append(shell[0]+shell[2])
    assert shell==[527802,726,1] and prefixes==[122715,122716]
    assert 581+stride*cap==67628200768709
    print("native 727 digits, normalized quotients, shells and endpoints",first,second,quotients,shell,prefixes)


def frozen_d13():
    src=json.loads((ROOT/"sources/wave-337/fixtures-d13.json").read_text())
    N,g,H,A,sigma,F0,EL,EU=(int(src[k],16) for k in ("N","g","H","A","sigma","F","EL","EU"))
    txt=(ROOT/"sources/2685/ROOT_REPLAY.txt").read_text()
    phases={}
    old={}
    for line in txt.splitlines():
        if line.startswith("B3117_PHASE "):
            _,j,s,a,b,n,v,k=line.split()
            phases[int(j),int(s)]=tuple(map(int,(a,b,n,v)))
            assert k=="8"
        if line.startswith("B3117_OLD_PHASE "):
            _,j,s,n=line.split()
            old[int(j),int(s)]=int(n)
    assert sorted(phases)==sorted(old)==list(product(range(1,4),(1,17)))
    truth=json.loads((ROOT/"sources/2685/block31_17_receipts.json").read_text())
    s=17
    assert N%17**2==0 and N%17**3!=0
    left=(11,41,47,61)
    right=(23,31,37)
    pools={}
    for p in (*left,*right,79,97,89,67):
        sq={a*a%p for a in range(1 if p==41 else 0,p)}
        entries=[]
        for l in range(1,p):
            e=F0*s*l%p
            r=(g*N*pow(e,-1,p)-13*H*e)%p
            if {(sigma-r*r)%p,(sigma+52*A-r*r)%p}<=sq:
                entries.append(l)
        pools[p]=entries
    gates_line=next(l for l in txt.splitlines() if l.startswith("B3117_GATES "))
    assert list(pools.items())==ast.literal_eval(gates_line.split(" ",1)[1])

    def offsets(a,b,primes):
        M=lcm(*primes)
        basis=[(M//p)*pow(M//p,-1,p) for p in primes]
        return sorted((sum(x*y for x,y in zip(basis,row))-a)*pow(b,-1,M)%M
                       for row in product(*(pools[p] for p in primes)))

    P,Q=lcm(*left),lcm(*right)
    assert (P,Q,P*Q)==(1293017,26381,34111081477)
    data=defaultdict(lambda:[0,0,0,1])
    mod=int(truth["full_modulus"],16)
    assert mod.bit_length()==3635
    for phase,(a,b,n,phase_visits) in phases.items():
        assert b*(n-1)<2**64<=a<=a+b*(n-1)<2**65
        assert EL<=F0*s*a<=F0*s*(a+b*(n-1))<=EU
        assert b%17==b%19==0
        u=F0*a
        r17=17*((g*(N//289)*pow(u,-1,289)-13*H*u)%289)
        assert sigma%17==9 and ((sigma+52*A-r17*r17)%17**3)==2*17**2
        r19=(g*N*pow(F0*s*a,-1,19)-13*H*F0*s*a)%19
        assert (sigma-r19*r19)%19==(sigma+52*A-r19*r19)%19==11
        assert sum((n+450-r)//451 for r in offsets(a,b,left[:2]))==old[phase]
        ll,rr=offsets(a,b,left),offsets(a,b,right)
        assert (len(ll),len(rr))==(11520,960)
        inv=pow(P,-1,Q)
        rot=sorted(t*inv%Q for t in rr)
        twice=rot+[x+Q for x in rot]
        whole,tail=divmod(n,P*Q)
        for job in (j for j in truth["jobs"] if tuple(j["label"][:2])==phase):
            _,_,k=job["label"]
            section=ll[k*1440:(k+1)*1440]
            visit=whole*len(section)*len(rr)
            for r in section:
                j0=r*inv%Q
                count=max(0,(tail+P-1-r)//P)
                visit+=bisect_left(twice,j0+count)-bisect_left(twice,j0)
            assert visit==job["visited"]
            assert [job["start"],job["step"],job["size"]]==[a,b,n]
            residue=int(job["residue"],16)
            assert gcd(residue,mod)==1
            assert sha256(format(residue,"x").encode()).hexdigest()==job["digest"]
            v,w,c,z=data[phase]
            data[phase]=[v+visit,w+job["screened"],c+job["terms"],z*residue%mod]
        assert data[phase][0]==phase_visits
    full=1
    for (j,s),(v,w,c,z) in data.items():
        assert truth["phases"][f"{j}/{s}"]==dict(visited=v,screened=w,terms=c,residue=format(z,"x"))
        full=full*z%mod
    assert full==int(truth["combined"],16) and gcd(full,mod)==1
    assert sum(old.values())==722071857395 and len(truth["jobs"])==48
    assert sum(x[0] for x in data.values())==1319760274
    assert sum(x[2] for x in data.values())==4067910
    print("exact D13 phase visits and original ledger",[(k,data[k][0],old[k]) for k in sorted(data)])


if __name__=="__main__":
    overlap()
    native727()
    frozen_d13()
