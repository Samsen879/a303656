"""Here: python3 -I -B -S code/bycount.py 30
Upper polynomial masses with a separate degree for each group of primes.
"""
import sys
from pathlib import Path
from collections import Counter
from math import ceil,comb,prod
from functools import lru_cache
from fractions import Fraction as F
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervalmass import S,top,fk,shift,pw
from slackstep import recursion,indices,G
from charged import exp2
from hashlib import sha256
R=32
C=20*R
# Kronecker substitution cells, 256 bits, 2^120 scale.
def pack(a):
    return int.from_bytes(b''.join(x.to_bytes(32,'little') for x in a),'little')
def unpack(x,n):
    b=(x&((1<<(n*256))-1)).to_bytes(32*n,'little')
    return [int.from_bytes(b[i:i+32],'little') for i in range(0,len(b),32)]
def conv(a,b,n,den=1):
    assert sum(a)*sum(b)<1<<256
    if not a or not b:return []
    return [top(t,S*den) for t in unpack(pack(a)*pack(b),min(n,len(a)+len(b)-1))]
@lru_cache(1)
def small():
    return fk.primes_upto(1<<20)[1:]
@lru_cache(1)
def first():
    # each term is theta(a,3|d) at its aggregate lower length
    p=small()[:10]
    assert p[-1]==31
    d={}
    for m in range(1024):
        v=[q for k,q in enumerate(p) if m>>k&1]
        k=(prod(v)**R).bit_length()-1
        y=d.setdefault((len(v),m&1),Counter())
        y[k]+=top(S,prod(z-1 for z in v))
    r={}
    for key,c in d.items():
        r[key]=min(c),[c[k] for k in range(min(c),max(c)+1)]
    return r
@lru_cache(1)
def finite():
    v=Counter()
    for p in small()[10:]:
        assert p>31
        v[(p**R).bit_length()-1]+=top(S,p-1)
    return v
@lru_cache(1)
def positions(B):
    assert 18<=B<=48
    v=Counter({k:t for k,t in finite().items() if k<R*B})
    if B>20:
        g=1<<20
        for i in range(C-3,R*B+1):v[i-1]+=top(g*S,(g-1)*(i-1))
    m=min(v)
    return m,[v[i] for i in range(m,max(v)+1)]
