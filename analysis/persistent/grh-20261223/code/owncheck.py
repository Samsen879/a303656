"""Here: python3 -I -B -S code/owncheck.py | cmp - code/receipts/owncheck.txt
First run bash code/ownhat.sh 226 6 0 18 1 with and without '30 54 76' appended.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import prod,gcd,ceil
from random import Random
from itertools import combinations,product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from singlehat import Q,support,single
from pairguard import counted,constants
from linesieve import data,root,small
from lineguard import large
def supports():
    # Enumerate unrounded squarefree supports as ordinary integers.
    z=1<<17
    w=[Q]*(z+1)
    for p in small+[2]:
        for n in range(p,z+1,p):w[n]=0
    for p in large():
        for n in range(p*p,z+1,p*p):w[n]=0
        for n in range(p,z+1,p):w[n]=w[n]*p//(p-2)
    # The independent lower sum is used only to catch a swapped ratio.
    t=support()
    for i in range(5,18):
        u,v=t[i-5];a=w[1:(1<<i)+1]
        exact=sum(x>0 for x in a)
        assert u>=exact and v*Q>=sum(a) and v>=u
    print('support 5..17 count',exact,'upper',int(u),'PASS')
    # Direct signed Selberg sum for every omitted subset at the first level.
    pr=[19,23,29,31]
    for r in range(5):
        for vec in combinations(pr,r):
            G=1+sum(F(1,p-2) for p in vec)
            lam=[F(1)]+[-F(p-1,p-2)/G for p in vec]
            val=F(0)
            for e in product(range(2),repeat=r):
                mass=prod(F(1,p-1) if t else F(p-2,p-1) for p,t in zip(vec,e))
                val+=mass*(1+sum(m*t for m,t in zip(lam[1:],e)))**2
            assert val==1/G
            assert G*sum(map(abs,lam))==1+sum(F(p,p-2) for p in vec)
    print('Selberg 16 supports PASS')
def toy():
    # Cauchy with surplus denominators, for actual congruences of 2CD+1.
    seed=Random(601025)
    wins=[0,0]
    for _ in range(128):
        r=[(a,seed.randrange(1,23)) for a in (37,41,43,47,53,59)]
        tr=sum(t for a,t in r)
        H=seed.randrange(8,65)
        den=0
        left=[0]*len(r)
        sumrhs=0
        for i in range(5):
            v=[(l,seed.randrange(1,31)) for l in (37,43,53,61,67,71)]
            p=sum(t for _,t in v)+seed.randrange(2)
            c=seed.randrange(1,17)
            m=[];b=0
            for j,(a,f) in enumerate(r):
                z=[(sum(gcd(2*(2*k+1)*a*l+1,255255*19*23)==1
                        for k in range(H)),w) for l,w in v]
                u=sum(k*w for k,w in z)
                b+=f*sum(k*k*w for k,w in z)
                m.append(u);left[j]+=c*u
            actual=sum(f*k*k for k,(_,f) in zip(m,r))
            bound=max(m)*sum(f*k for k,(_,f) in zip(m,r))
            assert actual<=min(p*b,bound)
            wins[int(p*b>=bound)]+=1
            sumrhs+=c*min(F(bound,p),b)
            den+=c*p
        assert sum(f*k*k for k,(_,f) in zip(left,r))<=den*sumrhs
    print('grouped Cauchy 128 blocks 640 cheaper-or-tie',wins,'PASS')
def table():
    logs=[]
    for suffix in ['0','30_54_76']:
        dat=Path('.work/ownhat_226_6_0_18_1_'+suffix+'.txt').read_bytes()
        ss=sha256(dat).hexdigest()
        if suffix=='0':
            src=root/'matchcells_226_6_0_5.txt'
            assert ss==next(l.split()[-1] for l in src.read_text().splitlines() if l.startswith('level 18 '))
        print(suffix,ss)
        raw=dat.decode('ascii').splitlines()
        assert raw[0].split()[-8:]==list(map(str,[226,40,6,8,18,0,2,33]))
        assert len(raw)==242
        out=[]
        for k,line in enumerate(raw[1:],144):
            t,*q=line.split()
            assert int(t)==k and len(q)==33
            out.extend(F(float.fromhex(v)) for v in q)
        logs.append(out)
    ratios=[a/b for a,b in zip(logs[1],logs[0])]
    assert max(ratios)<=1+F(1,10**8)
    print('total',len(ratios),'strict',sum(x<1 for x in ratios),
          'min max x1e9 up',ceil(min(ratios)*10**9),ceil(max(ratios)*10**9))
if __name__=='__main__':
    supports()
    toy()
    table()
