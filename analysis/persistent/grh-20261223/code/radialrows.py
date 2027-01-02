"""After bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/radialrows.py verify | cmp - code/receipts/radialrows_check.txt
For tables: python3 -I -B -S code/radialrows.py report 1024 1056 3
"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
from math import prod,gcd,lcm,ceil,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import fk,invI,ds,both,fac,active
Z=2**132;L=F(2**19,2**19-1);U=10**18
def read(path):
    labels=defaultdict(list);qs={};cost={}
    rows=Path(path).read_text().splitlines()
    for line in rows:
        a,*w=line.split(',');z=list(map(int,w))
        if a=='q':
            q,n,m,c,r,t,w=z
            assert n>=m>=max(c,r) and w==r*(r+1)//2 and q not in qs
            qs[q]=z[1:]
        elif a=='s':
            q,s,t,n,x,y,f,*v=z
            assert n>=max(x,y,f) and len(v)==6
            assert v[0]>=v[1]>=v[2]>=v[4] and v[0]>=v[5]>=v[2]
            if not t:assert x==y==f==0 and v[0]==v[4]
            else:assert n==cost[q,s,0][0]*(cost[q,s,0][0]-1)
            assert (q,s,t) not in cost
            cost[q,s,t]=z[3:]
        elif a=='label':labels[z[0]].append(z[1:])
        elif a=='radial':
            head=z[:3];assert z[3:]==[66,34]
        else:
            assert a=='done';assert z==[sum(v[j] for v in qs.values()) for j in (0,5,4)]
    assert len(cost)==6*len(qs)
    if labels:assert all(len(labels[q])==v[3] for q,v in qs.items())
    return head,labels,qs,cost
def local(p,h,g,q):
    M=p//2;D=lcm(h,g);r=D
    while r%q==0:r//=q
    return M,D,r
def verify():
    head,labels,qs,cost=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    n=0
    for q,rows in labels.items():
        for p,h,g,s in rows:
            assert p%4==3 and 2**41<p<1025*2**31 and fk.is_prime(p)
            assert fk.periods(p)==(h,g) and fk.top_prime(p)==q==max(fac(p//2))
            for k in range(4):assert bool((s&k).bit_count()%2)==active(k,p//2)
            n+=1
    print("all stored active rows using fibrekit",n,"PASS")
    q=101
    A=labels[q]
    C={p:local(p,h,g,q) for p,h,g,s in A}
    counts=Counter(u for M,D,r in C.values() for l,k in fac(r).items() for u in [l**v for v in range(1,k+1)])
    rays={};checks=0
    for p,h,g,s in A:
        M,D,r=C[p]
        for l,j in fac(r).items():
            u=max((l**v for v in range(1,j+1) if counts[l**v]>=2),default=1)
            if u==1:continue
            # Enumerate the equality 9^(D/u x)=25^(D/u y) directly,
            # using (x,1) first if 9^(D/u) has order u.
            a=pow(9,D//u,p);b=pow(25,D//u,p)
            flip=pow(a,u//l,p)==1
            w,t=(b,a) if flip else (a,b)
            assert pow(w,u//l,p)!=1
            x=1
            for i in range(u):
                checks+=1
                if x==t:break
                x=x*w%p
            else:raise ValueError((p,u))
            rays[p,l]=((1,i) if flip else (i,1))
    z=defaultdict(Counter);pairs=0
    for p,h,g,s in A:
        M,D,r=C[p]
        for t,j,k,s2 in A:
            N,E,y=C[t];m=gcd(r,y);c=co=1;pairs+=1
            for l,v in fac(m).items():
                w=l**v
                if p==t:c*=w;co*=w;continue
                a,b=rays[p,l];d,e=rays[t,l]
                c*=gcd(a*e-b*d,w)
                ax=gcd(w,D//h);ay=gcd(w,D//g);bx=gcd(w,E//j);by=gcd(w,E//k)
                co*=min([w]+([min(ax,bx)] if ax!=bx else [])+([min(ay,by)] if ay!=by else []))
            def ker(x):return x*invI(m)*prod(1+F(2,l) for l in fac(m) if l>31 and x%l!=0)
            a=F(1,M*N*invI(r)*invI(y))
            H=(m*invI(m),ker(co),ker(c),sum(both(d)[0] for d in ds(m)),c*invI(m),c*invI(c))
            assert m%co==co%c==0
            for k in range(1,4):
                if active(k,M) and active(k,N):
                    tab=z[k,int(p!=t)]
                    tab['n']+=1
                    for i,x in enumerate(H):
                        tab[i]+=int(a*x*2**200)
    for (s,t),row in z.items():
        n=cost[q,s,t][0];assert n==row['n']
        for i,b in enumerate(cost[q,s,t][4:]):
            assert b*2**68<=row[i] and row[i]+n<=b*L*2**68
    print("one full round q=101, modular steps, ordered pairs, sums",checks,pairs,len(z)*6,"PASS")
def bound(x):
    return F(x,Z),F(x,Z)*L
def top(v):
    # ceil(sqrt(v)*10^15)
    assert v>=0
    return isqrt(ceil(v*10**30)-1)+1 if v else 0
def report(lo,hi,slices):
    vals=Counter();cnt=Counter()
    for sl in slices:
        head,_,qs,cost=read(f'code/receipts/radialrows_{lo}_{hi}_{sl}_0.csv')
        assert head==[lo,hi,sl]
        for v in qs.values():
            for i,x in enumerate(v):cnt[i]+=x
        for (q,s,t),v in cost.items():
            for i,x in enumerate(v):vals[s,t,i]+=x
    print("blocks",lo,hi,"slices",*slices,"rows eligible multi active modular-upper visits",*[cnt[i] for i in range(6)])
    for s in range(1,4):
        for t in (0,1,2):
            a=[sum(vals[s,k,i] for k in range(2) if t in (2,k)) for i in range(10)]
            print("s t pairs improved-orders improved-rays mismatch",s,t,*a[:4])
            b=[bound(x) for x in a[4:]]
            # For a difference, subtract the opposite rounding endpoint of the mean.
            z=[(u-b[3][1],v-b[3][0]) for u,v in b[:3]]
            print("x1e18 raw orders rays mean L2 L3 floor,ceil",*[i for u,v in b for i in (int(u*U),ceil(v*U))])
            if t==2:
                print("delta norm x1e15 raw orders rays lower,upper",*[i for u,v in z for i in (isqrt(int(max(u,F())*10**30)),top(v))])
            else:
                print("signed excess x1e21 raw orders rays lower,upper",*[i for u,v in z for i in (u*10**21//1,ceil(v*10**21))])
    print("outward aggregation PASS")
if __name__=='__main__':
    if sys.argv[1]=='verify':verify()
    else:
        assert sys.argv[1]=='report'
        report(int(sys.argv[2]),int(sys.argv[3]),list(map(int,sys.argv[4:])))
