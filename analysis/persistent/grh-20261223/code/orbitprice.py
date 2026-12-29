"""Here: bash code/orbitfilter.sh && python3 -I -B -S code/orbitprice.py | cmp - code/receipts/orbitprice.txt"""
from collections import Counter,defaultdict
from math import gcd,lcm,isqrt
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linechoice import gamma16,ceilroot,direction,inflate,root
R=1<<100
T=10**30
C=Counter()
@lru_cache(None)
def fac(e):
    ret=[]
    for l in (3,5,7,11,13,17,19,23,29):
        if e%l:continue
        a=1
        while e%l==0:
            e//=l;a*=l
        ret.append((l,a))
    assert e==1
    return ret
@lru_cache(None)
def iv(e):
    return F(4,3)**len(fac(e))
class Row:
    def __init__(self,p,q,h,g):
        self.p,self.h,self.g,self.q=p,h,g,q
        M=p//2;D=self.D=lcm(h,g);n=self.n=gcd(h,g)
        k=self.k=D//n;c=M//D;P=c*c*k
        assert c*D==M and max(h,g)<=D
        r=D
        while r%q==0:r//=q
        self.r=r
        assert D>r and iv(r)==inflate(r)
        self.ga=F(gamma16(D,h,g),16)
        v=min(self.ga,F(1,2*c)+F(isqrt(p)+1,n),
              F(1,n)+max(F(52,25)*F(ceilroot(((k*k<<180)+D-1)//D,3),1<<60),F(4*D,p)))
        self.cap=self.ga**2
        for cut,b,y in [(100,515,515 if n%q==0 else 718),(30,548,849),(20,571,1000)]:
            if P*P*cut*cut<=M:
                self.cap=F(y*y,1000000*c);v=min(v,F(b,1000*c));break
        # Also take the integer upper bound for E^+ in (312).
        a=2*M//h;b=2*M//g;l=2*M//D;w=a*b-a-b-l+2
        assert w>=0
        upper=min(h,g,(p-2+(a+b+l-3)+isqrt(w*w*p))//(a*b))
        self.m=min(v,F(upper,n))
        self.sig={}
    def val(self,s,U,V):
        z=F(self.D,s*max(self.h//gcd(self.h,s),self.g//gcd(self.g,s)))
        assert z.denominator==1 and z>=1
        w=F(self.D,s*max(self.h//U,self.g//V))
        return min(self.cap,self.ga*min(self.ga,z),self.m*z),w,self.k+U*V*self.m/self.n
    def project(self,l):
        if l not in self.sig:self.sig[l]=direction(self.p,self.D,l,C)
        return self.sig[l]

def angle(X,Y,e):
    val=1
    for l,a in fac(e):
        if X.project(l)==Y.project(l):
            if a>l and X.project(l*l)!=Y.project(l*l):val*=l
            else:val*=a
    return val

def down(a):
    return a.numerator*R//a.denominator
def sq(a):
    return isqrt(a.numerator*R**2//a.denominator)
def rt4(i):
    return isqrt(isqrt(i*R**4))
def fee(X,Y,e):
    U=gcd(e,X.h,Y.h);V=gcd(e,X.g,Y.g);s=lcm(U,V)
    b,u,B=X.val(s,U,V);d,v,D=Y.val(s,U,V)
    fixed=min(sq(b*d)*s,down(u*Y.m)*s,down(v*X.m)*s)
    jac=down(X.m*Y.m)+sq(F((U*V-1)**2*X.p*Y.p,(X.n*Y.n)**2))
    old=min(fixed,jac,sq(B*D))
    oldhi=min(fixed+s,jac+2,sq(B*D)+1)
    # Only the universal (2400)/(2401) test here, with upper-rounded c.
    k=X.k*Y.k
    L=rt4(e**3*k*k)
    if L>=oldhi:
        C['cheap']+=1
        return (old,oldhi,old,oldhi,False)
    c=angle(X,Y,e)
    C['angles']+=1;C['mismatch']+=int(c==1)
    L=rt4(e**3*k*k*c)
    z=sq(F(121,400*min(X.D,Y.D))) if k==1 else sq(F(64,25*e))
    lo=L*(R+z)//R
    hi=(L+1)*(R+z+1)//R+1
    return old,oldhi,min(old,lo),min(oldhi,hi),lo<oldhi

def compute(take=0):
    src=Path('.work/selplus_4096_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==(root/'selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    pairs=Path('.work/orbitpairs.txt')
    assert sha256(pairs.read_bytes()).hexdigest()=='131289df8deadcd5e618dd86b3b88b8cfd5bea086a37d4214625fc2414204f03'
    tab={}
    for line in src.open():
        p,q,h,g=map(int,line.split(','))
        if q<=31 and p>2**41:
            assert p not in tab and p<=2**43
            tab[p]=Row(p,q,h,g)
    assert len(tab)==24601
    out=defaultdict(lambda:[0]*10)
    # Per unordered pair, pay both orders.
    for num,line in enumerate(pairs.open(),1):
        p,t,e=map(int,line.split())
        x=tab[p];y=tab[t]
        assert p<t and x.q==y.q and gcd(x.r,y.r)==e and e>1
        cost=F(8,3)*iv(x.r)*iv(y.r)/(iv(e)*x.D*y.D)
        a,b,c,d,possible=fee(x,y,e)
        assert a<=b and c<=d and c<=a and d<=b
        m=cost.numerator*T;n=cost.denominator*R
        vals=[1,int(a>d),int(possible),a*m//n,(b*m+n-1)//n,c*m//n,(d*m+n-1)//n,
              max(0,a-d)*m//n,((b-c)*m+n-1)//n if possible else 0,int(x.k*y.k==1)]
        for key in [0,x.q,-1 if x.k*y.k==1 else -2,-3 if x.D==y.D else -4]:
            totals=out[key]
            for i,u in enumerate(vals):totals[i]+=u
        if take and num>=take:break
    print("directions",dict(C))
    print("x1e30 candidates improved possible old-lo old-hi new-lo new-hi saved-lo saved-hi k1")
    for k in sorted(out):print(k,*out[k])
    if not take:
        assert out[0][0]==135818 and out[0][-1]==2375
        for u in ([q for q in out if q>0],[-1,-2],[-3,-4]):
            assert [sum(out[k][i] for k in u) for i in range(10)]==out[0]
    print("PASS")
if __name__=='__main__':compute(*(int(s) for s in sys.argv[1:]))
