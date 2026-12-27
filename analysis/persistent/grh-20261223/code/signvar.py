"""Here: python3 -I -B -S code/signvar.py test 1000"""
from math import isqrt,prod,gcd
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import gzip,sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nonzerovar import exactcheck,upper_groups,A,S,K,div,rt,coeff,dpl,fk,rows,out,sq
from nonzeroparts import root,tail,A as mean_unit
def testcost(i,r,T,half=False,cap=K):
    h=dpl(i)
    s=coeff(5001*r,10000*S,2,T)
    assert cap in (31,97)
    num,den,P=(42,100,52) if cap==31 else (455,1000,176)
    p=coeff(P*r,S,2,T)
    w=coeff(num*cap*h,den*S,2,T)
    b=coeff(num*P*cap*cap*r*h,den*S*S,4,T)
    c=coeff(cap,1,2,T)
    def pay(v):
        m=div(c*v[2],T) if half else min(v[1],div(c*v[2],T))
        return div(s*m,T)+div(min(w*v[0],p*m,b*v[3]),T)
    return pay
def check(limit,half=False,cap=K):
    R=105;N=40
    @lru_cache(None)
    def credit(n,t,k):
        m=max(j for j in range(1,cap+1) if n%j==0)
        if half:
            D=[a for a in range(1,cap+1) if n%a==0]
            m=max(i*j for i in D for j in D if i*j<=cap)
        r=F((4**t*A)**k,(3**t)**k*n**(k+1))
        z=r*m/cap
        lower=rt(int(r))
        if k==4:lower=rt(int(r),4)
        if lower**k>r:lower-=1
        upper=rt(div(z.numerator,z.denominator),k)
        assert lower**k<=r<(lower+1)**k and (upper-1)**k<z<=upper**k
        return max(0,lower-upper)
    def correct(it,columns):
        d=[[0]*(R*(N+1)) for i in (2,4)]
        count=0
        for n in range(1,limit+1,2):
            f=fk.factorize(n)
            if any(t>cap for t in f) or n%cap==0:continue
            count+=1
            degree=min(N,sum(v*(l**4).bit_length() for l,v in f.items()))
            for a in range(R):
                if gcd(2*n*a+1,R)>1:continue
                t=sum(a%l!=0 or R%l!=0 for l in f)
                for k,x in zip((2,4),d):
                    c=credit(n,t,k)
                    for i in range(degree+1):x[i*R+a]+=c
        for h in range(N,-1,-1):
            for a in range(R):
                j=h*R+a
                assert next(it)==['rebate',h,a,d[0][j],d[1][j]]
                for k,x in enumerate(d):
                    columns[3+k][j]-=x[j]
                    assert columns[3+k][j]>=0
        print('discounted terms, both tables, cells',count,2*R*(N+1),'PASS')
    return correct
def test(limit,half=False,cap=K):
    label='widevar' if cap==97 else 'halfvar' if half else 'signvar'
    base=f'.work/{label}_105_113_4_{limit}_test'
    price=lambda i,r,T:testcost(i,r,T,half,cap)
    with gzip.open(base+'.csv.gz','rt') as f:
        it=([label,*map(int,row)] for label,*row in csv.reader(f))
        t,fees=exactcheck(it,check(limit,half,cap),price,cap)
        with open(base+'.txt') as src:
            p,b,n,u=map(int,next(src).split())
            groups=[tuple(map(int,line.split())) for line in src]
        assert p==113 and b==4 and n==len(groups) and u==S
        paid=upper_groups(t,fees,groups,price)
        assert next(it)==['total',*paid,sum(paid)] and next(it,None) is None
        print('all grouped prices, groups, sum',len(groups),sum(paid),'PASS')

def parts(limit,verbose=True):
    small,y=list(rows(root/'nonzeroparts_var.csv'))
    x,w=list(rows(root/f'signvar_15015_251_12_{limit}.csv'))
    assert x[:7]==small[:7]==['small',38,15015,251,12,A,S]
    assert w[0]=='total' and len(w)==33 and sum(w[1:-1])==w[-1]
    assert all(0<=t<=v for t,v in zip(x[7:],w[1:-1])) and len(x)==38
    assert all(a<=b for a,b in zip(w[1:],y[1:]))
    V=[F(t,S) for t in w[1:-1]]
    V[30]+=F(3610,10**12)
    if verbose:
        print('s, 1e18 old vs improved before last three bands')
        for s in range(3,31):print(s,out(F(y[s+1],S)),out(F(w[s+1],S)))
        print('new variance including three last payments x1e18',out(sum(V)))
        tag,n,total,mx=list(rows(root/'nonzeroparts_mean.csv'))[9]
        assert tag=='total' and n==1857858
        mean=F(total,mean_unit**2)+tail(F(mx,mean_unit)**2,30000000,4,F(2),0)
        print('with original mean x1e18',out(mean),out(mean+sum(V)),out(sq(mean+sum(V))))
    return V
if __name__=='__main__':
    assert F(5001,10000)*46**2>=F(2001,1000)*31*4**2
    assert (F(2001,1000)*31-52-F(5001,10000))**2<4*52*F(5001,10000)
    assert sys.argv[1] in ('test','report')
    (test if sys.argv[1]=='test' else parts)(int(sys.argv[2]))
