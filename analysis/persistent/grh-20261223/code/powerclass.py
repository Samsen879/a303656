"""Here: python3 -I -B -S code/powerclass.py | cmp - code/receipts/powerclass.txt"""
from fractions import Fraction as F
from math import gcd,log,sqrt
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tdet import phi,fac,fk

def subgroup(m,gens):
    r={(0,0)}
    for a,b in gens:
        r={((x+i*a)%m,(y+i*b)%m) for x,y in r for i in range(m//gcd(a,b,m))}
    return r

def check_density():
    cnt=elts=term=0
    for m in (3,5,7,9,15,21,25,27,33,45,63,105):
        U=[x for x in range(m) if gcd(x,m)==1]
        for gens in ([],[(1,0)],[(1,1)],[(3,5),(15,0)],[(0,1),(1,0)]):
            R=subgroup(m,gens)
            for k in (1,2,3,4,5,6,7,9,12,15,18,24,30,60,126,225):
                B=[c for c in U if pow(c,k,m)==1]
                K={((k*a)%m,(k*b)%m) for a,b in R}
                t=F(len(B),len(U))
                for p in fac(m):
                    size=p**fac(len(K)).get(p,0)
                    e=gcd(k,p-1)
                    assert e*sum(c%p==1 for c in B)==len(B)
                    t*=1-(1-F(1,size))/e
                    term+=int(e>1 and size>1)
                mass=F(0)
                for c in B:
                    S=sum(pow(c,j,m) for j in range(k))%m
                    # The restricted translation map is zero on R exactly
                    # when its character is trivial on S*R.
                    image={((a*S)%m,(b*S)%m) for a,b in R}
                    exact=F(1,len(image))
                    mass+=exact
                    if m<=27:
                        hit=0
                        for x,y in product(range(m),repeat=2):
                            hit+=all((S*(a*x+b*y))%m==0 for a,b in gens)
                        assert exact==F(hit,m*m)
                        elts+=m*m
                assert mass/len(U)==t
                cnt+=1
    assert term>0
    print('density cases',cnt,'translations',elts,'nontrivial factors',term)

def prime_action():
    pp=[p for p in range(67,520) if fk.is_prime(p)]
    n=hits=0
    for m in range(3,66,2):
        for l,a in fac(m).items():
            for t in (l**j for j in range(1,a+1)):
                for A,p,k in product((9,25),pp,(1,2,3,4,5,6,9,12,18,24,30,36,45,60,90,120)):
                    pos=pow(p,k,m)==1
                    full=pos and pow(A,(p**k-1)//t,p)==1
                    w=t//gcd(t,k)
                    plus=pos and p%l==1
                    assert not plus or (p-1)%w==0
                    got=pos-plus+int(plus and pow(A,(p-1)//w,p)==1)
                    assert got==full
                    hits+=got;n+=1
    print('prime actions',n,'hits',hits)

def smooth():
    X=1000000
    z=2*X
    pr=bytearray([1])*(z+1)
    for i in range(2,int(sqrt(z))+1):
        if pr[i]:
            pr[i*i::i]=bytes((z-i*i)//i+1)
    P=[]
    for p in range(X//2,z+1):
        if pr[p]:
            x=log(p/X)
            if abs(x)<.5:
                P.append((p,log(p)/sqrt(p)*(1-4*x*x)**6))
    # Integral of (1-4x^2)^6 exp(x/2) on [-1/2,1/2],
    # Taylor terms, symmetric beta integral recursion.
    v=F(1)
    for q in range(1,7):v*=F(2*q,2*q+1)
    integral=v
    for q in range(1,26):
        v*=F(1,16*(2*q)*(2*q+13))
        integral+=v
    numerical=sum((1-4*(u/40000)**2)**6*
                  (2.718281828459045**(u/80000)) for u in range(-20000,20001))/40000
    assert abs(float(integral)-numerical)<1.e-11
    top=0;tests=0
    for m,t,l in ((3,3,3),(5,5,5),(9,9,3),(15,3,3),(45,9,3),(63,7,7)):
        for A,k in product((9,25),(1,2,3,6,12,30)):
            B=[c for c in range(1,m) if pow(c,k,m)==1]
            w=t//gcd(t,k)
            den=(len(B)-(1-F(1,w))*sum(c%l==1 for c in B))/phi(m)
            # Reduce the exponent only after taking its numerator modulo t*(p-1).
            value=sum(u for p,u in P if pow(p,k,m)==1 and
                      pow(A,(pow(p,k,t*(p-1))-1)//t,p)==1)
            error=abs(value-sqrt(X)*float(den*integral))
            bound=(1 if w==1 else 3)*(10*log(100*m**3*12)+37)
            assert error<=bound
            top=max(top,error/bound);tests+=1
    print('numerical W cases',tests,'support primes',len(P),'max ratio %.7f'%top)

if __name__=='__main__':
    check_density()
    prime_action()
    smooth()
    print('PASS')
