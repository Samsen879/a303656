"""Here: python3 -I -B -S code/neardegree.py | cmp - code/receipts/neardegree.txt"""
from fractions import Fraction as F
from bisect import bisect_right
from functools import cache
from math import comb,ceil,isqrt,prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,fk
from earlycaps import root,I,divisors,phi
scale=10**24
coef=F(200)
@cache
def primesizes():
    v=1;out=[]
    for t in fk.primes_upto(10000):
        if t==2:continue
        v*=t;out.append(v**4)
        if v>1<<4097:return out
    assert False
@cache
def grid(u):
    return root(F(1<<u),8,100)
@cache
def sums(k):
    a=b=0;out=[]
    for i in range(k//2+1):
        v=comb(k,i);a+=v;b+=v*i
        out.append((a,b))
    return out
def prob(k,A,B):
    assert 0<A*2<=B and k>1
    a,b=sums(k)[A*k//B]
    r=A*k*a-B*b
    assert r>0
    return F(r,(A*k)<<k)
def finite():
    # C in (2^(u/4),2^((u+1)/4)]. The prime window j is in [i,i+w).
    total=0;allcells=0
    for l in range(8,12):
        w=1<<(l-4);piece=0;cells=0
        for i in range(1<<l,2<<l,w):
            V=F(693*i,1000)
            T=F(int(10**10*coef*root(V,2)[0]*logbounds(V)[0]),10**10)
            t=root(T,2)[0]
            assert t>117
            first=(int(T**4)).bit_length()-1
            assert 1<<first<=T**4<1<<(first+1)
            for u in range(first,(i+w-1+1)//2):
                # k is a certified upper bound for the number of distinct odd factors.
                k=bisect_right(primesizes(),1<<(4*(i+w-1)-u))
                K=max(F(2),F(1,2)/prob(k,2*i-3*(u+1)-16,4*i-(u+1)))
                x=grid(u)[0];y=grid(u+1)[1]
                B=1+F(694*(u+1),8000)
                p=((1/x**4-1/y**4)/4+B/x**6)/2
                p+=F('.015')/t*((1/x**3-1/y**3)/3+B/x**5)
                piece+=ceil(scale*w*F('1.54')*K*F('1.296')*p)
                cells+=1
        print('windows',1<<l,2<<l,'cells',cells,'price x1e15',ceil(F(piece,10**9)))
        total+=piece;allcells+=cells
    print('finite',allcells,ceil(F(total,10**9)))
    return F(total,scale)
def remaining():
    # All bounds outside the finite grid, using the same K=200.
    assert coef==200
    v=F(177)
    assert logbounds(v)[0]>F('5.17') and expbounds(F('.30')+v/((v-1)*F('5.17')))[1]<F('1.65')
    assert coef*root(v,2)[0]*logbounds(v)[0]>117**2>13000
    assert logbounds(60)[1]<F('4.1') and logbounds(960)[1]<7
    assert F('2.221')*(F(1,2)+F('4.1')/v)<F('1.17')
    assert F('2.221')*(F(1,2)+7/v)<F('1.21')
    assert F('.351')*F('1.296')*(F(1,4)+1/v)+F('1.17')*F('.501')/16<F('.154')
    assert 147*(F('1.21')+F('.351')/v)<197
    # Integration of C/phi(C).
    assert F('1.296')*(F(1,2)+F('2.12')*(1+5+F(1,2))/13000)<F('.65')
    assert logbounds(13000)[1]<10
    # Late cut and two moment comparisons.
    V=F(2835);lg=F('7.94');b=F('.693')
    assert 4095*b>=V and lg<logbounds(V)[0] and logbounds(V)[1]<F('7.96')
    assert 8*logbounds(2)[1]<F('5.55') and logbounds(256)[0]>F('5.54')
    assert (10*F('7.96')+F('5.55'))**2 < F('.566')*F('5.54')*(V-12*F('7.96')-F('5.55')-410)
    assert F('.434')**2/6>F(1,32)
    assert V/4-F('5.55')>F('1.6')*V/F('6.5')
    assert logbounds(V/F('6.5'))[0]>F('6.07') and 5*F('.694')/F('6.07')<F('.575')
    assert F('5.55')<F('6.07')
    # C>X^(1/8), all windows.
    def geo(a):
        return root(F(1,1<<(256*a.numerator)),a.denominator)[1]/(1-root(F(1,1<<a.numerator),a.denominator)[1])
    large=1970*F('.65')*(F('.5')/F('2.12')*geo(F('.145'))+
                          F('.015')/(117*F('1.62'))*geo(F('.0825')))
    # j>=4096, C<=X^(1/8). Integrate from 4095 log(2)>=V.
    late=F('1.54')*16*F('.515')*F('.65')/(F('1.5')*coef**2*b*lg)
    def pw(a):
        return 1/(b*(a-1)*root(V**(a-1).numerator,(a-1).denominator)[0])
    far=F('1.54')*4*F('.65')*(F('.5')/F('1.425')*pw(F('2.85'))+
              F('.015')/(F('.925')*root(coef*lg,2)[0])*pw(F('2.10')))
    print('large late far x1e15',*[ceil(a*10**15) for a in [large,late,far]])
    return large+late+far
def sample():
    # Couple to fair subsets: use the support of real D and exhaust every split.
    n=cases=n0=y=chosen=smaller=0
    orig=retained=0
    X=1<<23
    for p in fk.inert_primes(10000001,10500000):
        n+=1;M=p//2;h,g=fk.periods(p)
        A,B=M//h,M//g;P=A*B;D=lcm(h,g);C=M//D;r=gcd(h,g)
        assert r*P==C*M and P*P==C*lcm(A,B)*P
        ds=sorted(fk.factorize(D))
        k=len(ds)
        if k>1:
            w=prod(ds);vals=divisors(w)
            for a in [F(1,4),F(3,8),F(1,2)]:
                b=prob(k,a.numerator,a.denominator)
                t=sum(d**a.denominator<=D**a.numerator for d in vals)
                assert F(t,1<<k)>=b
                cases+=1
        if 10000*P*P>M:
            n0+=1
            if C**6>X and 16*(P//(C*C))**2<=D:y+=1
            elif 10000*P<=r:chosen+=1
            else:
                assert 20000*lcm(A,B)*P>X
                assert C**6<=X or 32*P*P>X*C**3
        # Tighten the new criterion to 40 m u v > X only in this test.
        if 20000*P*P<=X:continue
        for u in divisors(A):
            for v in divisors(B):
                z=u*v;m=lcm(u,v)
                if 20000*z*z<=X:continue
                orig+=1
                assert M%m==0 and pow(9,M//u,p)==pow(25,M//v,p)==1
                if 40*m*z>X:
                    retained+=1
                    assert phi(m)==prod((t-1)*t**(a-1) for t,a in fk.factorize(m).items())
                    assert 40*z*phi(m)>X*F(phi(m),m)
                else:smaller+=1
    assert n==15546 and 0<retained<orig and orig==retained+smaller
    print('sample n subset-tests high common moderate old test-retained',n,cases,n0,y,chosen,orig,retained)
if __name__=='__main__':
    sample()
    total=remaining()+finite()
    print('price x1e15',ceil(total*10**15))
    assert total<=F('.000124385348127')
    assert total+F('.002143575000001')+F('.09205')<F('.094337679105')
    assert F('.09')+F('.002006168440001')<F('.09205')
