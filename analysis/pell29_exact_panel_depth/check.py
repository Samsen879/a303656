from fractions import Fraction as Q
from math import gcd,isqrt,lcm,prod

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,q):
    y,w=a
    x,z=b
    return (y*x+29*w*z)%q,(y*z+w*x)%q

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def factors(w):
    return 1+90*w*w,13+450*w*w

def at(k,q,i):
    return factors(pell(R+M*k,q)[1])[i]%q

# (prime, tame index period, (index residue, factor number from 0))
panel=(
 (3019,151,((31,1),(103,1))),
 (4799,5,((2,1),)),
 (12211,71,((14,0),)),
 (14519,11,((7,1),(8,1))),
 (15971,121,((26,0),(77,0))),
 (19207,291,((0,0),(159,0))),
 (21143,881,((9,1),(90,1))),
 (40151,239,((10,1),(41,1))),
 (54011,491,((20,0),(414,0))),
 (326983,5839,((793,1),(1159,1))),
)
for i,(p,t,expected) in enumerate(panel):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert 0<t<p
    for q,u,_ in panel[:i]:
        assert gcd(p*t,q*u)==(11 if (p,q)==(15971,14519) else 1)
    a,g=pell(R,p),pell(M,p)
    assert pell(M*t,p)==(1,0)
    assert all(t%d or pell(M*d,p)!=(1,0) for d in range(1,t))
    X,Z=pell(M*t,p*p)
    assert X==1 and Z%p==0 and Z
    roots=[]
    for k in range(t):
        y,w=a
        for r,v in enumerate(factors(w)):
            if v%p==0:
                assert (180 if r==0 else 900)*y*w*(Z//p)%p
                roots.append((k,r))
        a=mul(a,g,p)
    assert tuple(roots)==expected
assert {7,8}.isdisjoint({26%11,77%11})

def veto(full):
    v={p:Q(len(rs),t)*(Q(p,p+1) if full else Q(p-1,p))
       for p,t,rs in panel}
    pair=(14519,15971)
    return 1-(1-sum(v[p] for p in pair))*prod(
        1-w for p,w in v.items() if p not in pair)

gain=veto(True)-veto(False)
assert Q(830,10**11)<gain<Q(831,10**11)

p=4799
assert at(2+5*526,p**3,1)==4640*p*p
j=(526-p*4640*pow(2669,-1,p))%(p*p)
assert j==17094564
T=5*p**3
Z=lcm(*(t for q,t,_ in panel if q!=p))
r=2+5*j
k=r+T*((1-r)*pow(T,-1,Z)%Z)
assert k==2892860903774931255358674862447
assert at(k,p**4,1)==3544*p**3 and at(k,p,0)==1918
for q,t,_ in panel:
    if q!=p:
        assert k%t==1 and all(at(k,q,i) for i in (0,1))

q=4259**2
assert pell(M,q)==(1,0)
w=pell(R+M*k,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
print(k, float(veto(False)), float(veto(True)), float(gain))

# Independent finite certificate receipts; no exhaustive scan needed here.
receipts=[[36,1950139,0,1091099],[39,70783,1,37921],[46,25447,0,20684],[48,6482891,0,2628354],[49,4110983,1,1529054],[53,49747,1,48462],[54,87811,0,45299],[55,19087,0,1367],[56,11047,0,7641],[58,182431,1,59055],[59,39451,1,16230],[61,1278287,0,93003],[64,279571,0,147715],[65,3967,0,1720],[68,15767,0,13558],[70,260807,0,46486],[80,6379,1,912],[81,12391,1,6487],[83,2719,1,1344],[86,119627,1,106203],[91,76963,1,55786],[99,6011,0,5746],[101,6379,1,5430],[104,5950579,0,3634397],[110,5659183,0,1936274],[113,4212731,0,2878214],[114,70139,0,50176],[116,15139,0,4249],[120,8287,1,4622],[121,6011,0,3984],[123,151243,1,16452],[124,2111,1,1487],[125,1579,0,960]]
base={k for k in range(128) if any(any(at(k,p*p,i)%p==0 and at(k,p*p,i)!=0 for i in (0,1)) for p,_,_ in panel)}
assert len(base)==52
seen=set()
for k,p,i,a in receipts:
    assert 0<=k<128 and k not in seen|base
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert at(k,p*p,i)==a*p and 0<a<p and at(k,p,1-i)
    seen.add(k)
assert len(base|seen)==85
assert len((base|seen)&set(range(32)))==18
assert sum(p>2000000 for _,p,_,_ in receipts)==5
print("finite distinct exact valuations:",len(base),len(seen),len(base|seen))
