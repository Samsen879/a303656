"""Here: python3 -I -B -S code/support.py"""
from math import prod,gcd,lcm,comb,ceil
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds
from rays import fac,fk,ds

def weight(h):
    # h maps distinct odd prime divisors to their positive exponents.
    R=prod(h); a=R.bit_length()-1
    s=len(h); m=sum(h.values()); b=m.bit_length()-1
    radial=F(1,R*a*(a+1))
    x=F(1,2**b*(b+1)*(b+2)*comb(m-1,s-1))
    y=prod(F(1,v*(v+1)) for v in h.values())
    return radial*(x+y)

def quota(D,h):
    q=max(h)
    kappa=F(4,3) if q<=31 else F(1)
    I=prod(F(4,3) if l<=31 else F(2) for l in h if l<q)
    return weight(h)*D/(100000*kappa*I)

def constants():
    assert 9**5<2**16 and 225<2**8 and F('2.1')*8<17
    assert 50**3<300001 and F('2.1')==F('2.08')+F(1,50)
    assert logbounds(2)[1]<F('.7') and 2+F('.7')*4<=5
    assert 4*5*5000==100000 and 100000*F(4,3)<2**18
    # t>=2^384. Small primes cost at most 2^340 log2(t+1) bits.
    t=2**384
    assert F(1,340)+F(385*2**340,t)<F('.003')
    assert 18+2*385<t//1000
    assert 1-F('.15')-3*F('.003')-F('.001')==F('.84')
    assert F(5,6)+F('.003')<F('.837') and F(17,38)<F(1,2)
    assert t+3<2**(t.bit_length()+1) and t.bit_length()+2<t//2
    assert F(8,38)<1 and F('.16')+F('.003')==F('.163')
    print('binary cutoff constants PASS')
def profiles():
    n=0
    def compositions(t,s):
        if s==1:
            yield (t,);return
        for a in range(1,t-s+2):
            for z in compositions(t-a,s-1):yield (a,)+z
    for h in range(1,17):
        r=sum(F(2,i*h*(h+1)) for i in range(2**h+1,2**(h+1),2))
        assert r<=F(1,h*(h+1))
    primes=(3,5,7,11,13)
    for s in range(1,6):
        l=primes[:s];R=prod(l);a=R.bit_length()-1
        z=F()
        for m in range(s,19):
            c=0
            for ex in compositions(m,s):
                h=dict(zip(l,ex));v=weight(h)
                z+=v;n+=1;c+=1
                tau=prod(e+1 for e in ex)
                assert v*R*a*(a+1)*tau**2>=1
                b=m.bit_length()-1
                assert v*R*a*(a+1)*m**s*(b+2)**2>=1
            assert c==comb(m-1,s-1)
        assert z<=F(2,R*a*(a+1))
    print('profiles',n)
def cases():
    n=g=0
    for D in range(300003,304003,2):
        for s in ds(D):
            for v in ds(gcd_free(D//s,s)):
                if v>s:continue
                k=v*s
                assert D*k<=D*D and k<=s*s
                # (k^2/D)^(1/3) / s <= D^(-1/6).
                assert k**4<=D*s**6
                assert 50**3*k<=D**2
                n+=1
        h=fac(D)
        for s in ds(D):
            q=sum(F(1,b) for b in ds(D) if b>=s)
            assert q*s<=len(ds(D))
            g+=1
    print('shapes, short-axis tails',n,g)
def gcd_free(x,y):
    while (a:=gcd(x,y))>1:x//=a
    return x
def panel():
    group=defaultdict(list)
    for p in fk.inert_primes(600005,2**21):
        h,g=fk.periods(p);D=lcm(h,g)
        if D<=300001:continue
        s=D//min(h,g);k=D//gcd(h,g)
        assert k<=s*s and k<=D and k**4<=D*s**6
        group[D].append((p,s,p//2//D))
    n=m=0
    for D,rows in group.items():
        assert len(set(c for p,s,c in rows))==len(rows)
        assert sum(p.bit_length()-1 for p,s,c in rows)*5<16*D
        t=D.bit_length()-1
        assert 2*sum(F(1,c) for p,s,c in rows)<=3+t
        low=defaultdict(int)
        for p,s,c in rows:
            assert pow(9,D,p)==1
            assert pow(9,D//s,p)==1 or pow(25,D//s,p)==1
            low[s]+=p.bit_length()-1
        assert all(s*z<8*D for s,z in low.items())
        n+=len(rows);m+=len(rows)>1
    print('true primes, orders, repeated',n,len(group),m)
def examples():
    for P in ((3,),(3,5),(3,5,7),(3,5,7,11,13)):
        for n in range(1,2500):
            h={p:(n if p in (3,5) else 1) for p in P}
            D=prod(l**v for l,v in h.items())
            if D<=300001:continue
            t=D.bit_length()-1;z=quota(D,h);tau=prod(v+1 for v in h.values())
            j=max(38,t+1)
            if z>=t+3 and (z-t-3)**6*j**6>=17**6*tau**6*D**5:
                controls=(floor_F(2*z),ceil(16*D/(5*z)),ceil(8*D*tau/(j*z)))
                assert controls[0]>1 and controls[1]>j and controls[2]>1
                print('support',P,'exponent',n,'bits',t+1,
                    'min residual C bits',controls[0].bit_length(),
                    'upper j',controls[1],'upper s',controls[2])
                break
        else:assert False
def floor_F(x):return x.numerator//x.denominator
if __name__=='__main__':
    constants();profiles();cases();examples();panel()
