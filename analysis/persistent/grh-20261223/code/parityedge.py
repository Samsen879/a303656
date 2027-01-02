"""Here: python3 -I -B -S code/parityedge.py
Legendre condition for zero targets, including the factor 3 of a divisor.
"""
import sys
from pathlib import Path
from math import ceil,gcd,lcm
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from transferbit import Upper,admissible,ew,top,S,fk
from split import phi,divisors,root
from complement import loghi,loglo
def check():
    s=1+F(1,2**285)
    assert loghi(F(960*9,2*199))<F('3.1') and 9**2>=4*20
    assert s*F('2.221')*(F('.5')+F('3.1')/199)<F('.3691')*F('3.11')
    assert s*(F('.35056')+F(1,2**280))<F('.3691')*F('.95')
    # Independent enumeration on the cyclotomic factor.
    count=0
    for m in range(1,200,2):
        a=lcm(60,m)
        H=[r for r in range(1,a,m) if gcd(r,a)==1]
        for base in (3,5,15):
            if m%3==0 or (m%5==0 and base==5):continue
            cnt=[0]*4
            for r in H:
                i=r%4==3
                e=r%3==2
                f=r%5 in (2,3)
                bad={3:e,5:i^f,15:e^f}[base]
                cnt[2*i+bad]+=1
            assert len(set(cnt))==1
            count+=1
    print('character and degree tests',count)
    ps=[]
    flags=0
    for p in fk.inert_primes(7,2**17):
        h,g=fk.periods(p)
        D=lcm(h,g)
        e=p%3==1
        f=p%5 in (2,3)
        for b,val in ((3,e),(5,f),(15,e^f)):
            assert pow(b,D,p)==pow(b,p//2,p)==(p-1 if val else 1)
            if val:ps.append((p,p//2,h,g,b))
            flags+=1
    print('Legendre tests',flags,'active',len(ps))
    n=w=0
    for m in (1,5,7,11,13,17,25,35,55,65,77):
        for u,v in product(divisors(m),repeat=2):
            d=u*v*phi(m)
            pp=[(p,b) for p,M,h,g,b in ps if not (M%m or M//h%u or M//g%v)]
            for k in (3,5,15):
                if not m%5 and k==5:
                    assert not any(k==b for p,b in pp)
                    continue
                for X in [F(2),F(7,2),F(11,2),*[F(1<<j) for j in range(2,17)]]:
                    pos=[p for p,b in pp if b==k and X<p<=2*X]
                    w+=len(pos)
                    s=F(7,10)*int(2*X).bit_length()
                    R=root(X)[0]*loglo(64*d)
                    assert len(pos)*s<=F(1,4*d)+F('.506')*X/(2*d)+F('3.141')*R
                    t=sum(top(10**15,p) for p in pos)
                    assert F(t,10**15)*X*s<=F(1,4*d)+F('.35056')*X/(2*d)+F('2.221')*R
                    n+=1
    print('inert active with multiplicity',w,'window tests',n)
class Signed(Upper):
    """Applies only when gcd(3,C)=1."""
    @lru_cache(maxsize=2**17)
    def coef(self,i,b,t,u,K):
        assert 0<b<=512 and 0<=t<=u
        A=self.T[b][i]
        x=A[min(t,ew.last)]
        y=A[min(max(0,t-2),ew.last)]
        a=ew.params[i][0]
        z=(x<<t)+self.error(i,b,u)-self.error(i,b,t)
        return top(95*(x+top(a.numerator*y,2*a.denominator))*K+622*top(z,2**u),200*K)
def demo():
    T=ew.tables()
    U=Signed(T)
    Q=Upper(T)
    for j in (288,320,384):
        c=8
        for K in (60,4,1):
            u=next(k for k in range(j//2,35,-1) if admissible(j,c,k,K))
            for b in (24,32,40,48,64):
                x=Q.bill(j-c,j-c+1,u,b,K)
                y=U.bill(j-c,j-c+1,u,b,K)
                print(j,c,K,u,b,'x1e7',top(10**7*x,S),top(10**7*y,S))
    z=0
    for p in (3,5,7,11,19,31,41,53):
        k=(p**8).bit_length()
        primes=fk.primes_upto(p)[1:]
        for i in (0,1):
            A,B=ew.params[i]
            D=[(1,F(1))]
            for q in primes:D+= [(d*q,w*(A if q<=31 else B)/(q-1)) for d,w in D]
            for t in (0,1,2,3,5,8,11,17,22,32,35,36):
                for K in (1,60):
                    lhs=sum(w*(F('.475')*(1+int(d%3==0))+F('3.11')*d/(K*2**36)) for d,w in D if 2**t<=d<=2**36)
                    assert lhs*S<=U.coef(i,k,t,36,K)
                    z+=1
    print('finite divisor sums',z,'PASS')
if __name__=='__main__':
    check()
    demo()
