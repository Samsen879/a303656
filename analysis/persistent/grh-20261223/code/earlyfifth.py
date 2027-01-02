"""Replay here: python3 -I -B -S code/earlyfifth.py"""
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil,isqrt,comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import marginal as mg
from moments import expbounds,fac,divisors
from allowance import rational_mask
def lowH():
    # The g=21 endpoint; all intermediate integers from g=8 have the same estimates.
    mg.rows=[('2.01',4,5,3,8),('3.1',4,8,7,12),('5.5',21,28,20,27)]
    mg.constants()
    for B,h,v,C in ((8,59,2,4000),(28,61,5,42000)):
        assert 2*C>16+48*B+104*B*B+60+12 and C>24*B+8
        assert (C+8+h+1)*F('.694')<2**(h-41-v)
        assert (C+8+h+1+2**20)*F('.694')<2**(h-7)
    assert F('.743')<expbounds(F(-1,4))[0]
    assert F('.954')<expbounds(F(-1,32))[0]
    print('small H PASS')
def factors():
    N=2**20; Q=2**96
    sv=bytearray([1])*(N+1)
    for p in range(2,isqrt(N)+1):
        if sv[p]:sv[p*p::p]=bytes(1+(N-p*p)//p)
    s=Q;cnt=0
    assert F('1.54')**2>F(4,3)**3 and F('2.829')**2>8
    for t in range(3,N,2):
        if not sv[t]:continue
        cnt+=1
        u=1540 if t<=31 else 2829
        y=isqrt(isqrt(t*Q**4))
        assert y**4<=t*Q**4<(y+1)**4
        a=2*u*t*y**3*Q**5
        b=1000*(t-1)*(y**3-Q**3)*(y**5-Q**5)
        s+=(s*a+b-1)//b
    assert s<F('87.48')*Q
    assert 2*F('2.829')*N/(N-1)/(1-F(1,2**15))/(1-F(1,2**25))<6
    tail=F(48,32*20)/F('.693')
    assert F('87.48')*expbounds(tail)[1]<98
    print('local factors',cnt,'up x2^96',s,'PASS')
def losses():
    L=62;j=2**L;Y=F(1,5)
    R=19
    D=F(2**14*(L+1),j)
    s,e=rational_mask(L)
    B=F('.205')
    assert (Y+e+F(2,j))/(1-s)<B
    G=F(1,2)-2*B
    assert G==F('.09') and 9*G>F('.8')
    assert 2*(B-G)<F('.5')-B and 3*(F('.5')-B)>F('.8')
    assert 2*G+G>B and F('.5')-B/2-(B-G)>B
    assert 2*B+F(1,12)<F('.49999') and (L+7)<j*F('.00001')
    assert 14+16+2**13+4000<2**14
    assert F(5,2)*(F('.5')-B)+F('.064')>F('.8')
    assert F('.295')/2>F('.14') and F('.2')*F(3,4)<F('.14')+F('.295')/4
    loss=(F('.18')+F(6**R*(L+1),j))/R
    assert F('.01')-loss>F('.00008')
    assert F(7,8)*R/(R-1)<1 and 1/(1-F(7,8)*R/(R-1))<16
    assert F(16+L+1,j)<F('.000005')
    assert D<F(1,2**42) and 10*D+F(1,j)<F('.000001')
    assert Y+3*D+D<F('.200001') and F('.2')+3*D+B/2<F('.303')
    for A,H in [('2.01','.200001'),('3.1','.303')]:
        assert F(H)/4<G and F(H)/F(A)+F('.400002')<F('.49999')
        assert j*F(H)*F('.693')>=2**59
    assert j*F('.693')>2**61
    assert F('.2')-2*D-10*D>F('.199') and F('.199')/2>F('.099')
    assert F('.200001')-G<F('.111')
    assert (F('.111')-G+F(4,j)/F('.693'))/G<F('.234')
    assert (F(4096,4095))**2<F('1.001') and F('1.1')**8>2
    price=(F('6.4')/F('.199')+F('2.4')/F('.099')+2*F('.234')*F('3.2')/G)/F('.693')
    assert price<106
    assert F(40,3)/F('.693')<20
    K=2**8*148+2**3*3163
    cost=K*20*98*F('1.001')*F('1.1')*106/(j-1)
    assert cost<F('.0000000032')
    reserve=F('1.4')/2**20+F('.00000007')+F(1,2**209)+F(1,2**53)
    short=F(35*2**27,6*(j-1))
    assert short<F('.00000000017')
    assert reserve+F('.0000000032')+F('.00000000017')<F('.00000141')
    print('R',R,'loss up 1e15',ceil(loss*10**15),'price up 1e6',ceil(price*10**6),'K',K)
    print('x1e18 up',*[ceil(x*10**18) for x in (cost,short,1/F(2**53),reserve+cost+short)])
def probes():
    n=0
    for r in range(1,100001,2):
        f=fac(r)
        I=prod(F(4,3) if t<=31 else F(2) for t in f)
        val=I**2*sum(1/prod((F(4,3) if t<=31 else F(2) for t in fac(d)),start=F(1)) for d in divisors(r))
        assert val**19<=prod(comb(6**19+i-1,i) for i in f.values())
        n+=1
    print('exact gcd divisor moments',n)
    # Exponent grid for the four and five factor cases in the proof.
    # Use a multiset of prime sizes. Do not assume equal sizes indicate equal primes.
    def run(N):
        b=205*N//1000;ban=N//2-b
        assert b*1000==205*N
        cap=4*N//5
        out=Counter()
        def test(fs,tot):
            if tot>=N//2:
                bits=1
                for x in fs:bits|=bits<<x
                if bits>>b & ((1<<(ban+1-b))-1):return
                rest=list(fs);blocks=[]
                while rest:
                    x=rest.pop(0)
                    if rest and x+rest[0]<b:x+=rest.pop(0)
                    blocks.append(x)
                if len(blocks)==5:
                    assert len(fs)==5 and fs[0]+fs[1]>ban
                    assert 2*sum(fs)>=5*(ban+1)
                    out['five']+=1
                else:
                    assert len(blocks)<=4 and max(blocks)<b
                    out['small']+=1
                out['any']+=1
            for x in range(fs[-1] if fs else ban-b+1,min(b,cap-tot+1)):
                if any(b<=x+y<=ban for y in fs):continue
                test(fs+[x],tot+x)
        test([],0)
        assert min(out.values())>0
        print('grid',N,sorted(out.items()))
    run(400)
if __name__=='__main__':
    lowH()
    factors()
    losses()
    probes()
