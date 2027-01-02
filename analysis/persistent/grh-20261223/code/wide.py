"""Here: bash code/wide.sh. For the original grid check, python3 -I -B -S code/wide.py old"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from math import lcm,gcd,prod
import random
import struct
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import fk,band,read,exact,total
K=2**38
R=2**31
cuts=[3,5,37,101,251,401,601,751,1001,1401,2001,3001,5001,7501,
    9974,15001,20001,30001,50001,70001,100001,150001,200001,300001,500001,700001,
    1000001,2000001,4000001,8000001,2**24,2**27,2**30,2**33,2**37,2**40]

def prefix(p):
    if p in (5415470351,8705089891):return 8
    return p.bit_length()-24+int(p>4000000000)

def pack(i,rows,prefix='.work/tiny'):
    left=i*R or 10**7;right=(i+1)*R
    fmt='<'+str(3+2*len(cuts))+'Q'
    body=bytearray()
    def write(x):
        assert x>=0
        while x>>7:body.append(128+(x&127));x>>=7
        body.append(x)
    pos=[];size=[];k=0
    for stop in cuts[1:]+[2**45]:
        pos.append(struct.calcsize(fmt)+len(body));size.append(k)
        t=1;idx=0
        while k<len(rows) and rows[k][1]<stop:
            p,q,h,g=rows[k]
            assert left<p<right and p%4==3 and p//2%h==p//2%g==0 and p//2%q==0
            a=(p-1)//(4*h);b=(p-1)//(4*g)
            body.append(min(10,a)+11*min(10,b)+(128 if q!=t else 0))
            if q!=t:
                write((q-t)//2-1)
                idx=left//(4*q);t=q
            write(p//(4*q)-idx)
            idx=p//(4*q)
            if a>=10:write(a-10)
            if b>=10:write(b-10)
            k+=1
    assert k==size[-1]==len(rows)
    Path(f'{prefix}{i}.pack').write_bytes(struct.pack(fmt,2026122601,left,right,*pos,*size)+body)

def verify(rows):
    ordered=sorted(rows,key=lambda x:(x[1],x[0]))
    rr=defaultdict(list);byq=defaultdict(list)
    for z in ordered:
        rr[z[0]//R].append(z);byq[z[1]].append(z)
    for i in range(K//R):pack(i,rr[i])
    diag=defaultdict(lambda:[0,F()]);tab=defaultdict(lambda:[0,F()])
    def inc(v,c):
        v[0]+=1;v[1]+=c
    for q,group in byq.items():
        k=band(q)
        for x in group:
            p,_,a,b=x;j=prefix(p)
            inc(diag[k,j],exact(x,x))
            for y in group:
                t,_,c,d=y;l=prefix(t)
                kind=0 if a==b and c==d else 1 if a==b or c==d else 2 if a*d==b*c else 3
                inc(tab[k,min(j,l),max(j,l),kind],exact(x,y))
    for threshold in (1,5,16,10**4):
        with open('.work/tiny.csv','w') as f:
            subprocess.run(['.work/wide_test','128','0','35','2','18',str(K),str(threshold),'.work/tiny'],
                           stdout=f,stderr=subprocess.DEVNULL,check=True)
        header,bands,t,d=read('.work/tiny.csv')
        assert header==(10**7,K,23,2) and len(byq)==sum(v[0] for v in bands.values())
        for real,expect in ((t,tab),(d,diag)):
            assert real.keys()==expect.keys()
            for key,(n,l,h) in real.items():
                m,p=expect[key]
                assert n==m and l<=p<=h,(key,n,l,h,m,p)
    print(len(ordered),'labels',sum(len(v)**2 for v in byq.values()),'terms four thresholds PASS')

def tests():
    ps=set([5415470351,8705089891])
    for i in (0,1,2,3,7,15,37,58,127):
        x=(R*i or 10**7)
        ps.update(p for p in range(x+3,x+4003,4) if fk.is_inert(p))
    for hi in (4*10**9,K):
        ps.update(p for p in range(hi-3997,hi,4) if fk.is_inert(p))
    verify([(p,fk.top_prime(p),*fk.periods(p)) for p in ps])
    rng=random.Random(20261226)
    d={}
    for q in [3,5,7,11,31,37,97,101,179,509,701,1009,4093,10007,65537,262147]:
        ls=[t for t in (3,5,7,11,13,17,19,23,29,31,47,83,179,251,631,6311,65537) if t<q]
        if not fk.is_prime(q):continue
        for i in range(75):
            h,g=rng.choice([(q,q),(q,1),(1,q),(q*q,q),(q,q*q)])
            if 2*max(h,g)>K:continue
            for _ in range(9):
                if not ls:break
                l=rng.choice(ls)
                a,b=rng.choice([(1,l),(l,1),(l,l)])
                if 2*lcm(h*a,g*b)<K:h*=a;g*=b
            D=lcm(h,g)
            c=2*rng.randrange(((K-1)//(2*D)+1)//2)+1
            p=2*c*D+1
            if p>10**7:d[p]=p,q,h,g
    for z in (5*3**21,7*3**19*5,11*5**14):
        d[2*z+1]=2*z+1,max(fk.factorize(z)),z,z
    verify(list(d.values()))
    # The 128-bit shifted division fallback is checked on its entire width range.
    for i in range(70,74):
        for _ in range(10000):
            a=rng.randrange(2**i,2**(i+1));b=rng.randrange(a,2**74)
            t,r=divmod(a<<48,b)
            assert (t<<10)+(r<<10)//b==(a<<58)//b
    primes=fk.primes_upto(50)[1:]
    def maximum(i,n,m,t):
        v=t
        for k in range(1,m+1):
            n*=primes[i]
            if n>K//10:break
            v=max(v,maximum(i+1,n,k,t*(k+1)))
        return v
    assert maximum(0,1,35,1)==1024 and prod(primes[:10])>K//10
    print('shift arithmetic 40000, odd divisor bound 1024 PASS')

def old():
    _,a,t,d=read('code/receipts/dyad.csv')
    header,b,z,h=read('.work/old_packed.csv')
    assert header==(10**7,4000000000,23,2)
    assert a==b and t==z and d==h
    print(len(t),'packed cells',len(d),'packed diagonals exactly equal, terms',total(t)[0])

if __name__=='__main__':
    if len(sys.argv)==1:tests()
    elif sys.argv[1]=='old':old()
    else:raise ValueError
