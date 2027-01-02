"""Here: python3 -I -B -S code/polarprobe.py (compile code/polarprobe.cpp as in header)"""
from math import isqrt
from itertools import product
from collections import defaultdict
from random import Random
import subprocess

def ceilroot(x):return isqrt(x)+(isqrt(x)**2!=x)
def ceil(a,b):return (a+b-1)//b

def value(V,terms,min_t):
    # Enumerate all endpoints and all stationary points on all closed intervals.
    cuts=sorted({t for t,w in terms if t>min_t and w>0}|{min_t})
    cand=[]
    for t in cuts:
        if t:
            val=t*t+V+sum((k-t)*w for k,w in terms if k>t)
            cand.append(ceil(val,2*t))
    for i,lo in enumerate(cuts):
        N=V+sum(T*w for T,w in terms if T>lo)
        W=sum(w for T,w in terms if T>lo)
        if N>=lo*lo and (i+1==len(cuts) or N<=cuts[i+1]**2):
            cand.append((ceilroot(4*N)-W+1)//2)
    return min(cand)

def estimate(q,items,single=None):
    groups=defaultdict(lambda:[0,0,0,0])
    R=T=0
    for b,a,r,e in items:
        R+=r;x=max(0,a-r)
        k=min(x,r);s=max(0,x.bit_length()-15);k=k//(1<<s)*(1<<s)
        h=groups[b]
        h[0]+=x;h[1]+=x-k;h[2]+=max(0,x-3*k)
        if e:T+=x*x
        else:h[3]+=x
    top=sorted(groups.values(),reverse=True)
    L=ceilroot(sum(x*x for x,y,z,h in top))
    P=R+L
    if L and L<1<<60:
        first=value(sum(y*y for x,y,z,h in top),[(2*x,2*(x-y)) for x,y,z,h in top],0)
        second=value(sum(z*z for x,y,z,h in top),
                     [(4*y,y-z) for x,y,z,h in top]+[(2*x+y-z,2*x-3*y+z) for x,y,z,h in top],
                     4*top[16][0] if len(top)>16 else 0)
        assert first<=L
        P=R+min(first,second)
    if q>=1<<30 or P>=1<<63:return L,P,P,P
    H=ceilroot(sum(h*h for x,y,z,h in top))
    C=sum(h*(2*x-h) for x,y,z,h in top)
    B=max(max(P-R-H,0)**2,(P-R)**2-C)
    cut=max(0,(2*q-1)*(B-T)//(q*q),(3*q-1)*B//(q*(q+1))-T)
    d=ceilroot(P*P-cut)
    plain=sum(x for x,y,z,h in top)
    if single is None:single=sum(r//(1+b%17) for b,a,r,e in items)
    if not L or R+plain>=1<<63:return L,P,d,d
    largest=top[0][0]
    cross=min(R*L,R*largest+single*(plain-largest))
    g=sum((x-h)**2 for x,y,z,h in top)
    loss=max(0,(2*q-1)*(g-T)//(q*q),(3*q-1)*g//(q*(q+1))-T)
    z=R*R+sum(x*x for x,y,z,h in top)+2*cross-loss
    return L,P,d,min(d,ceilroot(z))

def sample():
    rng=Random(230012)
    for q,t,a,r in product((3,5,7,37),(0,1),(1,5,32767,32768,65535,65536,1<<50),(0,3,16381,1<<29)):
        yield q,[(j%6,a+j,r+j*j,t) for j in range(9)]
    for i in range(2000):
        q=[3,5,31,37,97,997,49999,2147483647][i%8]
        m=rng.randrange(1,64);u=rng.randrange(4,53)
        yield q,[(rng.randrange(m),rng.randrange(1<<u),rng.randrange(1<<(u-i%5)),rng.randrange(2))
                   for _ in range(rng.randrange(1,145))]
    for h in range(56,61):
        yield 41,[(b,1<<h,(1<<53)+b,1) for b in range(11)]
    for m in range(1,90):
        yield 37,[(i,139251,69625,int(i%3>0)) for i in range(m)]

if __name__=='__main__':
    cases=list(sample())
    text=''.join(f'{q} {len(rows)}\n'+''.join('%s %s %s %s\n'%r for r in rows) for q,rows in cases)
    out=subprocess.run(['.work/polarprobe'],input=text,capture_output=True,check=True,text=True)
    a=b=c=0
    for s,(q,rows) in zip(out.stdout.splitlines(),cases,strict=True):
        ref=estimate(q,rows)
        assert tuple(map(int,s.split()))==ref,(q,s,ref,rows)
        a+=ref[1]<sum(r[2] for r in rows)+ref[0]
        b+=ref[2]<ref[1]
        c+=ref[3]<ref[2]
    print('cases, items, strictly cheaper chord, discount and ray',len(cases),sum(len(x) for q,x in cases),a,b,c)
