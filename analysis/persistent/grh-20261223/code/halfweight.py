"""Here: python3 -I -B -S code/halfweight.py | cmp - code/receipts/halfweight.txt"""
from fractions import Fraction as F
from math import factorial, lcm, ceil, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
from moments import logbounds
from fibrekit import primes_upto, factorize, order


def ex(t):
    return sum(F(t)**k/factorial(k) for k in range(48))


def constants():
    arctan=lambda n:4*sum((-1)**k*F(1,(2*k+1)*d**(2*k+1))
                           for d in (2,3) for k in range(n))
    pi0,pi1=arctan(12),arctan(13)
    assert pi0>F('3.14159') and pi1**2<F('9.88')
    harmonic=sum(F(1,n) for n in range(1,10001))
    assert harmonic-logbounds(10001)[1]>F('.577')
    gap=F('.577')+logbounds(8*pi0/15)[0]
    assert gap>F('1.09312')
    assert 8+F(8,27)+F(1,8)<F('8.5')
    assert 4*pi1**2*(1+1/ex(40))**4<40
    assert ex(10)>22000 and F(22000,21999)**3 < F('1.001')
    for N,t,h,c,b,a,k in [(40,F(4),F('2.5'),F('1.071'),F('1.077'),400,10),
                           (510,F('4.36'),F('4.36'),F('1.09'),F('1.093'),1000,127)]:
        assert 4*k<=N
        E=F(N,1)/(ex(k)-1)
        rem=F('21.25')/N**2+F('40.04')/N**3
        assert gap-E-rem>b
        assert t/4+5*(t-h)**2/(4*N)<=c
        assert t>0 and 0<h<=t and h<N
        # Expand the cubic in L-N for the longer endpoint.
        f=lambda x:(F(x,24)+c)*(2*x+h)**2-F(125,24)*x*(F(x,6)+h)**2
        vals=[f(N+i) for i in range(4)]
        coeff=[]
        while vals:
            coeff.append(vals[0])
            vals=[v-u for u,v in zip(vals,vals[1:])]
        q3=coeff[3]/6
        q2=coeff[2]/2-3*q3
        q1=coeff[1]-q2-q3
        assert min(coeff[0],q1,q2,q3)>0
        assert b-c-2*N/ex(4*N-t)>F(2,a)
        print('L>=',N,'rhs saving x1e9 floor',int(10**9*(gap-E-rem)),
              'lower loss',c,'upper Taylor positive','1/2 - 1/('+str(a)+'L)')
    tested=0
    for j in (40,41,42,50,64,100,128,256,510,1000,10000,1000000):
        for t,h,c in [(4,F(5,2),F('1.071'))]+([] if j<510 else [(F('4.36'),F('4.36'),F('1.09'))]):
            T=4*j-h
            H=6*j-T
            assert T>H and H>2*j
            for i in range(129):
                A=4*j-t+(F(j,6)+t)*i/128
                assert abs(A-T)<H
                assert A*(1-5*((A-T)/H)**2)>=4*(j-c)
                tested+=1
    print('endpoint grid',tested)


def sample():
    # Only test the predicates and exact support at small d.
    primes=primes_upto(1_000_000)
    sums={}
    groups={}
    cnt=tot=0
    e4=ex(4)
    up=e4+F(4**48,factorial(48))/(1-F(4,49))
    for p in primes:
        if p<7 or p%4!=3:
            continue
        cnt+=1
        M=(p-1)//2
        C=M//lcm(order(9,p),order(25,p))
        if C<3:
            continue
        ds=[1]
        for l,v in factorize(C).items():
            ds+=[d*l**i for i in range(1,v+1) for d in ds]
        for d in ds[1:]:
            if d**25<p**6 or min(factorize(d))**4<=d:
                continue
            assert (p*e4>=d**4)==(p*up>=d**4)
            if p*e4<d**4:
                continue
            assert (p-1)%(2*d)==0 and all(pow(g,M//d,p)==1 for g in (9,25))
            sums[d]=sums.get(d,0)+ceil(F(isqrt(p*10**24)+1,M))
            groups[d]=groups.get(d,0)+1
            tot+=1
    assert tot>0
    print('toy inert, incidences, groups, maximum count',cnt,tot,len(groups),max(groups.values()))
    print('toy only sum ceilings x1e12',sorted(sums.items())[:8])


if __name__=='__main__':
    constants()
    sample()
    print('PASS')
