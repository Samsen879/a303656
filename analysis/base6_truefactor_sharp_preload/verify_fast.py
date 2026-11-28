"""Proof-compressed, integer-only replay. Python 3.9+, assertions enabled.

It proves all 40960 chords using 80 extremal chords and the monotone-arc
lemma in the report; verify_canonical.py separately enumerates every chord.
No generator imports. Run: python3 -I -B verify_fast.py
"""
import json
import sys
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter


def norm(z):
    return z[0]**2+z[1]**2


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def rotate(z,g):
    a,b=g; p=norm(g)
    x,rx=divmod((a*a-b*b)*z[0]+2*a*b*z[1],p)
    y,ry=divmod((a*a-b*b)*z[1]-2*a*b*z[0],p)
    assert rx==ry==0 and x*x+y*y==norm(z)
    return x,y


def certify_prime(p,proof):
    fs={int(q):int(e) for q,e in proof['factors'].items()}
    F=prod(q**e for q,e in fs.items())
    assert p>2 and F==int(proof['F']) and (p-1)%F==0 and F*F>p
    for q,e in fs.items():
        assert q>=2 and e>0 and all(q%d for d in range(2,isqrt(q)+1))
        a=int(proof['bases'][str(q)])
        assert pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//q,p)-1,p)==1, 'prime_witness'


def replay(path):
    start=perf_counter(); d=json.loads(Path(path).read_text())
    L,K=int(d['L']),int(d['K']); assert L>=1 and K%4==0
    A,B=9**L,25**L
    H,D,E=3*A+25*B,12*B-3*A,A+10*B
    h=D-5; Delta=h*h+20*E; alpha=(Delta-100,20*(h+10))
    M=40*D*E*Delta*norm(alpha); m=M//4096
    assert M==int(d['M'])==4096*int(d['m']) and m%2
    groups={1:{'bulk':[],'corrector':[]},2:{'bulk':[],'corrector':[]}}
    rows=[]; primes=set(); reverse=0; extremes=0; total=0
    for f in d['packs']:
        a,b,p,r=(int(f[k]) for k in ('a','b','norm','y_root'))
        assert norm((a,b))==p and gcd(p,10*D*E*Delta*norm(alpha))==1
        assert p not in primes, 'duplicate_norm'
        assert a%m==1 and b%m==0 and a%4096==7 and b%4096==2, 'canonical_orientation'
        assert a%(2*D*E)==1 and b%(2*D*E)==0
        certify_prime(p,f['proof']); primes.add(p)
        I=-a*pow(b,-1,p)%p; assert (I*I+1)%p==0
        fvalue=(5*r*r-h*r+5-E-(h+10)*I if f['edge']==1
                else 5*r*r+(-h+10*I)*r-5-E-h*I)
        assert fvalue%p==0, 'parameter_root'
        assert [pow(v,(p-1)//2,p) for v in (Delta,alpha[0]+alpha[1]*I,alpha[0]-alpha[1]*I)]==[1,1,p-1]
        j=int(f['base6_axis_index']); assert p%24==13 and j==(p-5)//8
        assert pow(6,4*j+2,p)==p-1
        s=1 if j%2==0 else -1
        assert f['base6_direction']=='conjugate' and (pow(6,2*j+1,p)-s*I)%p==0
        rows.append((r,p)); groups[f['edge']][f['kind']].append((a,b))
    Y=1<<(K//4); lo,hi=13*Y//16,7*Y//8
    assert sorted(t['u_mod5'] for t in d['targets'])==list(range(5))
    for target in d['targets']:
        r5=int(target['u_mod5']); equations=[(10*r5,50)]+rows
        T=prod(p for _,p in equations)
        r=sum(a*(T//p)*pow(T//p,-1,p) for a,p in equations)%T
        y=lo+(r-lo)%T
        assert T.bit_length()==d['period_bits'] and T<hi-lo and y==int(target['y']) and y<hi
        assert all(y%p==a%p for a,p in equations)
        z=y//10; t=50*z*z-h*z+13*(B//5)-A-1
        P=(h-3*t,t); S=norm(P); n=S+H
        assert 1<<K<=S<1<<(K+1) and n%120==6+24*r5==target['n_mod120']
        assert n%96==78 and n.bit_length()==target['n_bits']
        counts=[]
        for edge in (1,2):
            Q=(P[0]+1,P[1]+3) if edge==1 else (P[0]+3-y,P[1]-1-3*y)
            gap=(D,E)[edge-1]; label=(2*L+2,2*L) if edge==1 else (2*L,2*L+1)
            assert norm(Q)==S+2*gap==n-3**label[0]-5**label[1]
            raw=Q[0]-P[0],Q[1]-P[1]
            assert raw[0]%2==raw[1]%2==1 and gcd(*raw)==1
            assert 64*K*(K+1)*(norm(raw)//2)<S
            bulk,correctors=groups[edge]['bulk'],groups[edge]['corrector']
            assert len(bulk)==10 and len(correctors)==4
            # All subset angles lie in an interval of length < 0.1 radians.
            assert all(a>0>b for a,b in bulk)
            assert sum((Fraction(-2*b,a) for a,b in bulk),Fraction(0))<Fraction(1,10)
            G=(1,0)
            for g in bulk: G=mul(G,g)
            for a,b in bulk+correctors:
                p=a*a+b*b
                assert (a*Q[0]+b*Q[1])%p==(a*Q[1]-b*Q[0])%p==0
                assert (a*Q[0]-b*Q[1])%p or (a*Q[1]+b*Q[0])%p
                reverse+=1
            for k,g in enumerate(correctors):
                R0=rotate(Q,g); R1=rotate(R0,G); bounds=[]
                for R in (R0,R1):
                    # Positive cross and dot put both extremes in the same
                    # first-quadrant arc relative to P. The short positive
                    # bulk path cannot leave and re-enter that quadrant.
                    assert P[0]*R[1]-P[1]*R[0]>0 and P[0]*R[0]+P[1]*R[1]>0
                    dx,dy=R[0]-P[0],R[1]-P[1]; q=(dx*dx+dy*dy)//2
                    det=dx*P[1]-dy*P[0]
                    assert dx%2==dy%2==1 and gcd(dx,dy)==1 and det%2==0
                    assert 2*q*S==(gap-q)**2+det*det
                    u=64*K*K*(K+1)*q-K*S; center=(17 if edge==1 else 41)+2*k
                    assert 64*K*K*q<S<64*K*(K+1)*q
                    assert (2*center-1)*S<128*u<(2*center+1)*S
                    bounds.append(q); extremes+=1
                assert bounds[0]<bounds[1]
            counts.append(4*(1<<len(bulk)))
        assert counts==target['counts'] and target['bin_counts']==[1024]*8
        total+=sum(counts)
        print('target class',n%120,'mod120;',n%1728,'mod1728; counts',counts)
    assert len(primes)==28 and total==40960 and reverse==140 and extremes==80
    print('PASS: 28 proved primes, 80 extremal chords certify 40960 distinct primitive critical chords; 140 reverse failures')
    print('seconds',round(perf_counter()-start,3))


if __name__=='__main__':
    replay(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('canonical_base6_mesh_inputs.json'))
