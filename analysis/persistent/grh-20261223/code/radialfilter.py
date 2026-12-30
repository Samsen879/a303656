"""Here after bash code/radialfilter.sh 1, 2, 3:
python3 -I -B -S code/radialfilter.py check | cmp - code/receipts/radialfilter_check.txt
python3 -I -B -S code/radialfilter.py price | cmp - code/receipts/radialfilter_price.txt"""
import sys,struct,hashlib
from collections import Counter,defaultdict
from pathlib import Path
from fractions import Fraction as F
from math import gcd,prod,ceil
from functools import cache
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialcount import read as oldcount,inputs,S,hi,mask,price,fk,fac,invI,ds
D=1<<28
cap=16
P=Path('code/receipts')
def read(s,test=False,powers=False):
    name,head=('radialpowersift','powers')if powers else('radialfilter','filtered')
    p=Path('.work')if test else P
    h,*lines=(p/(name+'_%d.'%s+('test'if test else'csv'))).read_text().splitlines()
    assert h==head+(',105,137,4,'if test else',15015,251,8,')+f'{s},{S},{cap}'
    assert len(lines)==cap+1
    a=[]
    for j,r in enumerate(lines):
        k,*v=map(int,r.split(','))
        assert k==j and len(v)==11 and v[0]==0 and min(v)>=0
        a.append([F(w,S)for w in v])
    return a
def reconstruct(s):
    loc=Path('.work')/('radialextra_%d.test'%s)
    rows=loc.read_text().splitlines()
    assert rows[0]==f'extra,{s},105,15,23,4,48,{D}'
    d={};reported={};saved={};pr=(11,13,17)
    for row in rows[1:]:
        key,*r=row.split(',');a,b,c,e,*rest=map(int,r)
        if key=='saved':
            saved[a]=[b,c,e,*rest]
        elif key=='delta':
            reported[a,b]=(c,e)
        else:
            assert key==('one'if a in pr else'pair')and(a,b,c)not in d
            d[a,b,c]=e
    xs=struct.unpack('<5145I',loc.with_suffix('.test.bin').read_bytes())
    assert len(d)==17640 and len(reported)==5145 and len(saved)==49
    cnt=0
    for a in range(105):
        high=0
        for i in range(48,-1,-1):
            best=max(d[l,i,a]for l in pr)
            for r in (2,3):
                L=pr[:r]
                best=max(best,sum(d[l,i,a]for l in L)-sum(d[l*t,i,a%15]for l,t in combinations(L,2)))
            high=max(high,best)
            assert reported[i,a]==(best,high)and high==xs[i*105+a]
            cnt+=high>best
    for i in range(49):
        b,c=zip(*(reported[i,j]for j in range(105)))
        assert saved[i]==[sum(x>0 for x in c),sum(b),sum(c),max(c)]
    print('delta cells and strictly improved by higher thresholds',s,len(xs),cnt)
@cache
def local(e):
    w=F(1);v=[F(1)]+[F()]*cap
    for l,a in fac(e).items():
        w*=l**a*invI(l)-(l**(a-1)*invI(l)if a>1 else 1)
        t=[x/(l+1)for x in v]
        for j,x in enumerate(v):t[min(j+1,cap)]+=x*l/(l+1)
        v=t
    if e<16384:assert w==price(e)
    assert sum(v)==1
    return [w*x for x in v]
