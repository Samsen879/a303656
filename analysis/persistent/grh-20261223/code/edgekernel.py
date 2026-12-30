"""Here: python3 -I -B -S code/edgekernel.py | cmp - code/receipts/edgekernel.txt"""
from fractions import Fraction as F
from math import ceil,gcd,lcm,comb,prod
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds

def analytic():
    a,b=logbounds(2)
    assert F('.693')<a<b<F('.69315')
    L=630
    assert 2*F(4096,9)*a>L
    # The g_0 coefficient is 1/(1.4*(b+3)).
    assert 2*b< F('1.4') and 2+6*256*b<8*256
    tail=16*(1+1/F('15.4'))
    assert 9+tail/3<15
    assert logbounds(15)[1]<F('2.71') and 12*expbounds(F(1))[1]<33
    assert logbounds(960)[1]<F('6.87')
    first=F('2.001')*F(3,2)*(3+(3*F('2.71')+15+33)/L)
    assert first<F('9.28')
    assert 2*F('.708')**2>1
    n=F(1,2*L)+logbounds(F(9,4))[1]/a
    second=F('2.001')*((F('.35056')+F(1,2**630))*n+
                        F('2.221')*(L+F('6.87'))/(2*L*(1-F('.708'))))
    assert second<F('8.6')
    print('two bounds x1e9',ceil(first*10**9),ceil(second*10**9))

def arith():
    assert F(14,3*7)+F(1,3)==1
    p=[q for q in fk.primes_upto(65536) if q>2]
    assert len(p)==6541 and 100*prod(p)<989*prod(q-1 for q in p)
    for h in range(4):
        t=sum(ceil(F(10**12,q)) for q in p if 2**2**h<=q<2**2**(h+1))
        assert 100*t<71*10**12
        print('small h, reciprocal x1e12',h,t)
    z=F('.693')*16
    e=F('.45')*(6+4/z)/(16*z)
    assert e<F('.017') and logbounds(2)[1]+e<F('.71')
    assert F('9.89')*expbounds(F('.017')+F(1,65535)+F(1,11))[1]<z
    x=F(1,20)
    assert (5-3*x)/(1-x)**2<6
    main=3*F('.71')*F('.3')+6*F('.15')**2/4
    assert expbounds(main)[1]<2
    assert logbounds(2)[1]+F(2,256*2**256)<F('.694')
    assert F(5*18*3,45*10**6)==F('.000006')
    assert F('.101281863641')-F('.000006')==F('.101275863641')
    assert F('.101270331841')-F('.000006')==F('.101264331841')
    # Check every local lcm factor through exponent 30 and every odd m up to 2^14.
    for e in range(1,31):
        assert sum(max(i,k)==e for i in range(e+1)for k in range(e+1))==2*e+1
    pairs=0
    for m in range(1,2**14,2):
        n=sum(lcm(x,y)==m for x in divisors(m)for y in divisors(m))
        assert n==prod(2*e+1 for e in fac(m).values())
        pairs+=n
    print('Euler exponent',main,'pairs',pairs)

def table():
    j0=4096
    assert F('.694')*F('.26')*(1+F(1,j0))<F('.182')
    w=F('.182')*j0
    assert 1+3*w+3*w**2/2+w**3/6<F('.00104')*j0**3
    assert F('.694')*16<12 and F('1.4')*(12+3)==F('1.75')*12
    for t in [12,13,14,16,20,23,32,64,128]:
        j=2**t
        c=45*10**6*F(3,14)*F('1.75')*t**4*j**2
        out=[]
        for v in [F('.00104')*j**3,F('.182')*j,64000,7]:
            a=F('.24')-logbounds(c*v)[1]/(logbounds(2)[0]*j)
            out.append(a.numerator*10**9//a.denominator)
        print(t,*out)
        assert logbounds(c*7)[0]>5+F(4,8)

def examples():
    primes=yes=both=single=rep=overlap=0
    for p in fk.primes_upto(10**6):
        if p<7 or p%4!=3:continue
        h,g=fk.periods(p)
        M=(p-1)//2
        a,b=M//h,M//g
        primes+=1
        used=False
        for d in divisors(a*b):
            if d**25<p**6 or d**50>p**13:continue
            u=gcd(d,a);v=d//u
            m=lcm(u,v);Q=m*u*v
            assert b%v==0 and m**9>=p and m**50<=p**13 and Q<=m**3
            assert pow(9,M//u,p)==pow(25,M//v,p)==1
            assert d**25>=p**6 if p>Q**2 else p**13>=m**50
            used=True
            both+=int(min(u,v)>1);single+=int(min(u,v)==1)
            rep+=int(p>Q**2);overlap+=int(m!=d)
        yes+=int(used)
    assert min(both,single,rep,overlap)>0
    print('inert, with witness, both, single, past edge, overlap',primes,yes,both,single,rep,overlap)

if __name__=='__main__':
    analytic();arith();table();examples()
    print('PASS')
