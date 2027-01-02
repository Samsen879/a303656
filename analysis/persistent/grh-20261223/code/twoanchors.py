"""Here: python3 -I -B -S code/twoanchors.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt,lcm,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import divisors
from abovehalf import crt

def tests():
    assert F('.499')/2>F('.2491')>F('.5')-F('.251')
    assert F('.5')-F('.251')+F('.0001')<F('.2492')
    assert F('.251')+F('.4999')-F('.5')>F('.2508')
    assert 600+6+2000<2700 and 600-110-200>0
    assert 3000+205*2+3<3500 and 9950-3500>6400
    assert 100*(9950+2)<1000000
    assert 110+100-4>106 and 122+1000+100==1222
    # (1491), keeping the divisor gap as an explicit parameter.
    checked=0
    for r in (35,105,315,693,945,3465,5775):
        R=sorted(divisors(r))
        L=max(F(b,a) for a,b in zip(R,R[1:]))
        for e in R:
            b=r//e
            for w in range(1,200):
                if 4*w*w<=b:continue
                a=F(r,4*w*e*e)/L
                if a<=1:d=1
                else:
                    d0=max(x for x in R if x<=a*e*L)
                    d=d0//gcd(e,d0)
                assert b%d==0 and a<=d<=w*e
                checked+=1
    print('direction intervals',checked,'PASS')

def short():
    # Length is scaled down. Count the excluded units both ways.
    cnt=0;kept=0
    for r,q,t in product((45,105,225),(101,107),(1,2,4,13)):
        D=r*q
        H=1000
        bad=set()
        for e in divisors(r):
            T=isqrt(H//e)
            pres=set()
            for a,b in product(range(-T,T+1),repeat=2):
                if gcd(a,b)!=1 or (a+t*b)%(r//e):continue
                pres.add((a,b))
                bad.update(z for z in range(1,q) if (a+b*z)%q==0)
            assert len(pres)<=4+F(8*H,r)
            cnt+=1
        direct=set()
        T=isqrt(H)
        for a,b in product(range(-T,T+1),repeat=2):
            w=max(abs(a),abs(b))
            if gcd(a,b)!=1:continue
            if b%q==0:continue
            z=-a*pow(b,-1,q)%q
            if not z:continue
            e=D//gcd(D,a+b*crt(t,r,z,q))
            if e%q and w*w*e<=H:direct.add(z)
        assert bad==direct
        kept+=q-1-len(bad)
    print('direction lattice slices',cnt,'allowed units',kept,'PASS')

L=135
W=3
q0=(37,41)
early=(1,3,5,9,15)
def make(h):
    q=q0[h];n=(q-1)//4
    slots=[]
    for i,l in enumerate(early):
        # Independent genuine low line coordinate; using the unit 2 on one axis.
        z=(2**(1+h+i))%(l*W)
        top=tuple(1+(k+i*3)%(2*n) for k in range(n))
        slots.append((l,z,top))
    return slots
def mask(x,y,h):
    return tuple(i for i,(l,z,_) in enumerate(table[h]) if (x-z*y)%(l*W)==0)
def counts(h,S):
    q=q0[h]
    targets=[t for i in S for t in table[h][i][2]]
    # Direct summation of the original conditional row and its good complement.
    bad=good=0
    for a,b in product(range(q),repeat=2):
        hit=any((a-t*b)%q==0 for t in targets)
        bad+=hit
        good+=int(not hit and (a+b)%q==0)
    assert 2*bad<q*q
    assert bad==(1+(q-1)*len(set(targets)) if S else 0)
    assert good==(q-1 if S else q)
    return F(bad,q*q),F(good,q*q-bad)
table=[make(h) for h in (0,1)]
def verify_first(h,z,states,local):
    q=q0[h];n=(q-1)//4
    groups=Counter()
    for (x,y),v in states.items():
        if x%(W*z)==0 and y%(W*z)==0:groups[v[h]]+=1
    T=sum(groups.values())
    assert T*(W*z)**2==L*L
    mean=square=hit=0
    for S,m in groups.items():
        hit+=F(m,T)*local[h,S][0]
        values=Counter()
        for i in S:
            l,_,top=table[h][i]
            for t in top:values[t]+=F(1,gcd(l,z))
        den=F((q-1)*m,T*q*q)
        mean+=den*sum(values.values())
        square+=den*sum(a*a for a in values.values())
    exact=F((q-1)*n,q*q)*sum(F(1,l) for l in early)
    upper=F(n,q)*sum(F(1,lcm(l,l0)) for l,l0 in product(early,repeat=2))
    assert exact==mean and square<=upper and hit*square>=mean*mean
    return hit

def panel():
    states={(x,y):(mask(x,y,0),mask(x,y,1)) for x,y in product(range(L),repeat=2)}
    local={(h,v[h]):None for v in states.values() for h in (0,1)}
    for k in local:local[k]=counts(*k)
    alphas={(h,z):verify_first(h,z,states,local) for z in divisors(45) for h in (0,1)}
    minimum=min(alphas.values())
    assert minimum>0
    P=prod(q0)
    nz=(3,5,9)
    # The two early desired top ratios are both -1, outside all forbidden sets.
    # Distinct primes for the other independent lower blocks within each late round.
    aux=(43,47,53)
    r=[P*z*a for z,a in zip(nz,aux)]
    S=Counter()
    G=Counter()
    for (x,y),v in states.items():
        zset=tuple(i for i,a in enumerate(nz) if (x-2*y)%a==0)
        S[zset]+=prod(local[h,v[h]][1] for h in range(2))/L**2
        for i,z in enumerate(nz):
            if not (x%(W*z) or y%(W*z)):
                G[i]+=prod(F(q0[h]-1,q0[h]**2)/(1-local[h,v[h]][0]) for h in range(2))/L**2
    first=sum(S.values())
    factors=[]
    for i,z in enumerate(nz):
        # Product (1-alpha)^{-1} >= 1+sum(alpha), before averaging.
        a=prod(F(q-1,q*q) for q in q0)
        lower=a*(1+sum(alphas[h,z] for h in range(2)))/(W*z)**2
        assert lower<=G[i]<=sum(x for v,x in S.items() if i in v)
        factors.append(r[i]*sum(x for v,x in S.items() if i in v)/aux[i])
    H=min(factors)
    assert H>1
    low=Counter()
    for seen,p in S.items():
        for bits in product((0,1),repeat=3):
            active=tuple(i for i in seen if bits[i])
            low[active]+=p*prod((F(1,v) if b else F(v-1,v)) for b,v in zip(bits,aux))
    assert sum(low.values())==first
    for i,j in product(range(3),repeat=2):
        mass=sum(x for v,x in low.items() if i in v and j in v)
        assert mass*lcm(r[i],r[j])<=4
    total=positive=0
    for q in (67,71):
        tops=[[(i*7+j+1)%q for j in range(8)] for i in range(3)]
        points={a:{(a*b%q,b) for b in range(q)} for a in set(sum(tops,[]))}
        for ns in product(range(9),repeat=3):
            actual=F(0)
            for v,p in low.items():
                union=set()
                for i in v:
                    for t in tops[i][:ns[i]]:union.update(points[t])
                actual+=p*F(len(union)**2,q**4)
            est=sum(F(n*n,4*q*q*r[i])*(H-4*sum(F(gcd(r[i],z),z)
                  for j,z in enumerate(r) if j!=i and ns[j])) for i,n in enumerate(ns) if n)
            assert actual>=est
            total+=1;positive+=int(est>0)
    print('Haar states',len(states),'low patterns',len(local),'conditional tests',len(alphas),
          'min alpha',minimum,'late amplification',H,'panels',total,'strictly positive',positive,'PASS')
if __name__=='__main__':
    tests();short();panel()
