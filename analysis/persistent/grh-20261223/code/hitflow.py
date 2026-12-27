"""Here: python3 -I -B -S code/hitflow.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flowcap import kap,program
from raycap import masks,panels,fk,invI,fibre,h,D

def mult(q,a):
    d=1-invI(q)
    r=1/(1-a) if a<=d else 1/(1-d)
    c=r if a<=d else r*d/a
    return r,c

def pivot(N,A,T,z,w):
    # z is reward less future loss on common denominator. w is old loss.
    assert 0<=T<=A<=N
    b=A-T
    if T==0:return -sum(sorted(w)[:b])
    if T==A:return sum(sorted(z,reverse=True)[:T])
    return max(z[k]+sum(sorted(z[:k],reverse=True)[:T-1])
               -sum(sorted(w[k+1:])[:b]) for k in range(T-1,N-b))

def transition(q,states,old,new,beta,rho,sig,test=False):
    y=[];u=[]
    for (weight,value),m in sorted(states.items(),reverse=True):
        y.extend([weight]*m);u.extend([value]*m)
    N=len(y)
    v=lcm(*(t.denominator for t in y+u))
    x=[int(t*v) for t in y];z=[int(t*v) for t in u]
    best=F();sumH=0;ms=kap(q)
    for T in range(int(N*new)+1):
        if T:sumH+=x[T-1]
        t=F(T,N);k=ms*t
        halt=k*(F(sumH,v*N)-beta*t)
        best=max(best,halt)
        for A in range(T,min(N,T+int(N*old))+1):
            a=F(A,N)
            r,c=mult(q,a)
            m=lcm(k.denominator,c.denominator)
            cm=int(c*m);km=int(k*m)
            w=[b*cm for b in z]
            score=[i*km-j for i,j in zip(x,w)]
            top=pivot(N,A,T,score,w)
            net=F(top,m*v*N)+r*F(sum(z),N*v)-ms*((beta+rho)*t*t+sig*(a-t)**2)
            best=max(best,net)
            if test:
                raw=max(sum(score[i] if b==2 else -w[i] if b==1 else 0
                              for i,b in enumerate(parts))
                         for parts in product((0,1,2),repeat=N)
                         if parts.count(2)==T and parts.count(0)==N-A)
                assert raw==top
                hist['sizes']+=1
    return best

hist=Counter()
def examples():
    for q in (3,37):
        for u in range(2,8):
            for i in range(6):
                d=Counter((F((a**3+5*i*a+8*i)%7,7),F((3*a+3*a*a+i*i)%11,9)) for a in range(u))
                x=transition(q,d,F(1),F(1),F(i,7),F(i,9),F(1,12),True)
                assert 0<=x<=kap(q)*max(a for a,b in d)+max(b for a,b in d)
    print("counts versus exhaustive",hist['sizes'])

ps=tuple(sum(panels.values(),[]))
qs=[fk.top_prime(p) for p in ps]
mods=((3,9),(5,5),(7,7))
def value(weights,old,new,beta,rho,sig):
    @lru_cache(None)
    def calc(i,live):
        if i==len(mods):return F()
        q,m=mods[i];tab=Counter()
        for bits,count in masks(q,m,ps).items():
            pts=[j for j in range(len(ps)) if (live&bits)>>j&1]
            w=max([F()]+[weights[j] for j in pts if qs[j]==q])
            tail=sum(1<<j for j in pts if qs[j]>q)
            tab[w,calc(i+1,tail)]+=count
        return transition(q,tab,old[q],new[q],beta,rho,sig)
    return calc(0,(1<<len(ps))-1)

def actual(ij,kind,old,weights):
    mass={(0,0):F(1)}
    v=dict(zip(ps,weights))
    d=1;seq=[]
    for q,m in mods:
        g={p:fibre(p,ij,(kind+3*i)%4) for i,p in enumerate(panels[q])}
        w={p:fibre(p,ij,0) for p in panels[q]}
        ne=oe=reward=F()
        after={}
        for (a,b),prob in mass.items():
            pt={};cnt=0;amt=F()
            for x in range(a,d*m,d):
                for y in range(b,d*m,d):
                    hit={p for p,(s,L,*_) in g.items() if (x%L,y%L) in s}
                    pt[x,y]=bool(hit)
                    if hit-old:
                        cnt+=1
                        amt+=max([F()]+[v[p] for p,(s,L,*_) in w.items() if (x%L,y%L) in s])
            t=F(cnt,m*m);a0=F(sum(pt.values()),m*m)
            ne+=prob*kap(q)*t*t
            oe+=prob*kap(q)*(a0-t)**2
            reward+=prob*kap(q)*t*amt/(m*m)
            if q==7:continue
            r,c=mult(q,a0)
            for point,flag in pt.items():
                k=r-c*flag
                if k:after[point]=prob*k/(m*m)
        seq.append((ne,oe,reward))
        if q<7:assert sum(after.values())==1
        mass=after;d*=m
    return seq

def test():
    passed=saved=0;best=F();second=0
    def cap(items):
        return {q:min(F(1),sum((F(1,h(p,q)) for p in items if fk.top_prime(p)==q),F())) for q in panels}
    for ij in product(range(2),repeat=2):
        for kind in range(4):
            old={p for i,p in enumerate(ps) if i%4==kind}
            active=[F((2*i+4)%13+1,13) if p not in old and fibre(p,ij,0)[0] else F() for i,p in enumerate(ps)]
            A=cap(old);B=cap(set(ps)-old)
            obs=actual(ij,kind,old,active)
            for beta,rho,sig in [(F(0),F(0),F(0)),(F(0),F(2,9),F(0)),(F(2,5),F(1,5),F(1,8))]:
                bound=value(active,A,B,beta,rho,sig)
                rough=program(ps,active,A,rho)
                assert bound<=rough
                if bound<rough:
                    saved+=1;best=max(best,rough-bound)
                net=F()
                for ne,oe,pay in obs:
                    net+=pay-beta*ne
                    assert net<=bound,(ij,net,bound)
                    net-=rho*ne+sig*oe
                    passed+=1
                if not beta and not rho:
                    second+=bound<rough
    print("whole history and terminal",passed,"strict vs (270)",saved,"out of",passed//3,"without penalties",second,"best",float(best))
def allowance():
    p=F('.009264327851967869');a=F('.001642')
    assert p<(F(1,5)-a-F('.1021'))**2
    assert p<(F(1,5)-F('.1037'))**2
    A,R,d=F('.022656224945958'),F('.024975891416104'),F('.046001')
    m=(F('.199916')-a)**2-A-d*d
    assert 0<=A<=R and m>0 and m*m>4*d*d*R
    assert F('.0460')+F(2,2**(2*38))<d
    n=0
    for a0,a1 in product((0,F(1)),(F(0),F(2,5),F(2))):
        for i in range(33):
            for j in range(33-i):
                w,r=F(i,32),F(j,32)
                f=max(a0*(1-w-r),a1*(1-w))
                assert f<=(1-w-r)*max(a0,a1)+r*a1
                n+=1
    print("constants and first moment allocation",n)
if __name__=='__main__':
    allowance();examples();test()