@lru_cache(1)
def series(B,t=124):
    a,w=positions(B)
    r=[(0,[S])]
    for b in range(1,t*R//a+1):
        r.append((a*b,conv(r[-1][1],w,t*R+1-a*b,b)))
    return r
@lru_cache(400)
def data(B,a,b,c):
    v=first().get((a,c))
    if v is None or b>=len(series(B)):return 0,[]
    x,m=v;y,n=series(B)[b]
    if x+y>124*R:return 0,[]
    return x+y,conv(m,n,124*R+1-x-y)
@lru_cache(1)
def limits():
    p=small()[:100]
    P=small()[:10]
    def k(n):return (n**G).bit_length()-1
    L=[k(prod(P[:i])) for i in range(11)]
    U=[k(prod(P[10-i:]))+int(i!=0) for i in range(11)]
    A=[k(prod(p[10:10+i])) for i in range(65)]
    assert A[-1]>390*G
    return L,U,A
def counts(H1):
    assert H1<=390*G
    L,U,A=limits()
    return [(m,n) for m in range(11) for n in range(65) if L[m]+A[n]<=H1]
def price_cap(B,a,b):
    _,U,_=limits()
    return U[a]+b*B*G
def support(B,t):
    L,_,A=limits()
    return [(a,b) for a in range(11) for b in range(24) if L[a]+A[b]<=t*G]
def maxmean(B,H1,m,n,a,b):
    # Upper bound for mean selected log length (in 1/G bits), reduced as a fraction.
    assert 0<=a<=m and 0<=b<=n
    L,U,A=limits()
    x=min(U[m],H1-A[n]);y=min(n*B*G,H1-L[m])
    assert x>=L[m] and y>=A[n]
    if x+y>H1:
        if a*n>=b*m:y=H1-x
        else:x=H1-y
    d=max(m,1);e=max(n,1)
    return a*x*e+b*y*d,d*e
def money(j,l,B):
    assert 224<=j<384 and 0<l<l+30<=j*20-1815
    h=l+30
    u0,r=divmod(exp2(j)-3*h,G)
    assert 36<=u0<=116
    H,E,u=indices(j,j*G-h,u0,1)
    assert u==u0
    return u0,r,H,E
@lru_cache(32)
def paytable(B,u,r,H,E):
    # phi(d)*Z_d at upper lengths 0..(u+8)*R, signed, unsigned
    free,sig=recursion(B,H,E)
    p=[[],[]]
    for k in range((u+8)*R+1):
        i=k//R-u
        z=top((3150+27*max(0,top(k,R)-u))*ratio(k%R,r),1000)
        z=(z<<i) if i>=0 else top(z,1<<(-i))
        n=u-top(k,R)
        for a,(m,w) in enumerate(((19,sig),(38,free))):
            x=top(m*S,40)+z
            if n>=0:x=min(x,w[n])
            assert not p[a] or x>=p[a][-1]
            p[a].append(x)
    return p
@lru_cache(None)
def ratio(a,r):
    # R=32, G=120. Fractional part of true slack.
    return ceil(S*pw(a,R)*pw(-r,G))
def fees(B,u,r,H,E,a,b,table=paytable):
    # upper bound as a function of total lower length
    P=table(B,u,r,H,E)
    h=(u+8)*R
    cap=min(h,top(price_cap(B,a,b)*R,G))
    q=[]
    for c in range(2):
        start,v=data(B,a,b,c)
        if not v:continue
        stop=min(start+len(v),cap+1)
        for k in range(start,stop):
            # All selected small primes taken together use one extra grid step.
            w=min(cap,k+int(a>0)+b+4*min(b,k//(C-4)))
            tv=v[k-start]
            if tv:
                q.append((k,tv*P[c][w],tv*P[1][w]))
    return q
def costs(B,u,r,H,E,a,b,ts,table=paytable):
    # t=0 is a constant, others are (t-log_2 d)_+
    g,h=0,0
    x,y=Counter(),Counter()
    for k,i,j in fees(B,u,r,H,E,a,b,table):
        z=k//R
        x[z,0]+=i;x[z,1]+=i*k
        y[z,0]+=j;y[z,1]+=j*k
    for v in ts:
        if not v:
            assert price_cap(B,a,b)<=(u+8)*G
            yield sum(x[k,0] for k in range(u+9)),sum(y[k,0] for k in range(u+9))
        else:
            assert 0<v<=u+8
            yield tuple(top(sum(v*R*w[k,0]-w[k,1] for k in range(v)),R) for w in (x,y))
def check(B):
    j=236;l=G*(6 if B<=26 else 7 if B<=36 else 9)
    u,r,H,E=money(j,l,B)
    records=[]
    print('J l B u r H E',j,l,B,u,r,H,E)
    print('counts',len(counts(j*G-l)),'shapes',len(support(B,u+8)))
    print('positions',positions(B)[0],len(positions(B)[1]),'orders',len(series(B)))
    for a,b in [(0,0),(0,2),(1,2),(0,3),(1,3),(2,3),(0,4),(1,4),(2,4),(0,5),(1,5),(3,5)]:
        t=[u+z for z in (0,2,3,4,6)]
        w=list(costs(B,u,r,H,E,a,b,t))
        print(a,b,'x1e8',*(top(p*10**8,S*S) for p,q in w),flush=True)
        records+=w
    print('table',sha256(repr(records).encode()).hexdigest())
if __name__=='__main__':
    for s in sys.argv[1:]:check(int(s))
