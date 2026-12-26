"""Here: python3 -I -B -S code/early.py"""
from math import isqrt, prod, gcd, lcm
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import up,down,loglo,loghi,sqrt_hi,ehi,S
from moments import fk,fac,divisors
from grid import rows

def ex(x):
    # Keep relative precision in the far tail.
    assert -256<x<256
    return ehi(x/128)**128

def moment():
    # Sigma=3/50. r=p^(-53/50).
    z=64*loghi(1+F(25,3))
    z2=z
    for p in fk.primes_upto(1000)[1:]:
        a,b=0,S
        t=p**53
        while b-a>1:
            m=(a+b)//2
            if m**50*t<S**50:a=m
            else:b=m
        x=F(a,S);y=F(b,S)
        c=F(4,3) if p<=31 else 2
        z+=64*loghi(1-x)+loghi(1+c**6*y/(1-y))
        z2+=64*loghi(1-x)+loghi(1+c**3*((1+4*y+y*y)/(1-y)**4-1))
    print('Euler logs <',float(z),float(z2))
    assert z<F(753,10) and z2<83

def common():
    v=665;B=ehi(1)/2;L=loglo(2)
    assert F(15,1000)*v>loghi(12*v)
    assert F(29,40)+F(1,1000)+F(9,24)*(F(1,2)+loghi(60)/v)<1
    assert F(9)*(F(2,3)+loghi(60)/v)<7
    assert 1+F(1,9)+F(1,6)<F(4,3) and 4*B/3<2
    assert F(1,1000)>ex(-7)
    assert B*(F(1,2)+F(1,1000))+F(8,3000)<F(69,100)
    assert 2*B+4<7 and B<F(14,10)
    # C^2 and sqrt(X)/C branches
    assert B*(F(1,v)+F(8,100))+31*ex(-F(17,250)*v)<F(12,100)
    assert 30*(F(5,22)+F(1,1000))+B*(F(1,v)+F(1,10))<8
    assert 2*B*(F(1,v)+F(135,1000))+30*(1+F(135,1000)*v)<F(42,10)*v
    # For A in [X^.09, X^.27], all B<=X^.41.
    for a in [F(9,100),F(1,4),F(27,100)]:
        f=F(5,6)*min(a,F(1,2)-a)-F(7,100)
        assert f>=F(5,1000) and f-(2*a+F(82,100)-1)/3>=F(1,600)
    assert F(126,100)**3>2
    assert 2*ex(-F(5,1000)*v)+F(41,20)*F(126,100)*ex(-F(v,600))<3
    assert loghi(4*300**3)<v
    # Intermediate v or overshoot by a prime
    s=F(13,15)
    assert 4*B**2*(F(1,v)+F(122,2000))/s+7*(F(1,1000)+1/(2*s))*F(51,100)<3
    assert ex(-F(115,1000)*v*s)<F(1,1000) and ex(-F(17,100)*v)<F(1,1000)
    assert (30*F(126,1000)+F(2,1)/v*B*F(101,100))*F(48,10)/F(17,100)<108
    assert loghi(F(100,17))+F(311,100)/(F(17,100)*v)<F(18,10)
    assert F(25,2)*F(101,100)<13
    # Exponential decrease per unit V after all prefactors, within each row
    sig=F(3,50)
    rates=(F(1,20)-sig/6,F(7,100)-sig/6-F(5,6)/v,
           F(5,36)-F(13,18)*F(122,1000)-sig/6,
           (4-28*F(122,1000))/9-F(83,100)*sig/3-F(4,3)/v)
    assert min(rates)>=F(39,1000)
    assert 1/(1-ex(-F(39,1000)*L))<38
    print('field range, divisor tails, pointwise and geometric constants PASS')

