"""Here: python3 -I -B -S code/cardinallift.py | cmp - code/receipts/cardinallift.txt"""
from fractions import Fraction as F
from math import factorial,comb,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,fk
from localfactor import euler,local
from tilted import divisors

Elo,Ehi=expbounds(F(1))


def constants():
    lo,hi=logbounds(2)
    x,_=logbounds(3)
    assert F('.69')<lo<hi<F('.70')
    assert 256*lo>176 and 42*lo>29
    assert 15*Ehi**2<128 and 81*Ehi<2**9
    assert logbounds(8)[1]+1<176
    assert logbounds(128)[1]+12*176<19*176
    assert (4*F(1,100))**2<1 and 20<F(100)*lo
    # 22/7-pi = integral from 0 to 1 of x^4(1-x)^4/(1+x^2)
    h=[4+F(0),F(0),-4,0,5,-4,1]  # quotient, before the -4 remainder
    assert [sum(h[j] for j in (i,i-2) if 0<=j<len(h))-
            (4 if i==0 else 0) for i in range(9)]==[0,0,0,0,1,-4,6,-4,1]
    assert sum(F(y,i+1) for i,y in enumerate(h))==F(22,7)
    assert F(22,7)/(2*x)+1/(32*lo)<F(3,2)
    assert F(22,7)/29+1/(32*lo)<F(3,2)
    assert F(1,32)-F(1,32)**3/6>F(1,64)
    assert F(1,8)**2/2-F(1,8)**4/24>F(1,256)
    assert 2*16*256==2**13
    assert (1+F(9,2)**2)*64<2**11
    assert 2**11*16*64==2**21
    assert 3+(F(21)*176+logbounds(15)[1])/2<12*176
    assert 24<32 and 2**(12+5+7+13)*36<2**43
    assert 2*1024*17*9<2**19 and 7/lo<11
    assert 6+11*2**19<2**23 and 3*logbounds(176)[1]<176
    assert 30*hi<176*F(5,2)
    assert F('6.1')**2*96**2<2**19 and 56<64
    z=F(1,256)
    exps=[256*(3-g-1-3*z) for g in (1,F(4,3))]
    assert min(exps)>167
    err=F(257*82,2**105)
    assert err*2**90<1
    j=F(1,2**42)+F(2,2**46)+F(1,2**90)
    assert j<F(256,10**15)<F(423356,10**18)
    print("exponents",*exps,"error x2^90",err*2**90,"total ceil x10^18",ceil(j*10**18))


def smooth():
    # Integrate both angular and vertical even moments vs sinhc of the length.
    n=0
    for r in range(21):
        for i in range(r+1):
            j=r-i
            az=F(comb(2*i,i),4**i)
            zm=sum(F((-1)**k*comb(i,k),1+2*k+2*j) for k in range(i+1))
            assert az*zm==F(comb(r,i)*factorial(2*i)*factorial(2*j),factorial(2*r+1))
            n+=1
    # MGF of six independent uniform boxes, checked by the endpoint formula.
    a=[F(1,factorial(k+1)) if k%2==0 else F(0) for k in range(41)]
    b=[F(1)]
    for _ in range(6):
        b=[sum(a[k-j]*b[j] for j in range(min(k+1,len(b)))) for k in range(41)]
    for k in range(41):
        assert b[k]==F(sum((-1)**i*comb(6,i)*(6-2*i)**(k+6) for i in range(7)),
                        2**6*factorial(k+6))
    print("sphere even moments",n,"box coefficients",len(b))


def first_power(p,a):
    # strict threshold e*a, with an interval check
    j,z=0,1
    while z<a*Elo:
        j+=1
        z*=p
    assert z>a*Ehi and z//p<a*Elo
    return j,z


def samples(a,u,v,p,s,aexp):
    N=p**s
    j,z=first_power(p,aexp**2*N**2)
    assert z>aexp**2*N**2 and p<a
    if p==2:
        # The reduction condition itself fixes the spacing.
        step=next(i for i in range(1,s+1) if (2**i-1)%a==0)
        assert s%step==0
        ratio=z//2
    else:
        assert N%4==3
        step=2
        ratio=z if a%p==0 else z//p*(p-1)
    raw=trans=hits=0
    for t in range(1,j):
        D=euler(a,u,v,p,t)
        if p!=2:
            R=euler(a*z,u,v,p,t)
        else:
            # Both lifted fields have residue degree f_2, ramification
            # index respectively z/2 and z.
            R=F(int(pow(2,t,a)==1),z)
        assert D==ratio*R
        raw+=1
        if not R:
            continue
        trans+=1
        assert (t-s)%step==0 and (-t-s)%step==0
        # sinc(pi * nonzero integer)=0. Neither sin nor the spherical
        # density at an off-diagonal position is needed.
        assert (-t-s)//step!=0
        if (t-s)//step==0:
            assert t==s
            hits+=1
    assert hits==int(euler(a,u,v,p,s)>0)
    return raw,trans,hits,j


def toy():
    count=rows=tested=kept=even=odd=wild=tame=good=other=0
    primes=fk.primes_upto(47)
    for a in range(3,52,2):
        A=2*a
        j,m=first_power(3,A**6)
        k,n=first_power(5,A**6)
        for p in primes:
            t=1
            while p**t<=Elo*A**6:
                assert euler(m*n,1,1,p,t)==0
                t+=1
                count+=1
        for p in primes:
            if p>=a:
                break
            for s in range(1,12):
                N=p**s
                if N>A**7:
                    break
                if p==2:
                    if (N-1)%a:
                        continue
                elif N%4!=3 or (30*a%p and (s<3 or (N-1)%a)):
                    continue
                j,z=first_power(p,A**2*N**2)
                if p!=2:
                    for q in primes:
                        if q==p:
                            continue
                        i=1
                        while q**i<=z//p:
                            assert euler(a*z,1,1,q,i)==0
                            other+=1
                            i+=1
                for u in divisors(a):
                    for v in divisors(a):
                        x,y,h,_=samples(a,u,v,p,s,A)
                        rows+=1
                        tested+=x
                        kept+=y
                        if p==2:
                            even+=h
                        else:
                            odd+=h
                            if a%p==0:
                                wild+=h
                            elif p==3:
                                tame+=h
                            else:
                                good+=h
    assert min(wild,tame,good,even)>0
    print("toy calibration",count,"other bases",other)
    print("toy lifts",rows,"powers",tested,"nonzero",kept)
    print("recovered",even,odd,"odd split at p|a, p=3 outside a, good",wild,tame,good)


def full():
    count=biggest=0
    for p in (2,7,11,19,23):
        for w in range(4 if p>2 else 1):
            b=2 if p==2 else w+2+(w%2==0)
            s=b*(2*((b+256+2*b-1)//(2*b))+1)
            m=p**w*((p**s-1)//(p**b-1))
            assert m>2**256 and 2*m<=p**s
            # On (4710), (4703) is already checked in localfactor.py.
            j,z=first_power(p,(2*m*p**s)**2)
            ratio=z//2 if p==2 else (z if w else z//p*(p-1))
            c=euler(m,m,m,p,s)
            d=F(int(pow(2,s,m)==1),z) if p==2 else euler(m*z,m,m,p,s)
            assert c==ratio*d and c>0
            assert 4*m*z<(2*m)**19
            biggest=max(biggest,(4*m*z).bit_length())
            count+=1
    print('large lifts',count,'maximum bits of 4*a*p^k',biggest)


if __name__=='__main__':
    constants()
    smooth()
    toy()
    full()
    print('PASS')
