from fractions import Fraction as F
from math import gcd, isqrt, prod
from collections import Counter

X,Z,M = 2**120,2**72,432*343
q,w,x,y = 4304109499,4322983723,4315119463,4326129427
Q = q*w
s,t = 3**33+5**41,3**41+5**33
h = t-s
n = 1428056216230616132961699010649753788
a,D = n%M,X//(Q*y)
assert X<n<=2*X and a%432==220
assert (n-s)%(x*y)==(n-t)%Q==0
assert all(z%7!=0 or z%49==0 and z%343!=0 for z in (n-s,n-t))

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def V(T,p):
    tab={1:F(1)}
    for v in range(11,T+1,4):
        if v!=p and prime(v) and h%v:
            tab.update({m*v:g*F(2,v-2) for m,g in tab.items() if m*v<=T})
    return sum(tab.values())
def branch(z,p):
    core=sorted((q,w,z,y))
    K=Q*z*y
    assert len(set(core))==4
    assert all(prime(v) and v%4==3 and v**5>X for v in core)
    assert prime(p) and p%4==3 and p>7 and gcd(K*p,h*M)==1
    assert prod(core[1:])<=2**128<K and min(core)*K>Z**2
    cap=min(Z//max(Q,z*y),Z//(min(Q,z*y)*p))
    assert cap>=1
    c=crt(crt((a-s)%M,M,0,z*y*p),M*z*y*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M),M)
    high=F(h*pow(M*z*y*p,-1,Q),Q)
    phase=F(c,M*K*p)
    assert (phase-low-high).denominator==1
    hit=(2*X-s-c)//(M*K*p)-(X-s-c)//(M*K*p)
    return V(cap,p),phase,low,hit

freq=[17+M*i for i in range(2048)]
assert max(freq)<min(q,w,y) and 2*max(freq)*y<Q
assert len({j*pow(y,-1,Q)%Q for j in freq})==len(freq)

for name,z,p,p2 in (("shared-x",x,19,23),
                     ("near",4392520711,227,223),
                     ("nonunit-far",4419120683,139,163)):
    c,ph,low,hit=branch(x,p)
    cp,php,lowp,hitp=branch(z,p2)
    m,mp=x*p,z*p2
    d=mp-m
    G=gcd(d,Q)
    assert 0<abs(d)<Q
    if name=="near": assert 0<abs(d)<D and G==1 and x!=z
    if name=="nonunit-far": assert abs(d)>D and G==q
    counts=Counter()
    for step,sgn in ((1,1),(p,-1),(p2,-1),(p*p2,1)):
        aa=h*step*(pow(m,-1,Q)-pow(mp,-1,Q))*pow(y,-1,Q)%Q
        if aa>Q//2: aa-=Q
        assert gcd(aa,Q)==G and aa
        F0=(aa//G)*y*m*mp-h*step*(d//G)
        assert F0 and F0%(Q//G)==0
        js=[j for j in freq if j%step==0]
        for j in js: counts[j]+=sgn
        if len(js)>1:
            assert js[1]-js[0]==M*step
            assert ((js[1]-js[0])*(ph-php)-F(aa,Q)).denominator==1
    assert all(counts[j]==int(j%p!=0 and j%p2!=0) for j in freq)
    print(name,d,G,str(c),str(cp),hit,hitp,sum(counts.values()),
          str((17*(low-lowp))%1))
print("D",D)
