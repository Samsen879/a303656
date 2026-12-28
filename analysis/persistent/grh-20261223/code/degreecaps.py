"""Here: python3 -I -B -S code/degreecaps.py | cmp - code/receipts/degreecaps.txt"""
from fractions import Fraction as F
from math import ceil,gcd,prod,lcm
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import fk
from divcheck import divisors
def bounds():
    j=256;v=F('.693')*j;w=F('.694')*j
    A=F('1.296')
    assert 8*F('.694')**4<2
    assert (56000*w**4)**6<(1<<j)*8**6
    assert (1<<j)>(512*2*j**4)**6 and j>6*42
    assert F('1.123')**6>2
    assert A**5<F('1.92')**2 and A**5<F('3.66') and A**4<F('1.414')**3
    # exp((15/4)(1/(3 sqrt3)+1/sqrt3)) = exp(5/sqrt3) < exp(2.9) < 20.
    z=F('2.9')
    assert z*z>F(25,3)
    p=t=F(1)
    for k in range(1,11):
        t*=z/k;p+=t
    assert p+t*z/(11-z)<20
    # K^(1/4) / sqrt(y) <= 2^(1/3) / V^2.
    assert 2**2<F('1.3')**6
    sc=(F(9,8)+2/v**4)**2/4+(F('.24')+26/v**2)/F(9,8)**4
    assert sc<F('.47')
    main=F('1.123')*A**2*(2*(1/v+F(1,6))**2+F('1.944')*3*(2/v**2+F(1,6)/v))
    assert main<F('.124')
    sm=F('.47')*6*F('1.414')*(1/v+F(1,12))
    large=F('.24')*3*F('3.66')*(F(3,2)/v+F(1,12))
    rest=20*5*F('3.66')*(2/v+F(1,12))*F('1.3')/v**2
    coeff=F('1.123')*(sm+large+rest)
    assert coeff<F('.672')
    c=F('.351')*F('.124')*w**4/2**42
    e=F('2.221')*(F(2,3)+F(10,256))*F('.672')/8
    assert c<F('.00001') and e<F('.131664') and c+e<F('.133')
    assert (1+F(1,j))**24<2
    mult=F('.124')*F('.694')*4
    assert mult==F('.344224')
    B=F('.000857133')
    Q=F(1<<256,(1<<256)-1)
    assert B*mult<F('.00031')
    fee=10*Q*(B*F('.133')+F('.00031'))
    assert fee<F('.0043')
    out=lambda *x:print(*(ceil(y*10**15) for y in x))
    print('x1e15 small c, uncut, small k, large k, remainder, low')
    out(sc,main,sm,large,rest,coeff)
    print('low main and error, relative high target, high total test, fee')
    out(c,e,mult,B*mult,fee)
    print('PASS')
def sample():
    # Two independent descriptions of the actual split positions. The cutoff X^(2/3)
    # is used for a nonempty small-window test of both sides of a degree filter.
    X=1<<23
    Tot=Counter();stat=[0]*6;low=Counter();sets=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        stat[0]+=1
        M=p//2;h,g=fk.periods(p)
        if (h*g)**3>=M**5:continue
        stat[1]+=1
        A=M//h;B=M//g
        f=fk.factorize(M);pr=list(f)
        div=divisors(M);sf=[d for d in div if all(d%(l*l) for l in pr)]
        left={u for u in div if pow(9,M//u,p)==1}
        right={v for v in div if pow(25,M//v,p)==1}
        assert left==set(divisors(A)) and right==set(divisors(B))
        triples={(u,v,d) for u in left for v in right for d in sf if (u*v)**3>M and
                 d**12<=X**5 and lcm(u,v)*d*d<=X and M%(lcm(u,v)*d)==0}
        other=set()
        for u in divisors(A):
            for z in divisors(B):
                P=u*z;m=lcm(u,z)
                if 2*P**3<=p:continue
                for d in divisors(M//m):
                    if m*d*d>X or d**12>X**5:continue
                    if d>1 and any(e>1 for e in fk.factorize(d).values()):continue
                    other.add((u,z,d));stat[2]+=1
                    c=gcd(u,z);k=P//(c*c)
                    assert c*k==m and 2*P**3>X
                    b=P*prod(l**(e-1)*(l-1) for l,e in fk.factorize(m*d).items())
                    jq=F(d,prod(l-1 for l in fk.factorize(d)))
                    J=lambda n:prod(F(l,l-1) for l in fk.factorize(n))
                    assert jq==J(d)
                    assert b*J(c)*J(k)>=c**3*k**2*d/jq
                    if b**3<=X*X:
                        low[d]+=1;stat[3]+=1
                    else:stat[4]+=1
                    Tot[d]+=1
        assert triples==other
        n=gcd(h,g)
        for d in sf:
            if n%d==0 and d*d<=n:
                stat[5]+=1
                assert (A,B,d) in triples
        sets+=bool(triples)
    assert sets==stat[1] and stat[3] and stat[4] and stat[3]+stat[4]==stat[2]
    print('sample p rare triples low high exact d, distinct d, d with low',*stat,len(Tot),len(low))
if __name__=='__main__':bounds();sample()
