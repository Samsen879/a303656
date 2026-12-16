#!/usr/bin/env python3
"""Here: python3 -I -B -S code/symmetric.py test .work/raydata .work/symmetric ; python3 -I -B -S code/symmetric.py read code/receipts/symmetric.txt"""
from collections import defaultdict,Counter
from math import gcd,lcm,prod,isqrt,ceil
from fractions import Fraction as F
from pathlib import Path
from csv import reader
from tempfile import TemporaryDirectory
from subprocess import check_call,check_output,DEVNULL
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moment4 import fk,params,B,band,kk,rate,rho,price,divisors,fac
from symmetric_lemma import caps
from native_height import cap as height,heights

def parts(J,D):
    # Disjoint pieces, keyed only by the smaller exponent at each l | D.
    v={1:J} if J>1 else {}
    for l,e in fac(D).items():
        w={}
        for u,r in v.items():
            for i in range(e):
                if r==1:break
                t=D//l**(e-i)
                z=gcd(r,(pow(9,t,r)-1)*(pow(25,t,r)-1))
                if z>1:w[u*l**i]=z
                r//=z
                assert gcd(z,r)==1
            if r>1:w[u*l**e]=r
        v=w
    assert prod(v.values())==J
    return v

def try_parts():
    raw={}
    for D in range(3,502,2):
        J=gcd(9**D-1,25**D-1)
        for l in fac(D):
            b=gcd(pow(9,D//l,J)-1,pow(25,D//l,J)-1)
            while (z:=gcd(J,b))>1:J//=z
        J//=gcd(J,8)
        raw[D]=J
    for t in (200,300):
        with open("code/receipts/native%d.csv"%t) as f:
            it=reader(f);next(it)
            for d,j in it:
                D=int(d);assert D not in raw;raw[D]=int(j)

    for Y in (5,10**7,400000000):
        nc=nt=0;exact=Counter();upper=Counter()
        for D,J in raw.items():
            if (Y==5)!=(D<=501):continue
            r=J
            if Y>10**7:
                for p,e in fac(J).items():
                    if p<=Y:r//=p**e
            partial=parts(r,D)
            tab=defaultdict(lambda:1)
            for (h,g,sg,tg),(v,z) in heights(r,D,Y).items():
                tab[gcd(h,g)]*=v
            assert partial==tab
            for u,b in partial.items():
                upper[D,u]+=height(b,D,Y)
                for p,e in fac(b).items():
                    h,g=fk.periods(p)
                    assert p>Y and lcm(h,g)==D and gcd(h,g)==u
                    if p%4==3:exact[D,u]+=1
                    nc+=1
                nt+=1
        assert not exact-upper
        print("pieces",Y,"nonempty",nt,"primes",nc,"exact",sum(exact.values()),"height",sum(upper.values()))
        if Y==400000000:
            assert sum(exact.values())==6
            print("height surplus",upper-exact)

def points(p,Y):
    h,g,D,u,q,L,r,_=params(p)
    v=D//u
    b=max(i for i in divisors(v) if i*i<=v and gcd(i,v//i)==1)
    dense=Y>=400000000 and D>300001 and u>=v*v
    K=caps(D,u,1,Y)[2]
    raw=max(F(1),F(K*b,u))
    avg=0
    for d in divisors(r):
        x,y,k=caps(D,u,d,Y)
        v=gcd(u,d)
        z=min(K*K,K*k,K+(x-1)*(y-1)-(u//v-1))
        avg+=rho(r,d)*F(z*v,u*u)
    assert avg<=raw
    a=F(1) if dense else max(F(1),avg)
    return a,raw,[1,0,0,0,int(b==1),int(dense),int(dense and b!=1),int(a>1),int(raw>1)]

def parse(txt):
    head,*rows=txt.splitlines()
    tag,Y,Z,*scale=head.split()
    assert tag=='symmetric' and scale==['48','40','64'] and len(rows)==6
    bills=[]
    for i,z in enumerate(rows):
        tag,k,*a=z.split();a=list(map(int,a))
        assert tag=='band' and int(k)==i and len(a)==15
        n,g,r,l,h,d,s,m,t=a[:9]
        assert n>=g+r and g>=r and n>=l and n>=h+s and d>=s
        assert (g==0)==(l==0) and n-h>=t>=m>=0 and n-h-s>=m
        for j in (9,11,13):
            assert 0<=a[j]<=a[j+1]
        for j in (9,10):assert a[j]<=a[j+2]<=a[j+4]
        bills.append(a)
    return int(Y),int(Z),bills

def ref(Y,Z,rows):
    ps=fk.inert_primes(Y+1,Z)
    data=defaultdict(list);qq=set()
    for p in ps:
        h,g,D,u,q,L,r,K=params(p)
        qq.add(q);data[q,D,r].append(points(p,Y))
    C={};scale=2**88;lo=hi=F(1)
    for q in fk.primes_upto(max(qq)):
        if q==2:continue
        if q in qq:C[q]=[lo,hi]
        c=1+rate(q)/(q-1)
        lo=F(int(lo*c*scale),scale)
        hi=F(ceil(hi*c*scale),scale)
    z=[[F(0)]*15 for _ in range(6)]
    for (q,D,r),pts in data.items():
        j=band(q);w=z[j]
        for a,b,c in pts:
            for i,x in enumerate(c):w[i]+=x
        w[1]+=1;w[2]+=len(pts)>1;w[3]=max(w[3],len(pts))
        for t in (0,1):
            k=B[j]*kk(q)*C[q][t]*price(r)/((q-1)*D)
            w[9+t]+=k*len(pts)**2
            for i in (0,1):
                total=0
                for row in pts:
                    v=row[i]*2**176;x=isqrt(int(v))
                    total+=x+t*(x*x!=v)
                w[11+2*i+t]+=k*F(total**2,2**176)
    for a,b in zip(rows,z):
        assert a[:9]==b[:9],(a,b)
        for j in (9,11,13):
            assert a[j]<=2**64*b[j]<=2**64*b[j+1]<=a[j+1],(a,b,j)
    print("exact checks",Y,Z,len(ps),len(data))

def tests(build,exe):
    try_parts()
    for Y,Z in ((20,200),(200,2000),(256,5000),(5000,50000),(1990000,2000000)):
        with TemporaryDirectory(dir='.work') as d:
            path=Path(d)/"in.bin"
            check_call([build,str(Y),str(Z),str(path)],stderr=DEVNULL)
            y,z,rows=parse(check_output([exe,str(path),str(Y),str(Z)],stderr=DEVNULL,text=True))
        assert (y,z)==(Y,Z)
        ref(Y,Z,rows)

def totals(path):
    Y,Z,rows=parse(Path(path).read_text())
    total=[sum(a) for a in zip(*rows)]
    total[3]=max(a[3] for a in rows)
    for i,a in enumerate(rows+[total]):
        print(i,*a[:9],"x10^18",*[int(F(x*10**18,2**64))+(j%2) for j,x in enumerate(a[9:])])
    assert (Y,Z,total[0])==(400000000,2000000000,38443908)
    assert total[12]*125<29*2**64<total[13]*125

if __name__=="__main__":
    assert __debug__
    if sys.argv[1]=='test':tests(*sys.argv[2:])
    else:totals(sys.argv[2])