def direct(reader=read,local_price=local):
    a=defaultdict(Counter);n=0;hit=Counter()
    big={prod([l for l in fk.primes_upto(79)[1:]if l!=omit][:j])*f
         for omit in (1,5) for j in range(5,19) for f in (1,3,7,11,15)}
    assert min(big)>8192
    for u in list(range(1,8192,2))+sorted(big):
        for q in fk.primes_upto(137)[25:]:
            if max(fac(u),default=1)>=q:continue
            for Q in (q,q*q):
                M=u*Q
                if M<4096 or gcd(2*M+1,11*13*17)>1:continue
                for s in (1,2,3):
                    if mask(M,s,105):
                        for e in (ds(u)[1:]if u<8192 else(u,)):
                            a[s,q][e]+=F(1,M*invI(u));n+=1
                            hit[gcd(e,11*13*17)]+=1
    assert len(hit)==8 and min(hit.values())>0
    for s in (1,2,3):
        d=reader(s,True)
        t=Counter()
        for (c,q),b in a.items():
            if c!=s:continue
            for e,x in b.items():
                for j,y in enumerate(local_price(e)):
                    if y:t[j]+=y*x*x
        for j in range(cap+1):assert 0<t[j]<=d[j][1],(s,j)
        print('explicit floors x1e30',s,*(int(t[j]*10**30)for j in range(cap+1)))
    print('labels by divisor',n,'counts by omitted-prime products',*sorted(hit.items()))
def art():
    n=0
    for ls in ((11,13,17),(17,19,23,29,31)):
        for e in ds(prod(ls)):
            # The artificial residue average for zero or nonzero argument.
            for v in ds(prod(ls)):
                prob=F(1);g=F(1)
                for l in ls:
                    if e%l==0:
                        g*=F(l-1,l-2)
                        prob*=F(sum(x*v%l!=1 for x in range(1,l)),l-1)
                assert prob*g>=1
                n+=1
    print('artificial unit averages',n)
def show():
    src=(P/'radialjump.txt').read_text().splitlines()
    prior={(int(v[0]),int(v[1])):list(map(int,v[4:7]))for v in map(str.split,src)
           if v[0] in ('1','2','3')and v[3]=='2'}
    V=(0,135858294475706330,298800248421814150,232865206837245859)
    for s in (1,2,3):
        d=read(s);dd=oldcount(s);old=inputs(s)
        rec=(P/f'radialextra_{s}.csv').read_text().splitlines()
        assert rec[0]==f'extra,{s},15015,105,97,8,320,{D}' and len(rec)==322
        for i,r in enumerate(rec[1:]):
            lab,*a=r.split(',');k,n,b,y,m=map(int,a)
            assert lab=='saved'and k==320-i and 0<=n<=15015 and 0<=b<=y<=m*n
            if i%40==0:print('short sieve',s,k,n,b,y,m)
        print('s log2Q degree 0..16 upper x1e18')
        for z,g in ((28,6),(32,7),(40,8),(64,10)):
            v=[sum(a[1:g+1])for a in d];u=[sum(a[1:g+1])for a in dd]
            print(s,z,*(ceil(x*10**18)for x in v))
            print('old and new totals x1e18',s,z,ceil(sum(u)*10**18),ceil(sum(v)*10**18))
            if z==64:continue
            A,t,j=prior[s,z]
            r=ceil(A-sum(old[2][1:g+1])*10**18+min(u[0],v[0])*10**18)
            assert r>0
            print('A',s,z,r)
            for K in (8,9,10,11,12,13,14,15,16):
                e=sum(v[K:])
                for k in (12,16,20):
                    B=ceil(e*10**18)+ceil(F(V[s],2**k))
                    val=hi(F(r,10**18)+(hi(F('.0004')+F(B,10**18))+F(t+j,10**15))**2)
                    print('both',s,z,K,k,ceil(e*10**18),B,ceil(val*10**15))
                    if K<=11:
                        best=sum(min(v[l],u[l])for l in range(K,11))+min(u[11],sum(v[11:]))
                        B=ceil(best*10**18)+ceil(F(V[s],2**k))
                        val=hi(F(r,10**18)+(hi(F('.0004')+F(B,10**18))+F(t+j,10**15))**2)
                        print('min',s,z,K,k,ceil(best*10**18),B,ceil(val*10**15))
if __name__=='__main__':
    if sys.argv[1:]==['check']:
        for s in (1,2,3):reconstruct(s)
        art();direct()
    else:
        assert sys.argv[1:]==['price'];show()
    print('PASS')
