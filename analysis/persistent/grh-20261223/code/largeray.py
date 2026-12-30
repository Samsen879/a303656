"""Here: python3 -I -B -S code/largeray.py | cmp - code/receipts/largeray.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import lcm, gcd
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loghi,loglo,ehi
from moments import fk
from orbitmatch import units,phi
from raygauss import lm,modulo

def constants():
    assert (5+F(4,3))*4*ehi(-16)<1
    assert 2*4*(1+F(1,7))<10
    assert 3+6*65536==393219
    assert 42*loglo(2)-loghi(900*393219)>8
    assert 3-32*loglo(4)<-41
    assert 2+33*loghi(4)-2000<-1940
    assert loglo(F(128,5)/F('3.142'))>2
    assert F(128,65536)==F(1,512)
    assert loglo(F(1024,5))>5
    assert 2-4*4<-13 and F('1.7')*4+F(1,2)-38<-30
    assert 9*2**48*ehi(F(1,1024))<=2**55
    assert 2**16*101**3*3**2*(5*7*11*13*17)**2>2**56
    print('endpoints, exponents, poles, conductor and frequencies PASS')

def test(m,n):
    # Separate complex coefficients; singleton and its inverse differ.
    factors=[4]+[p**a for p,a in fk.factorize(m).items()]
    L=lcm(*(phi(f) for f in factors))
    loc=[]
    for q in factors:
        g=next(g for g in units(q) if lm(g,q)==phi(q))
        loc.append({pow(g,j,q):j*(L//phi(q)) for j in range(phi(q))})
    data=list(product(*(range(phi(q)) for q in factors)))
    assert len(data)==phi(4*m)
    def chars(x):
        d=[i[x%q] for i,q in zip(loc,factors)]
        return [sum(a*b for a,b in zip(d,w))%L for w in data]
    vals={x:chars(x) for x in units(4*m)}
    total=inverses=changed=0
    for x,X in vals.items():
        if x%4!=3 or x%n!=1:continue
        inv=pow(x,-1,4*m)
        inverses+=inv!=x
        for y,Y in vals.items():
            h=[0]*L
            g=[0]*L
            for u,v in zip(X,Y):
                h[(v-u)%L]+=1
                g[(-v-u)%L]+=1
            h[0]-=len(data)*(x==y)
            g[0]-=len(data)*(inv==y)
            assert not any(modulo(h)) and not any(modulo(g))
            total+=1
            changed+=(x==y)!=(inv==y)
    return total,inverses,changed

def v3(y):
    t=0
    while y%3==0:y//=3;t+=1
    return t

def valuations():
    cnt=large=small=fail=0
    true=[0,0,0];relax=[0,0,0]
    fixed=[3*r for r in range(1,350,2)]
    cases={}
    for p in fk.primes_upto(200000):
        if p<=5 or p%12!=7:continue
        h,g=fk.periods(p);M=p//2
        d=lcm(h,g)
        u=pow(3,(p-1)//3,p)==pow(5,(p-1)//3,p)==1
        assert u==(M//d%3==0)
        cnt+=1
        for D in fixed+([d] if d%3==0 and d not in fixed else []):
            if M%D:continue
            k=(p-1)//D%3
            assert gcd(1+k*D,3*D)==1
            assert pow(p,-1,3*D)==1+((-k)%3)*D
            hit=(k==0)==u
            if d==D:
                assert hit
                true[k]+=1
            if hit:
                relax[k]+=1
                if k:assert v3(d)==v3(D)
                elif v3(d)>v3(D):
                    large+=1;cases.setdefault('higher',(p,D,d))
                elif v3(d)<v3(D):
                    small+=1;cases.setdefault('lower',(p,D,d))
            else:fail+=1
    print('primes',cnt,'exact',*true,'projected',*relax,'excluded candidates',fail)
    print('unequal at zero',large,small,'(p,D,Dp)',cases)
    assert large and small and all(true)
if __name__=='__main__':
    constants()
    samples=((3,3),(9,3),(15,3),(21,3),(45,9),(63,3),(75,15),(105,15))
    print('singleton tests, nonreal classes, orientation differences',
          *map(sum,zip(*(test(m,n) for m,n in samples))))
    valuations()
