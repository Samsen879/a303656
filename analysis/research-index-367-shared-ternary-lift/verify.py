#!/usr/bin/env python3
"""A bounded signed native witness for a shared 3-adic lift."""
from fractions import Fraction as F
from hashlib import sha1
from math import gcd, lcm, prod
from pathlib import Path
import json
import sys

R = 11
OUTER = (16,5,7,11,13,17)
S = prod(OUTER)
Q = 9*19*S
L = 27*19*S


def count_norm(m):
    count=[0]*m
    for x in range(m):
        for y in range(m):
            count[(x*x+y*y)%m]+=1
    assert sum(count)==m*m
    return count


def eventual_order(a,m):
    seen={}
    z=1%m
    while z not in seen:
        seen[z]=len(seen)
        z=z*a%m
    return len(seen)-seen[z]


def schedule():
    lo=sum(F(1,j*2**j) for j in range(1,9))
    hi=lo+F(1,9*2**8)
    assert F(2,3)<lo<hi<F(7,10)
    # -1<log(log 2)<0, since log 2>2/3 and exp(1)>2.
    for s,T in ((500,18),(550,19),(1100,27)):
        assert T*T < F(2*s,3)-1 and F(7*s,10)<(T+1)**2
    for T in range(9,19):
        q=lcm(*range(1,T+1))
        assert gcd(q,216)==72 and lcm(q,216)==3*q
        # All outer prime powers and eventual local orders already divide this list.
        assert (9*S)%q==0
        b=eventual_order(5,q)
        assert b%6==0 and b%9!=0 and eventual_order(5,3*q)==3*b
        assert eventual_order(3,q)==eventual_order(3,3*q)
    assert Q==lcm(*range(1,20))==232792560
    assert L==lcm(216,Q)==698377680
    assert lcm(*range(1,28))%216==0
    assert eventual_order(3,S)==eventual_order(5,S)==240
    assert eventual_order(5,19)==9 and eventual_order(3,19)==18
    assert lcm(eventual_order(5,S),eventual_order(5,9))==240
    assert lcm(eventual_order(5,S),eventual_order(5,27))==720
    assert eventual_order(3,Q)==eventual_order(5,Q)==720
    assert eventual_order(3,L)==eventual_order(5,L)==720


def signed_witness():
    v9,v27=(count_norm(p) for p in (9,27))
    differences=[F(v27[(R-pow(5,d,27))%27],27)-F(v9[(R-pow(5,d,9))%9],9)
                 for d in range(18)]
    assert dict((d,c) for d,c in enumerate(differences) if c)=={
        5:F(1,3),11:F(1,3),17:F(-2,3)}
    assert all(sum(F(v27[x+9*i],27) for i in range(3))/3==F(v9[x],9)
               for x in range(9))
    assert count_norm(19)==[1]+[20]*18

    tables=[count_norm(p) for p in OUTER]
    # Exponents >=4 are already eventual at all of the prime powers.
    us=[(tuple(pow(3,c,p) for p in OUTER),tuple(pow(3,c+240*i,19) for i in range(3)))
        for c in range(4,244)]
    ds=[(tuple(pow(5,d,p) for p in OUTER),tuple(pow(5,d+240*i,19) for i in range(3)),
         tuple(int(3*differences[(d+240*i)%18]) for i in range(3)))
        for d in range(4,244) if d%6==5]
    assert len(us)*len(ds)==9600
    signed=[0]*19
    for a,lifts_a in us:
        for b,lifts_b,eta in ds:
            assert sum(eta)==0
            w=prod(table[(R-x-y)%p] for table,p,x,y in zip(tables,OUTER,a,b))
            for u in lifts_a:
                for v,e in zip(lifts_b,eta):
                    signed[(u+v)%19]+=w*e
    assert sum(signed)==0
    delta=tuple(F(-n,3*S*720**2) for n in signed)
    assert delta[1]==F(512203,55135080) and delta[3]==-F(66719,13783770)
    squares=sum(x*x for x in delta)
    assert squares==F(6700482521,12990927549600)
    assert squares/(L//216)==F(6700482521,42002656681193208000)
    print("Q=232792560, L=698377680, slice 11, 9600 outer exponent pairs")
    print("native corrections, target 19 residues 1 and 3:",delta[1],delta[3])
    print("selected-fibre signed sum, square sum, full Haar slice lower bound:",sum(delta),squares,squares/(L//216))

    z=pow(2,1<<550,L)
    assert z==634954336 and L//216==3233230
    b=(2*z-R)//216-(z-R)//216
    assert b==2939603
    k=L//19
    residues=tuple(R+k*((s-R)*pow(k,-1,19)%19) for s in range(19))
    extra=tuple((2*z-t)//L-(z-t)//L for t in residues)
    assert all(t%216==R and t%k==R for t in residues)
    assert all(i in (0,1) for i in extra)
    assert residues[1]==257297051 and residues[3]==624864251
    assert (extra[1],extra[3])==(1,0)
    d1=sum(x*a for x,a in zip(delta,extra))
    d2=sum(x*x*a for x,a in zip(delta,extra))
    assert d1==F(109817,13783770)
    assert d2==F(733485554437,1519938523303200)
    # In symbolic X=L*A+z the complete physical slice has N=3233230*A+b.
    print("X mod L, slice denominator remainder:",z,b)
    print("finite numerator corrections after full turns, signed and squared:",d1,d2)
    # Exact included upper / excluded lower atoms in the same native CRT address.
    t=residues[1]
    x=F(t,2)
    assert x<t<=2*x and (2*x-t)//L-(x-t)//L==1
    x=F(t)
    assert not (x<t<=2*x) and (2*x-t)//L-(x-t)//L==0
    print("same literal address: upper atom included, lower atom excluded")


if __name__=="__main__":
    if len(sys.argv)>1:
        meta=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for p,f in zip(meta["pins"],sys.argv[1:],strict=True):
            s=Path(f).read_bytes()
            assert sha1(b"blob "+str(len(s)).encode()+b"\0"+s).hexdigest()==p["blob"]
    schedule()
    signed_witness()
