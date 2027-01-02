"""Here: python3 -I -B -S code/sharedcut.py | cmp - code/receipts/sharedcut.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd, lcm
from itertools import product, combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sharedzero as sh
s=sh.s
C=Counter()
@cache
def orbits(n,c):
    unit=[i for i in range(n) if gcd(i,n)==1]
    rep={}
    masks=defaultdict(int)
    for x,y in product(range(n),repeat=2):
        a,b=(2*x+c//2)%n,(2*y+c%2)%n
        v=min((a*i%n,b*i%n) for i in unit)
        rep[x,y]=v
        masks[v]|=1<<(n*x+y)
    q,=s.fac(n)
    for v,m in masks.items():
        t=gcd(*v,n)
        assert m.bit_count()==(n//t-n//t//q)
    assert sum(masks.values())==(1<<(n*n))-1
    return rep,masks

def sums():
    return defaultdict(F)

def run(panel,old,c,case):
    L=lcm(*(s.params(p)[5] for p in panel))
    # Auxiliary small panels use the actual equation and actual schedule C.
    # "old", the two priority groups and the assignment mask are test inputs.
    mass={(0,0):F(1)}
    W=1
    Vtot=Otot=F()
    cross=False
    for q,a in sorted(s.fac(L).items()):
        d=F(1,4) if q<=31 else F(1,2)
        K=1/(4*d*(1-d))
        N=q**a
        e=N*N
        rep,masks=orbits(N,c)
        R=sorted(p for p in panel if s.params(p)[1]==q)
        def depth(p):
            return s.params(p)[5]//s.params(p)[-1]
        def tier(p):
            return p==7 or p%4+case+p%7<6
        Z=sorted([p for p in R if p not in old and s.active(p,c) and
                  (case==0 or (p+case)%3!=0)],key=lambda p:(tier(p),depth(p),p))
        NZ=sorted(set(R)-set(Z)-set(old))
        # S_v calculated by modular powers with no target lookup.
        Sv={v:tuple(p for p in Z if (v[0]%depth(p),v[1]%depth(p)) in sh.kernel(p,depth(p))) for v in masks}
        chosen=sums()
        nextmass={}
        low={}
        # u: a tuple of orbit representatives, one for each earlier block.
        for (x,y),w in mass.items():
            u=tuple(orbits(l**t,c)[0][x%(l**t),y%(l**t)] for l,t in sorted(s.fac(W).items()))
            if u not in low: low[u]=[F() for _ in range(5)]+[sums() for _ in range(3)]
            row=low[u]
            row[0]+=w
            chosen_low=[]
            new=prev=0
            Y={}
            hit={}
            for p in Z+NZ+sorted(set(R)&set(old)):
                r=s.params(p)[-1]
                target=0 if p in Z else ((p%7+case+c)%p or 1)
                H=sh.event(p,c,target,x,y,r,depth(p),N)
                Y[p]=H
                if p in old:
                    prev|=H
                    continue
                hit[p]=H&~new
                new|=H
                if p in Z:
                    if ((2*x+c//2)%r,(2*y+c%2)%r) in sh.kernel(p,r):
                        chosen_low.append(p)
                    assert depth(p)*H.bit_count()==e*(p in chosen_low)
            for p,t in combinations(Z,2):
                A,D=depth(p),depth(t)
                m=min(A,D)
                b=len(sh.kernel(p,m)&sh.kernel(t,m))
                assert (Y[p]&Y[t]).bit_count()*e==b*Y[p].bit_count()*Y[t].bit_count()
                assert (A-b)*hit[p].bit_count()*Y[t].bit_count()>=A*hit[p].bit_count()*hit[t].bit_count()
                assert (A-b)*Y[p].bit_count()*Y[t].bit_count()>=A*Y[p].bit_count()*hit[t].bit_count()
                C['deep before shallow']+=int(A>D and Y[p] and Y[t]!=0)
            A=F(new.bit_count(),e)
            O=F(prev.bit_count(),e)
            U=new|prev
            H=F(U.bit_count(),e)
            rb=(H-d)/(H*(1-d)) if H>d else F()
            rg=1/(1-d) if H>d else 1/(1-H)
            assert rb*H+(1-H)*rg==1
            assert min(H,d*(1-H)/(1-d))==H*(1-rb)
            C['large alpha']+=int(H>d)
            C['small positive alpha']+=int(0<H<=d)
            C['states']+=1
            C['current points']+=e
            row[1]+=w*A;row[2]+=w*O;row[3]+=w*O*O;row[4]+=w*A*A
            for p,h in hit.items():
                chosen[p]+=5*K*w*A*F(h.bit_count(),e)
            assert sum(h.bit_count() for h in hit.values())==A*e
            direct=defaultdict(int)
            for v,mask in masks.items():
                active=[p for p in Sv[v] if p in chosen_low]
                j=(U&mask).bit_count()
                row[5][v]+=w/e*(j*rb+(mask.bit_count()-j)*rg)
                if active:
                    direct[active[0]]|=mask
                    row[6][v]+=w;row[7][v]+=w*A
                C['multiple zero']+=len(active)>1
            assert all(direct[p]==hit[p] for p in Z)
            for trial in (0,1):
                T=[p for p in Z if trial==0 or not tier(p)]
                if not T:continue
                n=lcm(*(s.params(p)[-1] for p in T))
                u0=sum(hit[p].bit_count() for p in T)
                for b in {1,n,gcd(n,3)}:
                    Filt=[]
                    for p in T:
                        r=gcd(b,s.params(p)[-1])
                        if ((2*x+c//2)%r,(2*y+c%2)%r) in sh.kernel(p,r):
                            Filt.append(p)
                    v0=sum(mask.bit_count() for v,mask in masks.items() if any(p in Sv[v] for p in Filt))
                    assert u0<=v0
                    C['projections']+=1
                    C['strict projection']+=u0<v0
            if W*N<L:
                inv=pow(W,-1,N)
                for k,l in product(range(N),repeat=2):
                    z=w/e*(rb if U>>(k*N+l)&1 else rg)
                    if z:
                        point=(x+W*((k-x)*inv%N),y+W*((l-y)*inv%N))
                        assert point not in nextmass
                        nextmass[point]=z
        assert sum(row[0]for row in low.values())==1
        for rho,h,o,l,aa,post,act,aa0 in low.values():
            assert o**2<=rho*l and h*h<=rho*aa
            assert sum(post.values())==rho
            tv=F()
            for v,mask in masks.items():
                nu=F(mask.bit_count(),e)
                tv+=abs(post[v]-nu*rho)/2
                assert post[v]<=nu*(rho-d*act[v])/(1-d)
                assert post[v]<=nu*((rho-act[v])/(1-d)+K*(aa0[v]+o))
                C['active upper']+=act[v]>0
                C['strict first cap']+=act[v]>0 and post[v]<nu*(rho-d*act[v])/(1-d)
                C['strict second cap']+=act[v]>0 and post[v]<nu*((rho-act[v])/(1-d)+K*(aa0[v]+o))
                C['edges']+=1
            assert tv<=min(h+o,d*(rho-h)/(1-d))
            C['nonuniform']+=tv>0
            C['low orbits']+=1
        Otot+=K*sum(row[3] for row in low.values())
        x=K*sum(row[4] for row in low.values())
        assert sum(chosen.values())==5*x
        if not cross and Vtot+x>=F(1,25):
            tau=1/(25*(Vtot+x))
            assert 25*tau*Vtot<tau<=1 and 25*tau*(Vtot+x)==1
            assert tau*(sum(chosen.values())+5*Vtot)==F(1,5)
            cross=True
            C['crossings']+=1
            C['crossing after first']+=W>1
        Vtot+=x
        for p,b in chosen.items():
            if not b:continue
            R0=F(1,s.params(p)[5])
            assert min(b,R0)+max(0,b-R0)==b
            C['actual smaller']+=b<R0
            C['cap smaller']+=b>R0
        if W*N<L:
            assert sum(nextmass.values())==1
            mass=nextmass
        W*=N
    assert Otot<=F(('.305457','.534760','.626804','.442877')[c])
    C['panels']+=1

def checks():
    def two(a): return F(1,1<<a)
    raw=sum(two(a) for a in (64,64,75,63,70,100,70,100,200,103,247,247,71))
    raw+=4*(two(72)+two(499))
    assert raw<two(60)
    gap=F(1,10**12)-two(42)-two(46)-two(60)
    assert gap>F(758414,10**18)
    print('deletion sum over 2^-60 x1e12 up',1+int(raw*2**60*10**12),'slack x1e18 down',int(gap*10**18))
    for d in (F(1,4),F(1,2)):
        k=1/(4*d*(1-d))
        for den in range(1,257):
            for i in range(den+1):
                a=F(i,den)
                r=(a-d)/(a*(1-d)) if a>d else 0
                assert r<=min(1,k*a)
                assert a*(1-r)==min(a,d*(1-a)/(1-d))
                C['kernels']+=1

def main():
    checks()
    panels=[([7,19,11,31,43,71,127,211,631,883],set()),
            ([7,19,11,31,43,71,127,211,631,883],{7,31}),
            ([7,19,11,31,271],{11}),
            ([11,31,151,43,71,211,1051],{43}),
            ([23,67],set()),([83],set()),([107],set()),([367],set())]
    for (ps,old),c,case in product(panels,range(4),range(3)):
        run(ps,old,c,case)
    print('panels',[(p,sorted(old)) for p,old in panels])
    print('direct CRT and projective tests',sorted(C.items()))
    assert min(C[x] for x in ('deep before shallow','nonuniform','strict first cap',
                      'strict second cap','strict projection','crossing after first',
                      'actual smaller','cap smaller','multiple zero'))>0
    print('PASS')

if __name__=='__main__':main()
