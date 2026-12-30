"""Here: python3 -I -B -S code/q31range.py toy .work/q31toy.txt"""
from pathlib import Path
from math import lcm,gcd,ceil
from fractions import Fraction as F
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk

P=fk.primes_upto(31)[1:]
S=1<<76

def read(name):
    head,*rest=Path(name).read_text().splitlines()
    tag,*data=head.split()
    A,B,b,i,j,n=map(int,data)
    assert tag=='bounds' and n==76 and A-b<=i<j<=B
    hits={}
    rows={}
    for line in rest:
        tag,*v=line.split()
        k=tuple(map(int,v))
        if tag=='hit':
            assert k[0] not in hits and len(k)==6
            hits[k[0]]=k[1:]
            continue
        assert tag=='row' and len(k)==15 and min(k)>=0 and k[:2] not in rows
        d,raw,tests,x,y,dist,cnt,big,cap,top,cost,plain,psum=k[2:]
        assert raw>=tests>=x>=y>=cnt>=dist and raw>=d>=dist and cnt>=big
        assert cap<1<<b and (cap==top==0 if not cnt else top>=16)
        assert plain<=cost and cnt*(1<<(A+1))<=psum<=cnt*(1<<(B+1))
        rows[k[:2]]=k[2:]
    assert set(rows)=={(t,q) for t in range(i,j) for q in P}
    return (A,B,b,i,j),rows,hits


def gamma(H,G):
    d=lcm(H,G)
    k=d//gcd(H,G)
    if 16*k*k<=d:
        return 16
    w=0
    while w**3*d<41**3*k*k:
        w+=1
    return min(16*(d//max(H,G)),w)


def toy(name):
    lim,rows,hits=read(name)
    assert lim==(18,24,7,11,24)
    n=nt=heavy=0
    got={}
    extra=other=0
    grouped=defaultdict(list)
    # Independent direction: scan every odd M by its primality in 2M+1.
    prime=bytearray(1<<25)
    # Cross out all multiples of each trial prime.
    for s in range(2,5793):
        if prime[s]==0:
            prime[s*s::s]=b'\1'*len(range(s*s,1<<25,s))
    for m in range(2**18+1,2**24,2):
        p=2*m+1
        if prime[p]:
            continue
        n+=1
        rough=m
        for s in P:
            while rough%s==0:
                rough//=s
        if rough>=128:
            continue
        nt+=1
        H,G=fk.periods(p)
        D=lcm(H,G)
        C=m//D
        q=fk.top_prime(p)
        if q>31 or C>=128:
            continue
        w=gamma(H,G)
        got[p]=(D,C,H,G,w)
        extra+=int(w>16)
        other+=int(rough>1)
        x=F(5*S,D)*F(4,3)**len(fk.factorize(D))
        grouped[D.bit_length()-1,q].append((D,C,w,p,ceil(x*w/16),ceil(x)))
    assert got==hits and extra and other
    for key,z in rows.items():
        vs=grouped[key]
        cmp=(len(set(u[0] for u in vs)),len(vs),sum(v[2]>16 for v in vs),
             max((v[1] for v in vs),default=0),max((v[2] for v in vs),default=0),
             sum(v[4] for v in vs),sum(v[5] for v in vs),sum(v[3] for v in vs))
        assert z[5:]==cmp
    print("inert, filtered, joint hits, high Gamma, outside top, cells",n,nt,len(hits),extra,other,len(rows))
    print("PASS")


def groups(t0,t1):
    # Fix the largest prime and then prepend primes in weakly decreasing order.
    # Use a stack so this does not depend on the recursion limit.
    L,T=1<<40,1<<60
    for qid,p in enumerate(P):
        st=[(p,qid)]
        out=[[0,0] for t in range(60)]
        while st:
            d,last=st.pop()
            i=d.bit_length()-1
            if i>=t0:
                # Every admissible C is odd in this closed interval.
                lo=((L+d-1)//d)|1
                hi=min(32767,(T-1)//d)
                if lo<=hi:
                    out[i][0]+=1
                    out[i][1]+=(hi-lo)//2+1
            for x in range(last+1):
                v=d*P[x]
                if v >= 1<<t1:
                    break
                st.append((v,x))
        for t in range(t0,t1):
            yield t,p,out[t][0],out[t][1]


def universe():
    n=d=0
    for t,p,s,r in groups(25,60):
        print('u',t,p,s,r)
        d+=s
        n+=r
    assert max(d,n)<1<<42
    print('total',d,n)


def audit(args):
    first,rest=args[0],args[1:]
    table={}
    for line in Path(first).read_text().splitlines():
        name,*vals=line.split()
        if name=='total':
            assert tuple(map(int,vals))==tuple(map(sum,zip(*table.values())))
            continue
        t,p,s,r=map(int,vals)
        assert name=='u' and (t,p) not in table
        table[t,p]=s,r
    assert set(table)=={(i,p) for i in range(25,60) for p in P}
    final={}
    for a in rest:
        lim,rows,hits=read(a)
        assert not hits and lim[:3]==(40,60,15) and not (final.keys()&rows.keys())
        final.update(rows)
    assert final.keys()==table.keys()
    for k,z in final.items():
        assert z[:2]==table[k]
        assert z[5]<=z[6]<=z[1] and z[9]<=(1<<26)
        if z[6]:
            assert z[8]%2 and (z[7]>0)==(z[9]>16)
            assert (z[11]<z[10])==(z[7]>0)
            a=F(5*S*4,3*(1<<(k[0]+1)))
            b=F(5*S,1<<k[0])*F(4,3)**(1+P.index(k[1]))
            assert a*z[6]<=z[11]<=ceil(b)*z[6]
            assert z[10]<=ceil(b*z[9]/16)*z[6]
    def combine(keys):
        tot=[sum(xs) if i not in (8,9) else max(xs) for i,xs in enumerate(zip(*(final[k] for k in keys)))]
        print(*tot,ceil(F(tot[10]*10**18,S)),ceil(F(tot[11]*10**18,S)))
    print("group d raw tested pass3 pass5 distinct hits heavy cap top cost plain psum charge18 simple18")
    for q in P:
        print("q",q,end=" ")
        combine(k for k in final if k[1]==q)
    for i in range(25,60,5):
        print("t",i,end=" ")
        combine(k for k in final if i<=k[0]<i+5)
    print("all",len(final),end=" ")
    combine(final)
    print("PASS")


if __name__=='__main__':
    if sys.argv[1]=='toy':
        toy(sys.argv[2])
    elif sys.argv[1]=='audit':
        audit(sys.argv[2:])
    elif sys.argv[1]=='universe':
        universe()
