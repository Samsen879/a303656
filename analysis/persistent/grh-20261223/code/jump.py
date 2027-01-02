"""Here: python3 -I -B -S code/jump.py | cmp - code/receipts/jump.txt"""
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt,ceil
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import I,divisors,root,fk,J
from moments import logbounds
def budgets():
    # Local majorants for I(r)^2 T_I(r) and tau(r).
    odd=fk.primes_upto(256)[1:]
    B=U=F(1)
    for t in odd:
        v=F(4,3) if t<=31 else F(2)
        B*=max([F(1)]+[(v*v+v*a)**3/t**a for a in range(1,17)])
        U*=max([F(1)]+[F((a+1)**8,t**a) for a in range(1,17)])
    assert 18**8<3*17**8 and 6**3==216 and (1+1)**8==256
    assert B<1<<51 and U<1<<112
    print('B^3, U^8 upper',ceil(B),ceil(U))
    # U0 and mean.
    assert F('3.141')*(3+F(7,700))<10
    assert F('1.296')*(F(1,1024)+F('.694')/2)<F('.452')
    assert (10+F('.507')/700)*F('.452')**3<1
    assert F(1,2)*root(F(10000),3)[1]+F('1.5')*root(F(1,10),2)[1]<12
    assert F(1,2)*root(F(10),3)[1]+F('1.5')<12
    assert 3**3>16 and 41+3<3*16
    assert (1<<1024)**3>20000**5
    # Costs for j>=1024.
    base=F(120,8192*1023)
    assert F(1025,1024)**30*F(1,2)<F('.968')**20
    assert (1<<1)*F('.992')**80>1
    first=3072*32768*root(F(1,1<<1024),20)[1]/F('.032')
    assert 2*4*9*9*F(1,4096)<F('.4')**2
    second=F('.4')*F(1,1<<35)*root(F(1,1<<1024),80)[1]/F('.008')
    allin=base+first+second
    print('costs x1e15',*[ceil(z*10**15) for z in (base,first,second,allin)])
    assert F('.09205')+F('.002143575000001')+F('.000124385348127')+allin<F('.094337679105')
    assert allin<F('.000016')
def lower():
    # Largest possible kappa I(r) on an odd D<X, then smallest guaranteed power of X.
    ps=fk.primes_upto(110000)[1:]
    L=[1]
    for p in ps[10:]:
        L.append(L[-1]*p)
        if L[-1]>1<<65537:break
    for j in [1024,1280,1536,2048,4096,8192,16384,32768,65536]:
        val=F(0);big=0
        for i in range(11):
            u=prod(ps[:i]);k=0
            while k+1<len(L) and L[k+1]*u<1<<j:k+=1
            assert k+1<len(L)
            H=F(4,3)**i*(1<<max(0,k-1))
            if H>val:val=H;big=i,k
        z=8192*j**5*val
        # log V <= log j. Lower power in units 1/10000.
        w=F('3.3')*logbounds(j)[1]*z**3
        lg=logbounds(w)[1]/logbounds(2)[0]
        a=15000-ceil(10000*lg/j)
        print('j small large bound x1e4',j,*big,a)
def witness(X,A,B,counts):
    P=A*B;C=gcd(A,B);k=P//(C*C)
    if C**4>X or P**6<X*C*C:return
    # Literal search, independent of the divisor chain.
    best=any((u*v)**6>=X*C*C and lcm(u,v)**3*C<=X
           for u in divisors(A) for v in divisors(B))
    assert (C**10>=X)==(C**2>=1 and (C*C)**6>=X*C*C)
    if C**10>=X:
        assert best;counts['joint']+=1;return
    assert k>1
    a=1
    for t,s in sorted(fk.factorize(k).items(),reverse=True):
        for _ in range(s):
            d=t*a
            if (C*C*d)**6>=X*C*C:
                if (C*d)**3*C<=X:
                    x=C*gcd(d,A//C);y=C*gcd(d,B//C)
                    assert A%x==B%y==0 and lcm(x,y)==C*d and x*y==C*C*d
                    assert best;counts['split']+=1;return
                assert t**6>X*C*C
                if t**3*C<=X:
                    assert best;counts['single']+=1;return
                assert t**10>X**3 and (A%t==0 or B%t==0)
                counts['large-again' if best else 'large-only']+=1;return
            a=d
    assert False
def sample():
    real=Counter();test=Counter()
    for j in (10,15,20,24,32,48,64):
        for a in range(1,241,2):
            for b in range(a,411,2):
                if lcm(a,b)<=1<<j:witness(1<<j,a,b,test)
    n=0
    for p in fk.inert_primes(10000001,10500000):
        h,g=fk.periods(p);M=p//2;A=M//h;B=M//g
        n+=1;X=1<<23
        witness(X,A,B,real)
        D=lcm(h,g);C=gcd(A,B)
        assert C==M//D and D%(A*B//C**2)==0
        q=max(fk.factorize(D));r=D
        while r%q==0:r//=q
        v=sum(J(d)/d for d in divisors(r))
        assert I(r)**6*v**3<=r*(1<<51)
        assert len(divisors(r))**8<=r*(1<<112)
    assert n==15546 and real['large-only'] and test['single'] and test['joint']
    print('synthetic',sum(test.values()),*sorted(test.items()))
    print('fibrekit',n,sum(real.values()),*sorted(real.items()))
if __name__=='__main__':
    budgets()
    lower()
    sample()
