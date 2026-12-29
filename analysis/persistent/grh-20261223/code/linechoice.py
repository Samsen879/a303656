"""Here: python3 -I -B -S code/linechoice.py 31 | cmp - code/receipts/linechoice31.txt"""
from collections import defaultdict,Counter
from fractions import Fraction as R
from math import gcd,lcm,prod,isqrt
from hashlib import sha256
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unioncap import root,fk,gamma16,inflate,J,S

K=10**20
U=1<<40
def direction(p,D,d,C):
    # Test every line of a single prime (or its square) with the two powers.
    a=pow(9,D//d,p)
    b=pow(25,D//d,p)
    s=isqrt(d);s=s if s*s==d else d
    if pow(b,d//s,p)!=1:
        x,y,t=1,0,1
        while t!=a:
            t=t*b%p;y+=1
            assert y<d
        k=y+1
    else:
        assert pow(a,d//s,p)!=1
        y,x,t=1,0,1
        while t!=b:
            t=t*a%p;x+=1
            assert x<d
        assert not x%s
        k=1+d+x//s
    assert pow(a,x,p)==pow(b,y,p) and max(x,y)<d and k<1024
    C["direct"]+=1
    return k

def ceilroot(x,n):
    lo=0;hi=1<<((x.bit_length()+n-1)//n)
    while hi-lo>1:
        m=(hi+lo)//2
        if m**n>=x:hi=m
        else:lo=m
    assert (hi-1)**n<x<=hi**n
    return hi

def items(p,q,h,g,C):
    M=p//2;n=gcd(h,g);D=lcm(h,g);c=M//D;k=D//n;P=c*c*k
    r=D
    while r%q==0:r//=q
    assert M==D*c and P==(M//h)*(M//g) and D>300001 and D<1<<42
    a=S*inflate(r)/D
    num,den=a.numerator,a.denominator
    v=num//den
    t=gamma16(D,h,g)
    mask=(1 if p%12==7 else 0)|(2 if p%5 in (2,3) else 0)
    assert mask==int(pow(3,M,p)==p-1)+2*int(pow(5,M,p)==p-1)
    m=min(R(t,16),R(1,2*c)+R(isqrt(p)+1,n),
          R(1,n)+max(R(52,25)*R(ceilroot(((k*k<<180)+D-1)//D,3),1<<60),R(4*D,p)))
    small=None
    for l,b,y in [(100,515,515 if n%q==0 else 718),(30,548,849),(20,571,1000)]:
        if P*P*l*l<=M:
            assert t==16
            small=isqrt((num*y)**2//(c*(den*1000)**2))
            m=min(m,R(b,c*1000))
            break
    # m is part of this version of the arithmetic upper bound.
    amount=int(a*m)
    num2=num*num*m.numerator;den2=den*den*m.denominator
    def get(u):
        H=max(h//gcd(h,u),g//gcd(g,u))
        assert (D//u)%H==0
        z=(D//u)//H
        y=isqrt(num*num*t*min(t,16*z)//(den*16)**2)
        old=small if small is not None else y
        new=min(old,isqrt(num2*z//den2))
        # zero, nz, old nz, gamma cap, nz cap, mask
        assert new>0 and y>=v and old>=new and amount
        return v,new,old,y,amount,mask
    const=get(1) if max(h,g)==D else None
    ds=[(1,0)]
    for s,e in sorted(fk.factorize(r).items()):
        assert s<q
        vals=[(s**j,direction(p,D,s**min(2,j),C)) for j in range(1,min(e,2)+1)]
        if e>2:vals.extend((s**j,vals[1][1]) for j in range(3,e+1))
        ds+=[(d*w,(k<<10)+key) for d,k in ds for w,key in vals]
    for u,key in ds:
        yield u,(key,const if const else get(u))

def relaxed(N,arms):
    # X=sum of masses of the chosen zero rows.  At fixed X, maximize
    # discount by individual order and the sum of squares by group order.
    L=defaultdict(int);G=defaultdict(int)
    for key,v,g in arms:
        L[key]+=v
        G[((g<<40)+v-1)//v]+=v
    groups=sorted(L.values(),reverse=True)
    discounts=sorted(G.items(),reverse=True)
    i=j=x=0
    e=groups[0];f=discounts[0][1]
    raw=used=filled=cost=0;best=N*N
    while True:
        x=min(e,f)
        y=N*U+raw+discounts[j][0]*(x-used)
        z=y*y+((cost+(x-filled)**2-x*x)<<80)
        best=max(best,(z+(1<<80)-1)>>80)
        if x==e:
            cost+=groups[i]**2
            filled=e;i+=1
            if i==len(groups):
                assert j==len(discounts)-1 and x==f
                break
            e+=groups[i]
        if x==f:
            raw+=discounts[j][0]*discounts[j][1]
            used=f;j+=1
            f+=discounts[j][1]
    return best

def testcell(rows,c,top,div,C):
    # Use the full sum of (rounded-up) endpoint weights, and a feasible
    # choice for the lower interval, with its own first moment cap.
    N=old=full=0
    items=[];L=defaultdict(int)
    for key,(v,y,b,a,m,mask) in rows:
        pos=(mask&c).bit_count()==1
        N+=y+1;old+=(a if pos else b)+1
        if pos and v>y:
            items.append((key,v+1,v-y))
            L[key]+=v-y
    full=N+sum(L.values())
    assert full<=old
    if not items:
        up=linear=raw=N*N
    else:
        raw=full**2-sum(w*(full-N-w) for w in L.values())
        linear=N*full
        for key,v,g in items:
            y=v-g
            linear+=max(v*(N+L[key]),y*(full-g))-y*full
        up=min(linear,relaxed(N,items)) if len(L)>1 else linear
        assert 0<=up<=linear<=raw
        C['split']+=len(L)>1;C['improve']+=up<linear
    # Prices below are rounded down. Try all preferred zeros, then all nz.
    H=defaultdict(int);T=0
    a0=N-len(rows)
    for key,(v,y,b,a,m,mask) in rows:
        if v>y and (mask&c).bit_count()==1:H[key]+=v
        else:T+=y
    l=base=0
    A=sum(H.values())
    for key,(v,y,b,a,m,mask) in rows:
        cap=m*top//div
        x=min(y*a0,cap)
        base+=x
        if v>y and (mask&c).bit_count()==1:
            cap=v*top//div
            cost=v*(H[key]+T)
        else:
            cost=y*(A+T)
        C["cut"]+=cap<cost
        l+=min(cost,cap)
    lower=max(base,l)
    assert lower<=up<=full*full
    return old**2,full**2,raw,linear,up,lower

def run(qmax,measure=testcell,columns='old sum pair row upper lower',make=items):
    assert qmax in [13,19,31]
    src=Path('.work/selplus_4096_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==(root/'selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    by=defaultdict(list)
    for p,q,h,g in (map(int,row) for row in csv.reader(src.open())):
        if p>1<<41 and q<=qmax:by[q].append((p,h,g))
    tau={}
    for line in (root/'cellgrid.txt').read_text().splitlines():
        j,i,a,b=map(int,line.split())
        tau[j,i]=(a<<64)+b
    C=Counter()
    tab={i:[[0]*6 for j in range(4)] for i in range(4)}
    for q in sorted(by):
        pool=defaultdict(list)
        for p,h,g in by[q]:
            for u,x in make(p,q,h,g,C):
                pool[u].append(x)
                C['hits']+=1
        print('q',q,len(by[q]),len(pool),C['hits'],flush=True)
        C['groups']+=len(pool);C['primes']+=len(by[q])
        for u,rows in pool.items():
            fs=fk.factorize(u)
            w=J*prod(3*t-4 if e==1 else 3*(t-1)*t**(e-1) for t,e in fs.items())//4**len(fs)
            assert J%4**len(fs)==0 and w
            top=S*4**len(fs);div=u*3**len(fs)
            H=tau[q.bit_length()-1,u.bit_length()-1]
            lo=H*top//(q*div<<64);hi=1+(H+1)*top//(q*div<<64)
            for c in range(4):
                values=measure(rows,c,top,div,C)
                for i,t in enumerate(values):
                    for k in range(4):
                        tab[c][k][i]+=w*max(0,t-(k*(hi if i==5 else lo))**2)
    print(*sorted(C.items()))
    print('x1e20 c a',columns)
    for c in [0,2,1,3]:
        for k,L in enumerate(tab[c]):
            z=[f*(f*4*t*K//(3*J*S*S)) for t,f in zip(L,[-1]*5+[1])]
            assert all(i>=j for i,j in zip(z,z[1:]))
            if qmax==31:
                name=['00','10','01','11'][c]
                ref,=[x.split() for x in (root/'unioncap31.txt').read_text().splitlines() if x.startswith(name+' ')]
                assert int(ref[6+4*k])==z[0]
            print(['00','10','01','11'][c],k,*z)
if __name__=="__main__":run(int(sys.argv[1]))
