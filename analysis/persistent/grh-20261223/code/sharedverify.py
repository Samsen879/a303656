"""Here: python3 -I -B -S code/sharedverify.py code/receipts"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm,prod,ceil
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sharedpart import fk,read,dist,groups,up,B,C,price
def small(root):
    R=15;u=2;P=41
    U=1<<44
    z=40*u
    data=read(root,R,P,u)
    g=[gcd(x,R) for x in range(R)]
    fee={s:[0]*(z+1) for s in data}
    t=[[U*int(i==0 and gcd(2*x+1,R)==1) for i in range(z+1)] for x in range(R)]
    for p in fk.primes_upto(P)[1:]:
        m=[p*x%R for x in range(R)]
        w=((p*p).bit_length())
        v=[max(col[0] for col in t)]*R
        v=[-(-r//(p-1)) for r in v]
        for _ in range(52):
            v=[-(-(v[k]+t[k][0])//p) for k in m]
        h=[[x] for x in v]
        for i in range(1,z+1):
            r=max(0,i-w)
            for x,k in enumerate(m):
                h[x].append(-(-(h[k][r]+t[k][r])//p))
        for s in fee:
            if max((l for l in (3,5) if s%l==0),default=1)>=p:continue
            for i in range(z+1):
                fee[s][i]+=(4 if p<=31 else 3)*max(h[x][i] for x in range(R) if g[x]==s)**2
        t=[[a+ceil(b*(F(1) if R%p==x%p==0 else (F(4,3) if p<=31 else F(2))))
            for a,b in zip(t[x],h[x])] for x in range(R)]
    for s,(f,a) in data.items():
        assert f==fee[s]
        assert a==[max(t[x][i] for x in range(R) if g[x]==s) for i in range(z+1)]
    print('small integer table',len(fee),z+1,'PASS')
    def I(m):return F(1)*prod(F(4,3) if k<=31 else F(2) for k,_ in fk.factorize(m).items())
    def wheel(m):
        j=1
        for p in (3,5):
            while m%p==0:j*=p;m//=p
        return j
    def dp(g):
        t=1
        for l,v in fk.factorize(g).items():
            t*=F(3*l-4,4) if v==1 else F(3*(l-1)*l**(v-1),4)
        return t
    stages=(10,12,14)
    for k in stages:
        vertices=defaultdict(lambda:defaultdict(F))
        n=0
        for d in range((1<<k)+1,1<<16,2):
            if gcd(2*d+1,R)!=1:continue
            q=max(l for l,v in fk.factorize(d).items())
            if q>P:continue
            r=d
            while r%q==0:r//=q
            vertices[q][wheel(r)]+=I(r)/d;n+=1
        ans=F();check=F();cnt=0
        for q,a in vertices.items():
            c=F(4,3) if q<=31 else F(1)
            w=defaultdict(F)
            for h,l in product(a,repeat=2):
                e=gcd(h,l)
                ans+=c*a[h]*a[l]*e/I(e)
                cnt+=1
            for h,x in a.items():
                for a,b in product(*(range(fk.factorize(h).get(p,0)+1) for p in (3,5))):
                    w[3**a*5**b]+=x
            check+=c*sum(dp(y)*x*x for y,x in w.items())
        high=sum(F(m*a[max(0,k*u-i)],B*3*U**2) for g,(a,_) in data.items() for i,m in dist(g,u).items())
        assert 0<ans==check<=high,(float(ans),float(check),float(high))
        print('sample',k,n,cnt,'x1e12',ceil(ans*10**12),ceil(high*10**12),'PASS')

def extra():
    # Group all primes up to 2^20 by their rounded width. Check a direct finite product.
    for L in (2,8,32):
        col=list(groups(251,L))
        assert all(0<y<=s<B and 0<w<B for b,s,y,w,l in col)
        assert len(col)>230 and col[-1][-1]==2**254
        m=0
        for i,(b,s,y,w,l) in enumerate(col):
            if l>=2**20:continue
            v=col[i+1][-1]
            q=[a for a in range(l,min(v,l+300)) if fk.is_prime(a)]
            assert q and all((a**L).bit_length()==b for a in q)
            assert sum(F(1,a*a) for a in q)<=F(w,B)
            x=[F(1)]+[F(0)]*6
            for p in q[:10]:
                x=[x[k]+sum(x[k-j]*F(2,p**j) for j in range(1,k+1)) for k in range(7)]
            assert all(x[j]<=F(s,B)*F(y,B)**(j-1) for j in range(1,7));m+=1
        print('groups checked',L,m,'PASS')
if __name__=='__main__':
    small(Path(sys.argv[1]));extra()
