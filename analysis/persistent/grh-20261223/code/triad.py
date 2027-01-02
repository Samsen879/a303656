"""Here: python3 -I -B -S code/triad.py 8 (full after both triad.sh runs: omit 8)"""
import sys,csv
from collections import defaultdict,Counter
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil,prod,gcd
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalar import two_neg
from moments import fk,fac,expbounds,logbounds,divisors
from lowkernel import inflation
root=Path(__file__).resolve().parent/'receipts'
B=1<<110
def metrics():
    eps=F(3,25)
    P=fk.primes_upto(330)[1:]
    assert P[0]==3 and 330**3>2**25
    K25=prod(max(1,inflation(t)**25/t**3) for t in P)
    assert K25<258**25 and K25**2*12**17<600**50
    assert K25**2*12**12<600**50
    assert F(4,3)**3<=3 and 2**3<37
    assert (F(4,3)/F('1.01'))**90<3**23 and F(4,3)**90<=5**23 and 2**90<=37**23
    assert F(41,16)*F('1.01')<F('2.59')
    assert (F('2.59')*2**29/600)**36<2**767
    for b,s in ((F(0),F(4,5)),(F(1,20),F(19,20))):
        r=2*(b+eps)
        assert 1-eps-r>0 and (1-eps-r)/2+2*r==s
        assert F(18,100)*(2*s-1+eps)>=b+eps
    for b,s in ((F(0),F(5,6)),(F(7,90),F(19,20))):
        assert F(1,3)+b>=F(1,3) and 2*(F(1,3)+b)+(F(1,3)-b)/2==s
    assert F(7,90)-F(1,20)==F(1,36)
    assert 2**(4*768)>800**100 and 2**(8*768)>2**100
    assert F(1,2)*20+2==12 and 10+F(5,2**767)<F('10.01')
    assert logbounds(1800)[1]<F('7.5') and logbounds(2)[0]>F('0.69')
    assert 1+1/(2*F(9,200))<13
    assert expbounds(F(1,2))[1]<2
    assert F(37,36)*8<=F(25,3) and F(3,2)*F(4,3)**3<=F(25,3)
    assert 13**25<(4*2**29)**3 and 3*F(9,2)*(26+4)<512
    # Uniform lower loss after excision (2d times both zero and power errors).
    assert 2*(F(1,2**92)+F(2,2**(3*92))+F(4,2**(3*92)))<F(1,2)
    print('K^25 x1e20/258^25 up',ceil(F(K25,258**25)*10**20))
    for J in [768,896,1024,1152,1280,1536,2048]:
        q=two_neg(F(J-1,20))
        lim=F('10.01')*600*q*(4096+512)
        assert lim<F('.0001')
        if J>=1280:assert lim<F(1,2**37)
        if J==768:assert F('10.01')*(F(1,2**18)+512*600*q)<F('.00005')
        print('J,Nexp,price x1e27 up',J,3*J//25,ceil(10**27*lim))
def floorroot(n,d):
    a=0;b=1<<((n.bit_length()+d-1)//d)
    while b-a>1:
        m=(a+b)//2
        if m**d<=n:a=m
        else:b=m
    return a
@lru_cache(None)
def weight(m,t):
    c=(1+inflation(m)**3/2**29)*(1<<30)
    n=m**(19*t)*c**20
    a=floorroot(n.numerator//n.denominator,20)
    assert a**20<=n<(a+1)**20
    return a
@lru_cache(None)
def allparts(x):
    return tuple(m for m in divisors(x) if m>=32)
def sel(lo,hi):
    U=defaultdict(Counter)
    V=defaultdict(Counter)
    n=0
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not lo<p<=hi:continue
        assert q<=31
        if n%197==0:assert fk.periods(p)==(h,g) and fk.top_prime(p)==q
        n+=1
        a,b=p//2//h,p//2//g
        for i,x in enumerate((a,b,gcd(a,b))):
            if x>=32:
                for m in allparts(x):
                    U[i][m]+=(1<<80)//p
                    V[i][m]+=1
    C={}
    for i,row in U.items():
        for m,x in row.items():
            k=m.bit_length()-1
            h=C.setdefault((0,i,k),[0,0,0,0,0,0])
            t=1+int(i==2);w=weight(m,t);r=V[i][m]
            h[0]+=r;h[1]+=1;h[2]+=w*x;h[3]+=(w+1)*(x+r)
            if (x*w,-m)>(h[4],-h[5]):h[4:]=[w*x,m]
    return n,C
def read(lo,hi):
    T=Counter();C={}
    file=root/f'triad_{lo}_{hi}.csv'
    with file.open() as f:
        for r in csv.reader(f):
            if r[0]=='counts':labels=list(map(int,r[1:]));continue
            if r[0]=='total':
                _,k,n=map(str,r)
                assert int(k) not in T
                T[int(k)]=int(n);continue
            j,i,k,n,z,a,b,u,m=map(int,r)
            assert 5<=k<38 and 0<=i<=2 and j in T and (j,i,k) not in C
            assert 0<z<=n and 2**k<m<2**(k+1) and m%2
            assert 0<u<=a<b and z*u>=a
            assert 0<b-a and (b-a)*10**8<a
            C[j,i,k]=[n,z,a,b,u,m]
    assert sum(labels)==sum(T.values())-T[0]
    n,expected=sel(lo<<31 if lo else 10**7,hi<<31)
    assert n==T[0] and expected=={s:r for s,r in C.items() if s[0]==0}
    print('segment',lo,hi,sum(labels),'q<=31',n,len(expected),'bins',len(C)-len(expected))
    del T[0]
    return T,{s:r for s,r in C.items() if s[0]},labels
def prices(U):
    def tot(t):
        n=sum(x[0] for x in t);a=sum(x[2] for x in t);b=sum(x[3] for x in t)
        return n,a*10**9//B,ceil(F(b*10**9,B))
    def row(r):
        return [v for i in range(3) for v in tot([a for j,a in r if i==j])]
    print('axis9, axis25, common. each: labels, lower, upper x1e9')
    for z in [5,8,12,16,20,24,28,32]:
        print('m>=2^',z,*row([(i,a) for (j,i,k),a in U.items() if k>=z]))
    for j in sorted({k[0] for k in U}):
        print('window',j,*row([(i,a) for (y,i,k),a in U.items() if y==j]))
    print('combined',*tot(list(U.values())))
def main():
    metrics()
    t,x,a=read(0,8)
    if len(sys.argv)>1:
        assert sys.argv[1:]==['8']
        prices(x)
        return
    u,y,b=read(8,256)
    assert not set(u)&set(t)
    t.update(u);x.update(y)
    assert sorted(t)==list(range(23,39))
    for r in (root/'pairmoment.txt').read_text().splitlines()[2:]:
        j,n=map(int,r.split()[:2])
        assert t[j]==n
    counts=[int(r['labels']) for r in csv.DictReader((root/'profile256.csv').open())]
    assert list(map(sum,zip(a,b,strict=True)))==counts and sum(counts)==10575634156
    print('total',sum(counts),'selector',sum(counts[:2]))
    prices(x)
if __name__=='__main__':main()
