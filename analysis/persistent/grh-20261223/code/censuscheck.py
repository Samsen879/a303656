"""Here: python3 -I -B -S code/censuscheck.py 128 256"""
import csv, sys
from fractions import Fraction as F
from itertools import groupby
from math import ceil, gcd, lcm, prod
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowclip import direct, S
from splitvariance import Z, fk, fac, R, ratio, load, up
from holdcheck import read, lg
from sharedsample import checkharm

def verify(a,b,mode):
    assert mode in ('sample','run') and 128<=a<b<=8192 and lg(a)==lg(b-1)
    j=lg(a)+31
    src=Path(__file__).parent
    w=Path('.work')
    x=1<<j
    nums=(src/'critical.hpp').read_text().split('floors[]={')[1].split('}')[0]
    v=list(map(int,nums.split(',')))
    assert len(v)==6 and all(k**25<=1<<(16*i)<(k+1)**25 for i,k in enumerate(v,38))
    assert prod(fk.primes_upto(73)[11:])>1<<43
    assert prod(fk.primes_upto(41)[1:])>1<<43
    def data(s):return (w/f'view_{a}_{b}_{mode}.{s}').read_text().splitlines()
    c=a;tot=[0]*6;hist={}
    for line in data('stat'):
        row=line.split()
        if row[0]=='part':
            i,k,n,rare,terms,small,high,union=map(int,row[1:])
            assert i==c<k<=b and max(small,high)<=union<=min(small+high,rare)
            assert 0<=rare<=min(n,terms) and n<(1<<33)
            c=k
            tot=[r+s for r,s in zip(tot,[n,rare,terms,small,high,union],strict=True)]
            if i<4096:
                if mode=='run':
                    blocks,admit,_,cells=read(i,k)
                    assert n==sum(blocks.values()) and admit>=rare
                    assert rare==sum(t[2] for t in cells.values()) and small==sum(t[4] for t in cells.values())
                    f=R/f'rowsrun_{i}_{k}_run.fees.rows'
                else:
                    f=w/f'census_{i}_{k}_sample.fees.rows'
                    d=(w/f'census_{i}_{k}_sample.txt').read_text().splitlines()
                    assert int(d[0].split()[2])==n
                    assert small==sum(int(y.split()[7]) for y in d if y.startswith('cell'))
                assert list(map(int,f.read_text().split()[:3]))==[j,rare,terms]
            elif mode=='run':
                f=R/f'fold{i}_{k}.csv'
                rows=list(csv.reader(f.open()))
                assert rows[-1]==['done',str(n)]
                assert n==sum(int(y[4]) for y in rows if y[0]=='block')
            else:
                f=w/f'spaced{i}_{k}.csv'
                rows=list(csv.reader(f.open()))
                C6=High=Union=Rare=0
                for y in rows:
                    if y[0]!='sample':continue
                    p,q,h,g=map(int,y[1:])
                    assert fk.is_inert(p) and fk.periods(p)==(h,g) and fk.top_prime(p)==q
                    M=p//2;C=M//lcm(h,g);P=M*M//(h*g)
                    C6+=C**6>x;High+=P**25>x**16
                    Union+=C**6>x or P**25>x**16;Rare+=2*P**3>p
                assert rows[-1]==['done',str(n)] and (C6,High,Union,Rare)==(small,high,union,rare)
        elif row[0]=='total':
            assert list(map(int,row[1:]))==[j,a,b,*tot] and c==b
        elif row[0]=='hist':
            assert row[2] not in hist and int(row[1])==j
            hist[row[2]]=list(map(int,row[3:]))
        else:
            assert row[0]=='rows' and int(row[1])==j
            count,active,expensive,covered=map(int,row[2:])
    n,rare,terms,small,high,union=tot
    assert active==terms and covered==high and set(hist)=={'C6','high','union'}
    print('j blocks positions rare terms C6 high union distinct over-Y visits')
    print(j,a,b,*tot,count,expensive)
    pairs=[list(map(int,s.split())) for s in data('pairs')]
    assert pairs==sorted(pairs)
    for d,p,q,u,v0 in pairs:
        assert fk.is_inert(p) and a<<31<p<b<<31 and fk.top_prime(p)==q
        h,g=fk.periods(p)
        assert lcm(h,g)==d and (p//2//h,p//2//g)==(u,v0)
    print('type count groups singleton_groups pairs maximum shared large dual same')
    for key,num in zip(('C6','high','union'),(small,high,union),strict=True):
        N,D,T,Y,k,_,big,dual,same=hist[key]
        assert N==num and 0<=T<=D<=num and big<=num
        groups=seen=cnt=du=rep=0;mx=int(T>0)
        for d,t in groupby(pairs,key=lambda r:r[0]):
            cs=[gcd(u,v0) for _,p,q,u,v0 in t if key=='union' or
                (gcd(u,v0)**6>x if key=='C6' else (u*v0)**25>x**16)]
            if len(cs)<2:
                assert key!='union'
                continue
            assert len(cs)==len(set(cs))
            checkharm(d,x,cs)
            groups+=1;seen+=len(cs);cnt+=len(cs)*(len(cs)-1)//2;mx=max(mx,len(cs))
            factors=[max(fac(c)) for c in cs if c>1 and max(fac(c))**6>x]
            du+=len(factors)*(len(factors)-1)//2;rep+=len(factors)-len(set(factors))
        assert (D-T,N-T,Y,k,dual,same)==(groups,seen,cnt,mx,du,rep)
        print(key,*hist[key])
    A=[]
    for i,l in enumerate(data('var')):
        t,k,*r=map(int,l.split())
        assert t==j and k==i and len(r)==21 and r[:2]==[n,rare]
        assert 0<=r[7]<=r[8] and r[8]-r[7]<=2*(r[2]+r[3])
        assert r[5]<=r[6] and r[15]<=r[16]<=r[14] and r[9]<=r[8] and r[17]<=r[16]
        if a==128 and b==256 and mode=='run':assert r==load(32,256)[38,i]
        A.append(r)
    assert len(A)==3 and A[0][2:4]==[active,count]
    for i in (2,3,4,5,6,7,8,13,14,15,16):assert A[0][i]==A[1][i]+A[2][i]
    for i in (9,17):assert A[0][i]==max(A[1][i],A[2][i])
    clips=[]
    for i,l in enumerate(data('clip')):
        t,k,*r=map(int,l.split())
        assert t==j and k==i and len(r)==17
        rows,vis,f,base,pos,z,nz,lin,ties,l0,h0,l1,h1,ma,u,v0,n0=r
        assert 0<=l1<=h1<=h0 and l1<=l0<=h0 and f<=vis and ma<=h1
        assert rows==base+pos and z<=pos and nz<=pos and lin+ties<=pos
        if i>=2:assert f==0
        if ma:
            assert 0<direct(j,u,v0,n0)[-1]*S<=ma
        clips.append(r)
    assert len(clips)==6 and clips[2][1]==expensive and clips[3][1]==high
    assert clips[4][1]+clips[5][1]==high and clips[5][1]==hist['high'][2]
    solo,many=clips[:2]
    assert solo[0]==solo[1] and many[1]>=2*many[0]
    allc=[u+v0 for u,v0 in zip(solo,many,strict=True)]
    assert allc[:2]==[count,terms]
    if (a,b)==(128,256) and mode=='run':
        old=(R/'rowclip_32_256.txt').read_text().splitlines()[-2:]
        assert data('clip')[:2]==old
        print('both variance prices and both clipped rows agree in j=38')
    if allc[12]:
        print('clip share lo hi x1e9')
        for i,r in enumerate(clips):
            print(i,r[11]*10**9//allc[12],ceil(F(r[12]*10**9,allc[11])))
        v1,v2=ratio(j,A[0][8],A[0][16])
        print('variance ratios up x1e9',ceil(v1*10**9),ceil(v2*10**9))
        print('clip free active1 active2 cleared linear tied')
        print(allc[2],solo[4],many[4],allc[5],allc[7],allc[8])
        print('clip ratio up x1e9, singleton/total lo, N over Y/total lo, exact high/total lo, exact high-D-repeat/total up x1e9')
        print(ceil(F(allc[12],S)*up(-5*j,4)*10**9),
              *(r[11]*10**9//allc[12] for r in (solo,clips[2],clips[3])),
              ceil(F(clips[4][12]*10**9,allc[11])))
    print('PASS')
if __name__=='__main__':
    verify(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else 'run')
