# Replay here: python3 -I -B -S code/lowexception_rebate.py
# Compare signed aggregate sieve rows with an independent exact-cycle tiny recurrence.
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_smooth import read,prime
R=Path("code/receipts")
U=32
S=1<<56
A=1<<100
BATCH=((17,23),(29,61),(67,97))
def parse(path):
    it=iter(path.read_text().splitlines())
    t,*v=next(it).split()
    a,b,u,e,l,h,s,n,q=map(int,v)
    assert t=="setup" and s==S
    rows={}
    for line in it:
        z,x,*f=line.split()
        w=int(x)
        assert z=="rebate" and len(f)==h-l+1 and w not in rows
        rows[w]=list(map(int,f))
    return (a,b,u,e,l,h,n,q),rows
def terms(a,b):
    toy=a==11
    ps=[n for n in range(11 if toy else 17,b+1) if prime(n)]
    T=[]
    for p in ps:
        if p<a:continue
        T.append((1,p));T.append((-1,3*p))
        for q in ([5,7] if toy else [5,7,11,13]):
            T.append((-1,q*p));T.append((1,3*q*p))
        for q in ps:
            if q<p:T.append((-1,p*q))
    return T
def bits(n):
    return (n**8).bit_length() if n>1 else 0
def simple(M,up):
    W=(1,251,257,263)
    N=21*8+1
    T=[[0]*M for _ in range(N+1)]
    T[0][(M-1)//2]=A
    Y={w:[0]*11 for w in W}
    for p in range(3,44,2):
        if not prime(p) or M%p==0:continue
        # For the unit classes use the exact positive geometric cycle.
        b=1;t=p%M
        while t!=1:t=(t*p)%M;b+=1
        V=[[0]*M for _ in range(N+1)]
        den=p**b-1
        jump=[i*p%M for i in range(M)]
        for i in range(M):
            if gcd(i,M)!=1:continue
            x=0;j=i
            for _ in range(b):
                j=jump[j];x=p*x+T[0][j]
            V[0][i]=(x+(den-1 if up else 0))//den
        r=bits(p)
        for n in range(1,N+1):
            d=max(0,n-r)
            v=[(x+y+(p-1 if up else 0))//p for x,y in zip(T[d],V[d])]
            V[n]=[v[j] for j in jump]
        if p>31:
            for w in W:
                for i in range(11):Y[w][i]+=V[max(0,8*(11+i)+1-bits(w))][w%M]
        for n in range(N+1):
            if p<=31:T[n]=[x+(4*y+(2 if up else 0))//3 for x,y in zip(T[n],V[n])]
            else:T[n]=[x+2*y for x,y in zip(T[n],V[n])]
    return Y
def verify():
    conf,values=parse(R/"lowexception_rebate_test.txt")
    T=terms(11,17)
    assert conf==(11,17,8,43,12,22,len(T),sum(p for s,p in T))
    assert sorted(values)==[1,251,257,263]
    upper={w:[0]*11 for w in values}
    for s,p in T:
        # To upper-bound the signed expression round all added terms up
        # and all subtracted terms down.
        x=simple(p,s>0)
        for w in values:
            for i,y in enumerate(x[w]):upper[w][i]+=s*y
    delta=[y-x*(A//S) for w in upper for y,x in zip(upper[w],values[w])]
    assert min(delta)>=0 and max(delta)<A>>32
    print("test",len(T),len(delta),A,max(delta))
    n=0
    for x3 in (0,1):
        for r in range(5):
            for t in range(20):
                actual=int(not x3 and not r and t)
                lo=(1-x3)*(1-r)*t-t*(t-1)//2
                assert lo<=int(bool(actual))
                n+=1
    print("logic",n)
def inputs():
    (r,u,e,l,h,s),values=read(R/"lowexception_smooth_full.txt")
    assert (r,u,e,l,h,s)==(15015,U,241,47,95,S)
    rows={w:v for (t,w),v in values.items() if t=="rough"}
    total={w:[0]*49 for w in rows}
    hi={w:list(v) for w,v in rows.items()}
    report=[]
    for a,b in BATCH:
        conf,v=parse(R/("lowexception_rebate_%02d_%02d.txt"%(a,b)))
        t=terms(a,b)
        assert conf==(a,b,U,e,l,h,len(t),sum(p for s,p in t)) and v.keys()==rows.keys()
        updated=0
        for w in rows:
            for j,x in enumerate(v[w]):
                total[w][j]+=x
                if rows[w][j]-total[w][j]<hi[w][j]:
                    hi[w][j]=rows[w][j]-total[w][j]
                    updated+=1
                assert hi[w][j]>=0
        if a==17:
            owner=max(0,total[1][0])
        report.append((a,b,len(t),sum(p for s,p in t),updated,hi[1][0],hi[1][6],hi[1][10]))
    for w in rows:
        for i in range(1,49):
            hi[w][i]=min(hi[w][i],hi[w][i-1])
    return rows,hi,owner,report
def show():
    rows,hi,owner,rep=inputs()
    for r in rep:print("result",*r)
    print("owner",owner)
    for k in [1,251,257,503,997]:
        print("changed",k,*hi[k])
if __name__=="__main__":
    assert __debug__
    verify()
    if len(sys.argv)==1:show()
