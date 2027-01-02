# Replay here: python3 -I -B -S code/lowexception_axis.py
"""Check all reported supports. Full coverage additionally replays lowexception_axis.cpp."""
from math import gcd, prod, lcm
from pathlib import Path
P=[a for a in range(3,242,2) if all(a%i for i in range(3,a,2))]
K=96
def largest(t):
    y=1
    while y*t<1<<K:
        y*=t
    return y
L=prod(map(largest,P))
limit=1<<41
def smooth(h):
    for t in P:
        while h%t==0:h//=t
    return h==1
def signs(u,x):
    return [s for s in (1,-1) if not (u%x==0 and s==(1 if x==3 else -1))]
def support_check(u,x,s):
    # Independent form with recursive removal of all proper components.
    row={}
    for d in range(1,u+1,2):
        if u%d:continue
        z=x**d-s
        for t,e in row.items():
            if d%t==0:z,r=divmod(z,e);assert r==0
        row[d]=z
    m=row[u]
    return gcd(m,pow(25 if x==3 else 9,L,m)-1)
def remove(w,d):
    while w%d==0:w//=d
    return w
def narrow(w,u):
    v=w
    for t in [2]+P:
        v=remove(v,t)
    for i in range(1,65537):
        if v<=limit:return v
        j=2*i*u+1
        assert j<limit
        v=remove(v,j)
    return v
def split(w,z,b,pr):
    if w<=limit:return []
    if not pr:return [(w,z)]
    t=pr[-1]
    if z%t:return split(w,z,b,pr[:-1])
    a=gcd(w,pow(b,z//t,w)-1)
    c=w//a
    while gcd(a,c)>1:c//=gcd(a,c)
    return split(a,z//t,b,pr)+split(c,z,b,pr[:-1])
def classify(u,x,s,w,v):
    # It suffices to discard every admissible divisor not already in a low table.
    D=lcm(u,v)
    divlimit=w//max(2*D+1,limit+1)
    assert divlimit<1<<23
    states=set()
    for i in range(1,divlimit+1,2):
        if w%i:continue
        p=w//i
        if p%4!=3 or (p-1)%(2*D) or p>2**256:continue
        M=(p-1)//2
        if max((t for t in P if D%t==0),default=1)<37:continue
        if M<=1<<46 and smooth(M):states.add("low")
        else:states.add("unresolved")
    return "+".join(sorted(states)) if states else "outside"
def replay(path):
    lines=iter(path.read_text().splitlines())
    _,k,lo,hi,_,bits=next(lines).split()
    lo,hi=int(lo),int(hi)
    assert int(k)==K and int(bits)==L.bit_length()
    hits={}
    for row in lines:
        t,*a=row.split()
        if t=='end':
            count,nrow,run,nz,extra,peak,width,nbits=map(int,a)
            break
        assert t=='pass'
        u,x,s,w=map(int,a)
        assert lo<=u<hi and smooth(u) and x in (3,5) and s in signs(u,x)
        assert w>limit and (u,x,s) not in hits and pow(x,u,w)==s%w and pow(25 if x==3 else 9,L,w)==1
        hits[u,x,s]=w
    assert next(lines,None) is None and len(hits)==extra
    us=[u for u in range(lo,hi,2) if smooth(u)]
    assert len(us)==count and nrow==sum(len(signs(u,x)) for u in us for x in (3,5))
    assert max((w.bit_length() for w in hits.values()),default=peak)==peak
    exact=0
    for u in us:
        if u>101:break
        for x in (3,5):
            for s in signs(u,x):
                w=support_check(u,x,s)
                assert (hits.get((u,x,s))==(w if w>limit else None))
                exact+=1
    fallback=left=0
    for (u,x,s),w in hits.items():
        v=narrow(w,u)
        if v>limit:
            fallback+=1
            for r,h in split(v,L,25 if x==3 else 9,P):
                state=classify(u,x,s,r,h)
                print("support",u,x,s,r,h,state)
                if "unresolved" in state:left+=1
    print("batch",lo,hi,count,nrow,run,nz,extra,peak,width,nbits,"sample",exact,"split",fallback,"left",left)
    assert not left
    return lo,hi,nbits
first=1;total=0
for name in sorted(Path("code/receipts").glob("lowexception_axis_[0-9]*.txt")):
    lo,hi,n=replay(name)
    assert lo==first
    first=hi;total+=n
print("axis",first-1,K,total,total//41)
