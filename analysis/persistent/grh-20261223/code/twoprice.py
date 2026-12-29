"""Here: python3 -I -B -S code/twoprice.py | cmp - code/receipts/twoprice.txt"""
import sys
from math import gcd,lcm,isqrt,ceil,prod
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import R,fk,I,divisors,root
from moments import fac
def rows(f):
    return [list(map(int,k.split()))for k in (R/f).read_text().splitlines()]
def sample():
    # Do not use the stored orders. Compute every possible exponent test from M.
    X=1<<23
    t=[[0]*5 for _ in range(6)]
    def update(g,v,L,H,aux=0):
        a=t[g];a[0]+=int(v>0);a[1]+=v;a[2]+=aux;a[3]+=L;a[4]+=H
    n=0
    for p in fk.inert_primes(10000001,10500000):
        n+=1;M=p//2;s=(X<<32)//p
        d=divisors(M)
        U=[u for u in d if pow(9,M//u,p)==1]
        V=[v for v in d if pow(25,M//v,p)==1]
        common=[u for u in U if u in V and u**6>X]
        w=sum(common)
        update(0,len(common),s*w,(s+1)*w)
        for scale in (0,1):
            a,b=[],0
            for u in common:
                for v in divisors(M//u):
                    if any(x>1 for x in fac(v).values()):continue
                    if scale and (u**3*v)**4<=X**3:continue
                    coef=prod((I(l)-1 for l in fac(v)),start=F(59049))
                    assert coef.denominator==1
                    a.append(int(coef)*u*(1+int(scale and u**12<=X**3)))
                    b+=v>1
            update(2+scale,len(a),s*sum(a),(s+1)*sum(a),b)
        for option in (1,4,5):
            b=0;price=[]
            for u in U:
                for v in V:
                    P=u*v
                    if 20000*P*P<=X:continue
                    c=gcd(u,v);m=lcm(u,v)
                    if option>1 and c**6>X and 32*P*P<=X*c**3:continue
                    q=isqrt(P<<40)
                    if option<5 or (m*P)**2>X**3:price.append(q)
                    elif c**6<=X:
                        for a in divisors(M//m):
                            if max(fac(a),default=1)**5>X:continue
                            if (a*m*P)**2>X**3 and (a*m*P)**10<=X**17:
                                price.append(q);b+=1
            update(option,len(price),s*sum(price),(s+1)*(sum(price)+len(price)),b)
    out=[23,n]
    for i,r in enumerate(t):out+=r if i>=2 else r[:2]+r[3:]
    assert [out]==rows('twoprice_0_1_10500000.txt')
    print('direct sample',n,'terms',*(a[1]for a in t),'PASS')
def table(a,b):
    for row,check,weighted in zip(rows(f'twoprice_{a}_{b}_0.txt'),rows(f'dualrows_{a}_{b}_0.txt'),
                                  rows(f'degreeprofile_{a}_{b}_0.txt'),strict=True):
        j,n,t,f,l,h,n0,t0,v,g,*values=row
        assert [j,n]==check[:2] and len(row)==30
        assert [t,f,l,h]==[weighted[i]for i in (2,3,6,7)]
        assert [n0,t0,v,g]==check[-4:]
        X=1<<j
        assert j<=38 and X**3<((1<<29)*j**2)**4
        assert X**3<((1<<600)*j**18)**2
        assert X**5<(1<<8)**24 and F(1536,256)>F('1.664')
        assert 20000**3*X<4000000**4
        d=[values[i:i+5] for i in range(0,20,5)]
        for i,(np,k,aux,ll,hh) in enumerate(d):
            assert 0<np<=k and 0<=aux<=k and 0<ll<hh and np<=n
            assert np<=(t if i<2 else n0)
        assert d[0][0]==t and d[0][1]-d[0][2]==f
        assert d[1][1]<=d[0][1] and d[1][2]<=d[0][2]
        assert d[1][4]<=2*d[0][4]
        assert d[2][1]<=t0 and d[2][4]<=g
        assert d[3][0]<=d[2][0] and d[3][1]-d[3][2]<=d[2][1]
        def bounds(i):
            if i<2:
                rate=F(1,59049*(X<<32));extra=1+F(1,1<<188)
            else:
                rate=F('1.664')/(X<<52);extra=1
            return (d[i][3]*rate,d[i][4]*rate*extra)
        # Previous first class F(1) and B(F).
        u,v=F(l,X<<32),F(h,X<<32)
        y,z=(F(weighted[i],59049**2*(X*X<<96))for i in (8,9))
        bc=(F(4,3)*u+2*root(y,2)[0],F(4,3)*v+2*root(z,2)[1])
        def boundpair(c):
            return int(c[0]*10**12),ceil(c[1]*10**12)
        print(j,*(k[1] for k in d),d[3][2],*(x for e in [bc]+[bounds(i) for i in range(4)] for x in boundpair(e)))
def run():
    sample()
    print('j terms U Uscaled V Vscaled auxscaled; bounds x1e12 B(F) U Uscaled V Vscaled')
    table(0,32);table(32,256)
if __name__=='__main__':
    if sys.argv[1:]==['check']:sample()
    else:run()
