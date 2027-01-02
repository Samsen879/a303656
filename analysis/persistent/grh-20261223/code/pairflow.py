"""Here, after PAIRFLOW §4: python3 -I -B -S code/pairflow.py"""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from math import ceil
import sys
def c(x):return F(float.fromhex(x))
def lines(name,root):
    h,*rows=(Path(root)/('pairflow_'+name+'.csv')).read_text().splitlines()
    assert h.startswith('pairflow,'+name.replace('_',',')+',')
    r=[]
    for j,line in enumerate(rows[-53:]):
        t,x,y=line.split(',')
        x,y=c(x),c(y)
        assert j==int(t)and x==(F(2)**(j-45) if j else 0)
        assert y>=0 and (not r or y<=r[-1][1])
        r.append((x,y))
    return rows[:-53],r
def test(root):
    # Exact optimization over all histories with the extra exponents capped
    # at 2 and the 33 actions 1+h/32. No decomposition by children here.
    ps=(97,101,103,107,109,113,127)
    rows,z=lines('12_1_7_128_5',root)
    assert len(rows)==len(ps)*91
    vals={p:{}for p in ps}
    for l in rows:
        k,p,i,j,*v=l.split(',')
        assert k=='test'
        p,i,j=map(int,(p,i,j))
        assert 0<=i<=j<=12 and (i,j) not in vals[p]and len(v)==len(z)
        vals[p][i,j]=tuple(map(c,v))
    opt=[(F(h,32),(1-F(32,h))**2)for h in range(32,65)]
    # On every later round, one or more positive shifts (+7 each) suffice.
    @cache
    def direct(s,m,i,j,w):
        if s==len(ps):return F()
        p=ps[s]
        def left(t):return F(m,p-1)-(F(1,p) if t else F())
        prize=left(i)*left(j)if p>97 else F()
        a,b,d=(direct(s+1,m*k,i,j,w)for k in (1,2,3))
        slope=(b*(p-1)+d-a*p)/p**2
        assert slope>=0
        return prize+a+max(r*slope-w*t for r,t in opt)
    best=0;n=0;gaps=[]
    for h in (0,14,22,28,32,36,40,44,48,52):
        for s,p in enumerate(ps):
            for (i,j),v in vals[p].items():
                a=direct(s,1,i<5,j<5,z[h][0])
                assert 0<=a<=v[h]
                n+=1
                if a==v[h]:best+=1
                if h==0 and p==97:gaps.append(v[h]/a)
    print('check',n,best,direct.cache_info().misses,ceil(max(gaps)*10**9))
def multi(root):
    # Untruncated optimal action r=2 at price 0 gives a closed check on
    # simultaneous success multiplicities, independently of the jump routine.
    rows,z=lines('14_1_9_128_5',root)
    ps=[p for p in range(307,512) if all(p%d for d in range(2,23))]
    @cache
    def free(p,i,j):
        t=y=w=F(1);s=F()
        for q in ps[ps.index(p):]:
            s+=y/(q-1)**2-(i+j)*t/((q-1)*q)+F(i*j,q*q)
            t*=1+F(2,q-1);y*=1+F(2*(3*q-1),(q-1)**2)
        return s
    # Positive price: cap each exponent at 1, retain all distinct primes.
    @cache
    def value(k,t,i,j,w):
        if k==len(ps):return F()
        q=ps[k]
        r=(F(t,q-1)-F(i,q))*(F(t,q-1)-F(j,q))
        a,b=(value(k+1,t*h,i,j,w) for h in (1,2))
        return r+a+max((b-a)*h/q-w*(1-1/h)**2 for h in (F(1),F(4,3),F(2)))
    n=0;good=set();mx=F()
    for l in rows:
        k,p,i,j,*v=l.split(',')
        p,i,j=map(int,(p,i,j));i=i<5;j=j<5
        assert k=='test'and p in ps and len(v)==53
        good.add(p)
        a=free(p,i,j)
        assert 0<a<=c(v[0]);n+=1
        mx=max(mx,c(v[0])/a)
        for m in (26,35,41,46):
            a=value(ps.index(p),1,i,j,z[m][0])
            assert a<=c(v[m]);n+=1
    assert len(rows)==120*len(good) and len(good)<len(ps)
    print('multi',len(ps),len(good),n,ceil(mx*10**9),value.cache_info().misses)
def tangents():
    a=b=F()
    pts=[]
    for i in (1,2,4,8,12,16):
        x=F(i,48);c=2*x/(1+x)**3;d=x*x*(x-1)/(1+x)**3
        y=(b-d)/(c-a)
        pts.append((y,c*y+d));a,b=c,d
    pts.append((F(1),c+d))
    assert pts==[(F(47,4608),0),(F(20537,661788),F(15,18383)),(F(1264,20511),F(7,2279)),(F(601,4950),F(3,275)),(F(101,494),F(7,247)),(F(29,101),F(5,101)),(1,F(1,4))]
    for i in range(257):
        d=F(i,256)
        b=max(d*x-y for x,y in pts)
        assert all(d*x-(x/(1+x))**2<=b for x in (F(j,256) for j in range(257)))
    print('tangent',257**2)
def price(names,root):
    t=(F(1,5)+F('0.171661537642'))**2
    assert t<F('.13814')
    for name in names:
        rows,v=lines(name,root)
        assert not rows
        best=min((b+t*a,a,b)for a,b in v)
        print(name,ceil(v[0][1]*10**18),best[1],ceil(best[2]*10**18),ceil(best[0]*10**18))
if __name__=='__main__':
    root='.work' if len(sys.argv)>1 else 'code/receipts'
    test(root)
    multi(root)
    tangents()
    price(sys.argv[1:]or['40_2_24_128_1','40_2_24_128_3','40_2_24_128_5','40_4_24_256_5'],root)
