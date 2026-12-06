"""Integer-interval certificate for the finite part of alpha=0.6 prime kernels.
The infinite part uses BMOR Corollary1.7, beta=.51 for x>=10^6.
"""
from math import isqrt
from bisect import bisect_left
from time import monotonic
Q=1<<160
NTERMS=60
Z=1000000

def ceildiv(a,b):return (a+b-1)//b
def normlog(n,k):
    # log(n/2^k)=2*atanh((n-2^k)/(n+2^k)); 1<=n/2^k<=2.
    d=n+(1<<k);v=n-(1<<k)
    lo=Q*v//d;hi=ceildiv(Q*v,d)
    zl=lo*lo//Q;zh=ceildiv(hi*hi,Q)
    pl,ph=lo,hi;sl=sh=0
    for r in range(NTERMS):
        sl+=2*pl//(2*r+1);sh+=ceildiv(2*ph,2*r+1)
        pl=pl*zl//Q;ph=ceildiv(ph*zh,Q)
    # Uniform true tail <= 9/(4*(2N+1)*3^(2N+1)) < 1/Q.
    assert 9*Q<4*(2*NTERMS+1)*3**(2*NTERMS+1)
    return sl,sh+1
L2=normlog(2,0)
def logbounds(n):
    k=n.bit_length()-1;a,b=normlog(n,k)
    return a+k*L2[0],b+k*L2[1]
start=monotonic()
s=bytearray(b'\1')*(2*Z+1);s[:2]=b'\0\0'
for p in range(2,isqrt(2*Z)+1):
    if s[p]:s[p*p:2*Z+1:p]=b'\0'*len(range(p*p,2*Z+1,p))
P=[p for p in range(7,2*Z+1,4) if s[p]]
F=[];GL=[];GU=[];LOG=[];fl=fu=0
for p in P:
    ll,lu=logbounds(p)
    LOG.append((ll,lu))
    fl+=Q*Q//(p*lu);fu+=ceildiv(Q*Q,p*ll)
    F.append((fl,fu))
    GL.append(fl+6*Q*Q//(10*lu))
    GU.append(fu+ceildiv(6*Q*Q,10*ll))
ll,lu=logbounds(Z);iz=bisect_left(P,Z)
l2zl,_=logbounds(2*Z)
gz=F[iz-1][1]+ceildiv(51*Q*Q,100*ll)+ceildiv(9*Q*Q,100*l2zl)
SU=[gz]*(len(P)+1)
for i in range(len(P)-1,-1,-1):SU[i]=max(SU[i+1],GU[i])
margin=Q;at=None
for i,p in enumerate(P[:iz]):
    i2=bisect_left(P,2*p)
    boundary=F[i2-1][1]+ceildiv(6*Q*Q,10*(LOG[i][0]+L2[0]))
    delta=GL[i]-max(SU[i2],boundary)
    assert delta>0,(p,delta)
    if delta<margin:margin,at=delta,p
print('PASS: every allowed prime7<=p<10^6, all finiteY>=2p up to2*10^6, and tail interface')
print('p_count',len(P),'min_margin_scaled',margin,'denominator',Q,'at',at,'seconds',monotonic()-start)

seed_upper=sum(ceildiv((i+1)*Q,p*p)+ceildiv((i+1)*Q*Q,p*p*LOG[i][0]) for i,p in enumerate(P[:iz]))
ll,_=logbounds(Z)
tail_upper=ceildiv(51*Q*Q*(2*ll+5*Q)*(ll+Q),400*ll**3)
assert 40*(seed_upper+tail_upper)<7*Q
print("SEED finite_upper_scaled",seed_upper,"tail_upper_scaled",tail_upper,"Q",Q,"total",(seed_upper+tail_upper)/Q,"S_bound",25*(seed_upper+tail_upper)/(7*Q))
