"""Here: python3 -I -B -S code/orbitcount.py | cmp - code/receipts/orbitcount.txt"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import lcm,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi
from moments import fk
from orbitmatch import units,phi,orbits,ram
from raygauss import lm,modulo

def constants():
    assert F(9,8)/12+F(1,8)==F(7,32)
    assert (13*ehi(F(1))/2)**2<512
    assert (F(4,64)-F(88,8192))*loglo(2)-F(1,1024)>F(1,32)
    assert 2*65*16<=4096
    for w in range(4096,4100):assert F(16,w//4)<=F(65,w)
    assert F(16*5,1)>25*F('3.142') and 8*loglo(5)>12
    assert loglo(4)/128-(F(13,8)+F(2,8192)+1)/4096>F(1,128)
    assert F(1,32)-loghi(4)/128-F(2,4096)>F(1,128)
    assert loglo(F(128,3))-1>F('2.7') and 1+loghi(2)<F('1.7')
    assert F(5,4)+F(1,8192)-4*F('2.7')+F(1,8)<-7
    assert 4*F('1.7')+F(1,8)-F(4096,128)<-7
    print('exponents, frequencies, quadrature margins PASS')

def cosets(m,n):
    parts=[4]+[p**a for p,a in fk.factorize(m).items()]
    k=lcm(*(phi(b) for b in parts))
    loc=[]
    for q in parts:
        b=next(x for x in units(q) if lm(x,q)==phi(q))
        loc.append({pow(b,j,q):j*(k//phi(q)) for j in range(phi(q))})
    freq=list(product(*(range(phi(q)) for q in parts)))
    assert len(freq)==phi(4*m)
    def evaluate(x):
        return [sum(a*A[x%q] for a,q,A in zip(f,parts,loc))%k for f in freq]
    vals={x:evaluate(x) for x in units(4*m)}
    sets={tuple(sorted({x,pow(x,-1,4*m)})) for x in vals if x%n==1 and x%4==3}
    pairs=0;cube=0;nocube=0
    for B in sets:
        have=any(pow(t,3,4*m) in B for t in vals)
        nocube+=not have
        for y,Y in vals.items():
            h=[0]*k
            for x in B:
                for j,l in zip(vals[x],Y):
                    h[(l-j)%k]+=1;h[(-l-j)%k]+=1
            h[0]-=2*phi(4*m)*(y in B)
            assert not any(modulo(h))
            pairs+=len(B)==2
            for a in range(1,9):
                if pow(y,a,4*m) in B:
                    assert a%2
                    if a==3:
                        assert have
                        if phi(n)%3:assert y%n==1
                        cube+=1
    return len(vals)*len(sets),pairs,cube,nocube

def directions(n):
    O=orbits(n)
    # E_w for the orbit of (i,j) is the unnormalized Ramanujan sum
    # at the reduced denominator. Retain all n^2 columns w.
    W=list(product(range(n),repeat=2))
    E=[[ram(r,(u*a+v*b)%r) for u,v in W] for _,_,r,a,b in O]
    cnt=cube=0
    for i,j,*_ in O:
        for a in (1,2,3,5):
            key=min((i*h*a%n,j*h*a%n) for h in units(n))
            R=[ram(n,(u*i+v*j)*a%n) for u,v in W]
            for (c,d,*_),V in zip(O,E):
                val=sum(x*y for x,y in zip(V,R))
                assert val==n*n*phi(n)*(key==(c,d))
                cnt+=1
                if a==3 and n%3==0 and (c%3 or d%3):
                    assert not val
                    cube+=1
    return cnt,cube

def samples():
    from math import gcd
    q=0;u=0;active=0;off=0
    for p in fk.primes_upto(130000):
        if p<=5 or p%4!=3:continue
        h,g=fk.periods(p);M=p//2;C=M//lcm(h,g)
        for n in (3,5,9,15,21,25):
            if M%n:continue
            a=pow(3,(p-1)//n,p);b=pow(5,(p-1)//n,p)
            assert (a==b==1)==(C%n==0)
            q+=1;u+=a==b==1
            if n%3==0 and phi(n)%3:
                assert (pow(a,n//3,p)!=1 or pow(b,n//3,p)!=1)==(C%3!=0)
                active+=C%3!=0
                assert pow(a**3,n//3,p)==pow(b**3,n//3,p)==1
            for m in (n,7*n):
                if gcd(p,4*m)==1 and p%7 not in (0,1,6) and m%7==0:
                    assert p%7 not in {t**3%7 for t in range(7)}
                    off+=1
    print('prime inputs',q,'zero',u,'active mod 3',active,'noncubes mod 7',off)

def profiles():
    def val(x,t):
        z=0
        while x%t==0:z+=1;x//=t
        return z
    total=profiles=active=0
    triples=set()
    for p in fk.primes_upto(130000):
        if p<=7 or p%4!=3:continue
        M=p//2;h,g=fk.periods(p);D=lcm(h,g)
        true=[]
        for l in (3,5,7):
            u=val(M,l);v=val(D,l)
            assert v<=u and val(pow(p,-1,l**(u+1))-1,l)==u
            true.append((u,v))
            for t in range(u+1):
                # n at this prime, per (3451). Exact power tests at the
                # present and next levels are independent of the periods.
                c=u-t
                test=lambda e:pow(3,(p-1)//l**e,p)==1 and pow(5,(p-1)//l**e,p)==1
                cut=(test(c) and (not t or not test(c+1)))
                assert cut==(v==t)
                total+=1
            active+=int(l==3 and v==u and v>0)
        triples.add(tuple(true))
        assert D*(M//D)==M
        profiles+=1
    print('orders',profiles,'joint profiles',len(triples),'level comparisons',total,'full positive 3-part',active)

def weights():
    q=0
    for n in range(2,20):
        W=[]
        for j in range(n):
            poly=[F(1)]
            for k in range(n):
                if k==j:continue
                new=[F(0)]*(len(poly)+1)
                for i,t in enumerate(poly):
                    new[i]-=k*t/(j-k)
                    new[i+1]+=t*(n-1)/(j-k)
                poly=new
            W.append(sum(v/(i+1) for i,v in enumerate(poly)))
        assert sum(map(abs,W))<=F(6)**(n-1)
        for i in range(n):
            assert sum(w*F(j,n-1)**i for j,w in enumerate(W))==F(1,i+1)
            q+=1
    print('interpolation monomials',q,'PASS')
if __name__=='__main__':
    constants()
    sets=((3,3),(9,3),(15,3),(21,3),(35,5),(45,9),(63,3),(75,15))
    print('class probes, paired probes, cube entries, cube-free sets',
          *map(sum,zip(*(cosets(m,n) for m,n in sets))))
    print('Fourier probes, vanishing cube probes',
          *map(sum,zip(*(directions(n) for n in (3,5,7,9,15,21,25)))))
    samples();profiles();weights()
