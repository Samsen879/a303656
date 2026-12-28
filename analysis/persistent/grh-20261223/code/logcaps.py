"""Here: python3 -I -B -S code/logcaps.py | cmp - code/receipts/logcaps.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import R,fk
den=59049
unit=1<<62
small=tuple(fk.primes_upto(31))[1:]
def caps():
    assert len(small)==10 and den==3**len(small)
    n=1<<10
    val=[prod(p for i,p in enumerate(small) if a>>i&1) for a in range(n)]
    assert len(set(val))==n
    def skip(a):
        # Sum of 3^(10-omega(d)) over d|n, d^2>n.
        x=0;b=a
        while b:
            if val[b]*val[b]>val[a]:x+=3**(10-b.bit_count())
            b=(b-1)&a
        return x
    bysize=[max((skip(a),a) for a in range(n) if a.bit_count()==m) for m in range(11)]
    # Direct enumeration by divisor, with the complementary divisor as a separate factor.
    hist=defaultdict(int)
    for b in range(n):
        for c in range(n):
            if not b&c and val[b]>val[c]:
                hist[val[b]*val[c]]+=den//3**b.bit_count()
    assert all(skip(a)==hist[val[a]] for a in range(n))
    assert max(bysize)==(52600,1023)
    print('small missing x59049',*[x for x,_ in bysize])
    vals=[]
    for t in range(1,7):
        for s in range(t+1):
            H=max(300001,3**s*37**(t-s))
            K=F(4,3)**s*2**max(0,t-s-1)
            v=(F('2.1')*K/(2+F(max(0,t-3),3)))**6/H
            vals.append((v,t,s))
    a,t,s=max(vals)
    assert a<1 and F('2.1')*F('1.584')<F(10,3)
    print('small t,s worst',t,s,'sixth x1e12',ceil(a*10**12))
    # Sum over odd primes >=37 of 1/(p(p-1)) <= (1/2) int_33^infty du/u^2.
    # 1/62 also works by shifting the integral two units further left.
    fac=F(1,2)*prod(1-F(2,3*l) for l in small)*F(62,61)
    assert fac<F('.238')
    print('slope x1e12',ceil(fac*10**12))
    b=(F('.238')*F(5,12)*F('.694')/255+(1+F('.238')*F('4.2'))/(2*255**2))/F('.693')**3
    assert b<F('.000857133')
    print('B x1e15',ceil(b*10**15),'uniform x1e15',ceil(b*5*10**15))
    y=F('.000857133')
    assert F('.004292827')**2>25*y*F('.00086')
    assert (1+25*y/F('.45'))*F('.008487') < F('.0943')**2
    assert F('.0081')+F('.45')*F('.00086')==F('.008487')
    print('quadratic x1e15',ceil(10**15*(1+25*y/F('.45'))*F('.008487')))
    print('PASS')
def kappa():
    # The exact maximum of kappa I(r)/D^(1/6) above 300001.
    L=tuple(l for l in fk.primes_upto(64) if l>2 and (F(4,3) if l<=31 else F(2))**6>l)
    assert L==(3,5,37,41,43,47,53,59,61)
    D=prod(L)
    x=(F(4,3)**2*2**6)**6/D
    assert D>300001 and F('.79227138')**6<x<F('.79227139')**6
    assert max(F(4,3)**36/300001,F(4,3)**36/prod(small[:6]))<x
    assert F('2.1')*F('.79227139')<F('1.664')
    print('kappa optimum',D,'sixth',x,'price units /1e6',ceil(F('2.1')*F('.79227139')*10**6))
def sample(narrow=False):
    n=0;rare=0;dtab=defaultdict(lambda:[0,0]);check=0;smax=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        n+=1;M=p//2
        h,g=fk.periods(p)
        H=h*g
        if H**3>=M**5:continue
        rare+=1
        L=tuple(fk.factorize(M))
        D=lcm(h,g);u=gcd(h,g)
        assert D*u==H
        v=isqrt((1<<124)//H)
        assert v*v*H<=1<<124<(v+1)**2*H
        W=0;A=0
        for i in range(1<<len(L)):
            d=prod(l for k,l in enumerate(L) if i>>k&1)
            if d**4>H:continue
            if narrow and (u%d or d*d>u):continue
            b=sum(d%l==0 for l in small)
            w=den//3**b+den*(d==1)
            W+=w
            A+=u%d==0 and d*d<=u
            x=dtab[d];x[0]+=1;x[1]+=v
        r=fk.factorize(D)
        q=max(r)
        I=prod(F(4,3) if l<=31 else 2 for l in r)
        price=I if q<=31 else I/2
        wt=F(W,den)
        if D>300001:
            assert A and wt**2*D**2>=price**2*H and wt**6*H>=(F('2.1')*price)**6
            check+=1
        smax=max(smax,W)
    rows=defaultdict(list)
    for d,(c,t) in sorted(dtab.items()):
        factors=fk.factorize(d)
        phi=prod(l-1 for l in factors)
        w=(2 if d==1 else 1)*3**(10-sum(l<=31 for l in factors))
        rows[d.bit_length()-1].append((d,c,t,t+c,phi,w))
    data=['window 23 %d %d %d'%(n,rare,dtab[1][1])]
    for b,T in sorted(rows.items()):
        r=[23,b,len(T),sum(v[1] for v in T)]
        for i in (2,3):
            y,d=max((x[i]*x[4],-x[0]) for x in T)
            r.extend([y,-d,sum(x[i]*x[5] for x in T),sum(x[i]**2*x[4]*x[5] for x in T)])
        data.append(' '.join(map(str,r)))
    name='commoncash' if narrow else 'logcash'
    assert data==(R/(name+'_0_1_10500000.txt')).read_text().splitlines()
    print('sample PASS',n,rare,check,len(dtab),sum(v[0] for v in dtab.values()),smax)
if __name__=='__main__':
    if sys.argv[1:]==['common']:kappa();sample(True)
    else:caps();sample()