def moderate(v,h,l,u):
    # Sums of first-moment bounds without 8/3. log Y=H+u log(V/v).
    L=loglo(2)
    def power(H,a,b):
        return ex(-H)*((a+b*H)*(1+F(v,u-1)/L)+F(v*b*u,(u-1)**2)/L)
    def geo(s,a,b):
        return ex(-s*v)*((a+b*s*v)*(1+1/(s*L))+b/(s*L))
    z=F(69,100)*(6*power(h,1,0)+16*geo(F(28,1000),1,0)+
                 160*geo(F(4,100),1,0)+1800*geo(F(6,100),1,0))
    n=6*(6*power(l,7,F(14,10))+160*geo(F(4,100),7,F(14,10)))
    return F(8,3)*z,F(8,3)*n

def huge(v,alpha,beta):
    z=(F(753,10)+F(3,50)*v)/6
    z2=(83+F(3,50)*F(83,100)*v+loghi(F(18,10)))/3
    f1=z+loghi(F(8,3))+F(5,6)*loghi(F(12,100))-F(5,100)*v
    f2=z+loghi(F(8,3))+F(5,6)*loghi(8)+(11*beta/6-F(5,12))*v
    f3=z+loghi(8)+F(5,6)*loghi(F(42,10)*v)-F(7,100)*v
    f4=z+loghi(F(8,3))+F(5,6)*loghi(3)+(F(13,18)*alpha-F(5,36))*v
    f5=z2+loghi(F(13*v*v,v-1))+F(2,3)*loghi(F(108,v))+(28*alpha-4)*v/9
    return 38*sum(ex(a) for a in (f1,f2,f3,f4)),38*ex(f5)

def assemble():
    for k,(j,v,u,h,l,R) in enumerate(rows):
        assert u<=h and 1000*h<=28*v and 100*l<=4*v
        a=F(115+max(0,k-1),1000)
        b=F(19 if k<3 else 20,100)
        assert F(115,1000)<=a<=F(122,1000)
        assert (1-4*a)/3>=F(17,100)>a
        assert F(5,12)-F(11,6)*b>=F(1,20)
        K=(ex(h)+1)/2+sqrt_hi(3)*ex(F(l,2))*(1+F(l,2))
        cap=ex(F(-R,20))*K
        z,n=moderate(v,h,l,u)
        x,y=huge(v,a,b)
        cost=cap+sqrt_hi(z+n+x)+sqrt_hi(y)
        caps=(71000,33200,11800,5400,2300,1170,510,273,69)
        assert cost<F(caps[k],10**6)
        print(j,'alpha, beta',float(a),float(b),'parts',*(format(float(w),'.4g') for w in
             (cap,sqrt_hi(z),sqrt_hi(n),sqrt_hi(x),sqrt_hi(y))),'N <',float(up(cost)))

def labels():
    from energy import inflation
    cnt=Counter()
    for j in range(6,21):
        X=2**j
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p);M=p//2;D=lcm(h,g);C=M//D
            u=M//max(h,g);B=M//min(h,g)
            q=max(fac(D));r=D
            while r%q==0:r//=q
            assert C==gcd(u,B) and M%(u*B//C)==0
            assert inflation(r)<=inflation(M//C) and inflation(r)<=inflation(u)*inflation(M//u)
            cnt['all']+=1
            if u**25>X**3 or B**10<=X**3:continue
            assert B**6*u**4>=X
            P=sorted(fac(B));big=P[-1]
            if u**4*big**3>X:
                assert big>u and q>=big and M%(u*big)==0
                assert (M//q)%r==0
                assert inflation(r)*len(divisors(r))<=inflation(M//q)*len(divisors(M//q))
                cnt['overshoot']+=1
                continue
            v=next((b for b in P if b**6*u**4>=X),1)
            if v==1:
                for b,e in fac(B).items():
                    for a in range(e):
                        if v**6*u**4<X:v*=b
                cnt['greedy']+=1
            else:cnt['prime']+=1
            assert v**6*u**4>=X and v**3*u**4<=X and B%v==0 and M%lcm(u,v)==0
    assert len(cnt)==4 and min(cnt.values())>0
    print('labels',dict(cnt))
    T=F()
    for m in range(2001,0,-2):
        phi=m
        for p in fac(m):phi=phi//p*(p-1)
        T+=F(1,m*phi)
        assert m*T<2
    print('1001 finite tails PASS')
if __name__=='__main__':moment();common();assemble();labels()
