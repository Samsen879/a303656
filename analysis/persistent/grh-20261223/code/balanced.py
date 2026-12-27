"""Here: python3 -I -B -S code/balanced.py"""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,logbounds

def constants():
    lo,hi=logbounds(2)
    j=2**40
    assert lo*j>10**8 and 2**30*lo>100*(logbounds(100)[1]+40*hi)
    assert 2**29*lo>100 and F(1,8)+F(2,1024)<F('.127')
    assert F(45,100)*3<2 and F(1)+F(2,1024)<2*lo
    assert 1-F(2,1024)-F(2*41,2**20)>(1+F(1,40))*hi/2
    assert F(7,512)+F(42*40,4096*2**80)<F(1,2)
    assert 80<2048 and 7*2+21*2<4096
    assert F(1,9)+F(1,20)<F(1,5)
    # 1/(n^2(n-1)) <= 1/5 * (1/(n-1)-1/n) for n>=5.
    assert (1-F(1,5))/16-F(1,160)>F(2,64)
    assert 64*2*4096*16==2**23 and F(1,1024)<F('.002')
    # Power margins all >= epsilon, so X^epsilon pays the polynomial factors.
    margins=[F('.5')-F('.01')-2*F('.127'),F('.13')-6*F('.02'),
             F('.006'),F('.106'),F('.002'),F('.005')-F(2,1024),
             F(1)-2*F('.127')-F('.495'),F('0.127')-F(1,8)]
    assert min(margins)>=F(1,1024) and 3*(1+F(1,2))<6
    print('leading constants, power margins checked',len(margins),'PASS')

def law():
    # A small symbolic band, including primes not dividing M.
    band=(5,7,11,13);a=F(1,2**15)
    b={u:sum(a/(v-1) for v in band if v!=u) for u in band}
    tests=states=margs=0
    corr={u:F(0) for u in band}
    mass={u:F(0) for u in band}
    for bits in product((0,1),repeat=len(band)):
        prob=prod(F(k and 1 or u-2,u-1) for u,k in zip(band,bits))
        S=[u for u,k in zip(band,bits) if k]
        pairs=list(combinations(S,2))
        actions={(u,):u*u*b[u] for u in S}
        actions.update({(u,v):a/(1-F(1,u*u))/(1-F(1,v*v)) for u,v in pairs})
        actions[()]=1-sum(actions.values())
        assert actions[()]>F(1,2)
        orig={};post={}
        for sub in product((0,1),repeat=len(S)):
            # 1 means both coordinates vanish mod u.
            Z=frozenset(u for u,k in zip(S,sub) if k)
            w=prod((F(1 if k else u*u-1,u*u) for u,k in zip(S,sub)),start=F(1))
            orig[Z]=w
            for T,t in actions.items():
                Y=Z
                if len(T)==2 and Z.isdisjoint(T):Y=Z.union(T)
                if len(T)==1 and T[0] in Z:Y=Z.difference(T)
                post[Y]=post.get(Y,F(0))+t*w
                states+=1
        assert sum(orig.values())==sum(post.values())==1
        for u in S:
            diff=sum(post[Z]-orig[Z] for Z in orig if u in Z)
            assert diff==(len(S)-1)*a-b[u]
            corr[u]+=prob*diff;mass[u]+=prob
            margs+=1
        for u,v in pairs:
            assert post[frozenset((u,v))]>=a/2
            tests+=1
    assert not any(corr.values()) and all(mass[u]==F(1,u-1) for u in band)
    print('action states, single marginals, pair gains',states,margs,tests,'PASS')

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def proj():
    vectors=prefixes=0
    for n in range(5,10):
        rows=[[F((3*i+2)%5-2,3) for i in range(n)],[F((5*i+3)%7-3,4) for i in range(n)]]
        if n%2:rows[1]=rows[0]
        basis=[]
        for w in rows:
            for b in basis:
                z=dot(w,b)/dot(b,b);w=[a-z*c for a,c in zip(w,b)]
            if any(w):basis.append(w)
        P=[[F(i==j)-sum(b[i]*b[j]/dot(b,b) for b in basis) for j in range(n)] for i in range(n)]
        tr=sum(P[i][i] for i in range(n))
        assert tr==n-len(basis) and 2*tr>=n
        assert all(dot(P[i],P[j])==P[i][j]==P[j][i] for i in range(n) for j in range(n))
        assert all(dot(w,v)==0 for v in P for w in rows)
        z=[F(i+1,n+1) for i in range(n)];delta=F(1,n**4)
        E=lambda x:sum(a*(1-a) for a in x)
        total=F(0)
        for signs in product((-1,1),repeat=n):
            y=[a+delta*dot(w,signs) for w,a in zip(P,z)]
            assert 0<min(y)<=max(y)<1 and all(dot(w,z)==dot(w,y) for w in rows)
            total+=E(y)
            vectors+=1
        assert total/2**n==E(z)-tr*delta**2
        for k in range(n+1):
            w=[F(i%3-1,2) if i<k else F(0) for i in range(n)]
            assert sum(dot(t,w)**2 for t in P)<=dot(w,w)
            prefixes+=1
    print('exact projected sign vectors and prefixes',vectors,prefixes,'PASS')

def residues():
    # B=3 or 5 on a toy range. Set the factors of the chosen pair to depth
    # exactly one. Retain both true signs and all the prescribed small parts.
    labels=pairs=lines=repeated=0
    for p in fk.inert_primes(6,100000):
        M=(p-1)//2
        if M%3:continue
        factors=fac(M)
        C=M//lcm(*fk.periods(p))
        for B in (3,5):
            if any(C%l==0 for l in factors if l<=B):continue
            for u,v in combinations([l for l in factors if l>B],2):
                if u.bit_length()!=v.bit_length():continue
                labels+=1
                small=2*prod(l**a for l,a in factors.items() if l<=B)
                large=2*M//small
                base=next(vv for vv in range(2,p) if all(pow(vv,2*M//l,p)!=1 for l in [2,*factors]))
                def mix(x,w):
                    return pow(x,large*pow(large,-1,small),p)*pow(base,w*small*pow(small,-1,large),p)%p
                x=mix(3,u*v);y=mix(5,2*u*v)
                assert all(pow(a,large,p)==pow(b,large,p) for a,b in ((x,3),(y,5)))
                h=fk.order(x*x%p,p);g=fk.order(y*y%p,p);D=lcm(h,g)
                assert h%2==1 and pow(x,h,p)==p-1 and D*u*v==M
                repeated+=int(gcd(u*v,D)>1)
                pairs+=1
                if h*g<=5000:
                    assert sum((pow(x,2*i+1,p)+pow(y,2*k,p))%p==0 for i in range(h) for k in range(g))*D==h*g
                    lines+=1
    assert labels>0 and lines>0 and repeated>0
    print('CRT assignments, exact Haar counts, repeated factors',pairs,lines,repeated,'PASS')

if __name__=='__main__':
    constants();law();proj();residues()
