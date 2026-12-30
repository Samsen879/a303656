"""From grh-20261223: python3 -I -B -S code/zeroband.py | cmp - code/receipts/zeroband.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial, ceil, gcd, lcm, comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
from moments import logbounds
from fibrekit import primes_upto, order


def constants():
    L=65536
    lo,hi=logbounds(2)
    tlo,thi=16*lo,16*hi
    assert 11<tlo<thi<12
    assert (6*lo-4)*L/thi**2>80
    assert F(4,11)<F('.4') and F(49,11)**2<20
    assert 8*thi/L<1 and (F('.45')-F('.4'))*L/thi>80
    assert F(5,4)**20<2**7
    assert 5*(1+F(20**2))<2400
    def test(w):
        return 4*(1-(logbounds(F(w,8))[1]+1)/w)
    assert test(11)>F('3.5')
    assert 4*hi+1<4 and 2+F(1,11)<F(9,4)
    assert F(4,1)/(1+F(1,22))>F(7,2)
    assert F(3,5)*F(7,2)*F(49,100)>1
    assert F('.2341')>F(2,9)+F(1,L)
    assert F(1,2)*(3*L+logbounds(30)[1])+3<2*L
    assert 8*((F('.4')+80*thi/L)/lo+F(1,L))<F('4.8')
    assert 8*(80/lo+1/tlo)<925
    assert F('4.8')**2+1<25
    assert 2*2*F(3,2)*25==150
    assert F(1,4)+4*hi/20 < F('.4')
    assert F('1.36')*(1+F(L,2))<L
    assert 2400+2*5*2*L**2+2*L**2<24*L**2
    assert 174*(F(1,L)+F(1,78))*2**1220<L**78
    print('6ln(2)-4 times L/lambda^2 floor x1e6',int(10**6*(6*lo-4)*L/thi**2))
    print('kernel heights: t=0,4/lambda,.4 bounds at log2 L=16 x1e9 ceil',
          *(ceil(F(10**9*8,L)*ceil((t*L+80*thi)/lo)) for t in (0,4/tlo,F('.4'))))
    print('integer primorial comparison x1e6 floor',int(test(11)*10**6))
    print('tails and outer weighted sum <2^-1220 PASS')
    for e in (16,24,32,48,64,71,128,256,512,1024,8192):
        print('log2 L',e,'height ceiling x1e9',ceil(10**9*49/(e*lo)))


def cdf(x,n):
    return sum((-1)**i*comb(n,i)*max(x-i,F())**n for i in range(n+1))/factorial(n)


def window(x,n):
    return cdf((x+1)*(2*n),n)-cdf((x-F(1,2))*(2*n),n)


def kernels():
    num=0
    for n in (6,7,8,17,64):
        for i in range(81):
            x=F(i,64)
            v=window(x,n)
            assert type(v) is F and 0<=v<=1 and window(-x,n)==v
            assert (v==1)==(x<=F(1,2)) and (v==0)==(x>=1)
            num+=1
    print('compact splines exact',num)


def sample():
    # Euler-side check only, no zeros estimated at the toy parameters.
    ps=primes_upto(23**5)
    counts=[0]*6
    for d in range(3,24,2):
        seen=[0,0,0]
        for p in ps:
            if p>=d**5:
                break
            if p in (2,3,5) or d%p==0:
                continue
            t,k=p,1
            while t<d**5:
                if t>d**3 and (t-1)%d==0:
                    counts[0]+=1
                    a=(t-1)//d
                    ok=pow(9,a,p)==1 and pow(25,a,p)==1
                    split_i=ok and t%4==1
                    diff=int(ok)-int(split_i)
                    if k==1:
                        assert diff==int(p%4==3 and ((p-1)//2)%(
                            d*lcm(order(9,p),order(25,p)))==0)
                    else:
                        counts[1]+=1
                        assert diff==int(p%4==3 and k%2 and
                            a%lcm(order(9,p),order(25,p))==0)
                    if diff:
                        assert k%2
                        counts[2+(k>1)]+=1
                        seen[0 if k==1 else 2]+=1
                        if k==1 and d**7<=t*t<=d**9:
                            seen[1]+=1
                            counts[4]+=1
                    counts[5]+=int(split_i)
                k+=1
                t*=p
        print('toy d prime plateau higher',d,*seen)
    assert min(counts)>0
    print('Euler tests, powers, prime diff, higher diff, plateau, both split',*counts)


if __name__=='__main__':
    constants()
    kernels()
    sample()
    print('PASS')
