"""Independent regeneration comparison and active finite signed-tail arithmetic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product
from math import gcd,isqrt
from pathlib import Path
from re import findall
import sys

ROOT=Path(__file__).resolve().parent
spec=spec_from_file_location('wave357_phase',ROOT/'sources/index-357/independent_phase.py')
plane=module_from_spec(spec)
spec.loader.exec_module(plane)
core=plane.prev
STATES=core.STATES
TYPES=core.TYPES

def rational_list(txt):
    return [F(int(a),int(b)) for a,b in findall(r'(-?\d+) / (\d+)',txt)]

def frozen():
    masses=[core.NP[60][(8-x)%60] for x in STATES]
    pi=tuple(F(n,sum(masses)) for n in masses)
    scores=(tuple(int(x in (34,106)) for x in STATES),
            tuple(int(x in (34,106))-int(x in (14,86)) for x in STATES))
    gs=tuple(tuple(x-plane.dot(pi,g) for x in g) for g in scores)
    P=core.prefix()
    h,H,_=plane.active(P,gs,(F(-3,20),F(9,20)))
    assert H[0][0]>0 and H[0][0]*H[1][1]>H[0][1]**2
    theta=plane.solve(H,h)
    assert plane.mv(H,(theta[0]+F(1,10**6),theta[1])) != h
    d=plane.directed(P,gs,theta)
    assert d==plane.dot(theta,h)
    native=(ROOT/'sources/2830/NativeData.lean').read_text()
    def part(a,b): return native.split(a,1)[1].split(b,1)[0]
    assert rational_list(part('def phaseMasses','def firstProfile'))==list(pi)
    assert rational_list(part('def direction1','def direction2'))==list(gs[0])
    assert rational_list(part('def direction2','def seed'))==list(gs[1])
    assert rational_list(part('def reportedQuadratic','def candidate'))==[2*h[0],2*h[1],H[0][0],H[0][1],H[1][1]]
    assert rational_list(part('def candidate','def replayValue'))==list(theta)
    assert rational_list(part('def replayValue','end Native2825'))==[d]
    grouped=defaultdict(list)
    for i,c in enumerate(zip(*gs)):
        grouped[c].append(i)
    assert [g[0] for g in grouped.values()]==[0,1,4]
    grouped={g[0]:g for g in grouped.values()}
    edges={}
    for i,j,val in findall(r'⟨(\d+), (\d+), (.*?)⟩',part('def prefixEdges','def tailKinds')):
        edges[int(i),int(j)]=rational_list(val)[0] if val!='0' else F()
    assert len(edges)==len(grouped)**2
    assert all(edges[i,j]==sum(P[s][t] for s,t in product(grouped[i],grouped[j])) for i,j in edges)
    print('PASS #2830 independent exact 3-by-3 compression, both directions, five quadratic coefficients, candidate and replay value')
    core.where(d,31255556441,15)
    vv=plane.weights(gs,theta)
    return {x:v for x,v in zip(STATES,vv,strict=True)},d

def feature_data(U):
    A,B,N,_,trans,ct=plane.labels(U)
    f={x:F(ct[x],N) for x in STATES}
    transient=Counter()
    for a,b in ((A,[1]),([1],B)):
        for i,j in product(range(len(a)),range(len(b))):
            s=a[i]+b[j]
            if s<=U:
                transient[core.phase(i,j),s%120]+=1
    # Two scans include the corner twice.
    transient[core.phase(0,0),2]-=1
    assert sum(transient.values())==trans
    m={key:F(n,N) for key,n in transient.items() if n}
    per_d={}
    per_c={}
    for i,j in product(range(1,5),range(1,3)):
        x=core.phase(i,j)
        per_d[x]=F(sum(1 for k in range(j,len(B),2) if 3**i+B[k]<=U),N)
        per_c[x]=F(sum(1 for k in range(i,len(A),4) if 5**j+A[k]<=U),N)
    d=F(sum(b+1<=U for b in B),N)
    c=F(sum(a+1<=U for a in A),N)
    return N,f,m,d,c,per_d,per_c

def loss(w,typ,x,y):
    a,z=x
    b,t=y
    return max(F(),(w[a]*w[b]-1)*core.coeff(*typ,z,t))

def tail_parts(w,typ,data):
    _,f,m,e,_,per_d,_=data
    delta={x:max(0,f[x]-F(1,8)) for x in STATES}
    ideal=overflow=harmonic=F()
    for y in STATES:
        ls=sorted((loss(w,typ,(x,x),(y,y)),x) for x in STATES)
        (u0,_),(u1,x1),(u2,x2)=ls[-3:]
        ideal+=(u1+u2)/16
        overflow+=delta[y]*(u1+u2)/2+4*f[y]*((u1-u0)*delta[x1]+(u2-u0)*delta[x2])
        harmonic+=f[y]*(u0*e+(u1-u0)*per_d[x1]+(u2-u0)*per_d[x2])
    features=sorted(set(m)|{(x,x) for x in STATES if f[x]})
    for a,b in product(features,repeat=2):
        if any(x[0] in (34,106) for x in (a,b)):
            assert loss(w,typ,a,b)==0
    V=sum(r*(max(loss(w,typ,a,b) for b in features)+max(loss(w,typ,b,a) for b in features))
          for a,r in m.items())
    return ideal, overflow+V, harmonic+e*V

def blocks(n,m):
    k=0
    while n<m:
        n*=2
        k+=1
    return k

def direct_control(w):
    # Box-plus-simplex cap extremizer, and the wrong shared-cap control.
    slopes=(5,3,2,0)
    capacities=(F(3,25),F(11,100),F(1,10),F(1,10))
    left=F(13,50)
    v=F()
    for a,c in zip(slopes,capacities,strict=True):
        fill=min(left,c)
        v+=a*fill
        left-=fill
    assert v==F(99,100) and 2*F(1,5)+3*capacities[0]+capacities[1]==F(87,100)
    r=141941
    assert all(r%a for a in range(2,isqrt(r)+1))
    qs=[q for q in range(2,1+isqrt(r-1)) if (r-1)%q==0 and all(q%p for p in range(2,isqrt(q)+1))]
    remain=r-1
    for q in qs:
        while remain%q==0: remain//=q
    if remain>1: qs.append(remain)
    ell=r-1
    assert pow(3,ell,r)==1 and all(pow(3,ell//q,r)!=1 for q in qs)
    s,t=8,567772
    assert t==3**11+5**8 and t-s==4*r
    for j,(L,U) in enumerate(((0,2*t),(2*t,4*t+1))):
        data=feature_data(U)
        N,f,_,e,c,per_d,per_c=data
        labels=[(i,j,a+b) for (i,a),(j,b) in product(enumerate(plane.powers(3,U)),enumerate(plane.powers(5,U))) if a+b<=U]
        assert len(labels)==N and [(i,j,core.phase(i,j)) for i,j,z in labels if z==28]==[(1,2,28),(3,0,52)]
        cells=defaultdict(list)
        counts=defaultdict(Counter)
        for i,j0,z in labels:
            cells[z%r].append((i,j0,z))
            counts[z%13][core.phase(i,j0) if i and j0 else -1]+=1
        l3,l5=len(core.orbit(3,13)),len(core.orbit(5,13))
        shared=min(F(1,l3)+e,F(1,l5)+c)
        tags={x:min(F(gcd(4,l3),l3)*f[x]+per_d[x],F(gcd(2,l5),l5)*f[x]+per_c[x]) for x in STATES}
        assert shared<F(1,l3)+e
        for v in counts.values():
            assert F(sum(v.values()),N)<=shared
            assert all(F(v[x],N)<=tags[x] for x in STATES)
        p=tail_parts(w,(0,0,0),data)
        other=tail_parts(w,(0,0,2),data)
        ideal=max(p[0],other[0])/ell
        obs=witness=F()
        for c0 in cells.values():
            for (i,j0,z),(k,l,y) in product(c0,repeat=2):
                if z==y: continue
                q=max(z,y)
                available=max(0,U-q+1)-max(0,L-q+1)
                step=loss(w,(0,0,0),(core.phase(i,j0),z%120),(core.phase(k,l),y%120))*F(available,(U-L)*N*N)
                obs+=step
                if {z,y}=={s,t}: witness+=step
        assert 4*ideal<witness<=obs<=(p[0]+p[1])/ell+p[2]
        core.where(witness/ideal,(4995228113506,7181217938552)[j],12)
        print('PASS #2834 mod-141941 negative control, physical cut',L,U,'mod-13 shared cap',str(shared))

def exact_cut(w,d):
    base=2**2048
    B=max(abs(a*b-1) for a,b in product(w.values(),repeat=2))
    for j,(L,U) in enumerate(((0,base),(base,2*base+1))):
        data=feature_data(U)
        N,f,trans,e,_,_,_=data
        assert (U-L,N)==[(base,1141715),(base+1,1141719)][j]
        table={typ:tail_parts(w,typ,data) for typ in TYPES}
        # Match the frozen score's pinned limiting top-two loss as well.
        old_loss=sum(E*max(table[b,i,0][0],table[b,i,2][0]) for (b,i),E in core.ENV.items())
        assert old_loss==core.signed_upper(tuple(tuple(a*b-1 for a in w.values()) for b in w.values()))
        R,T,k=4096,isqrt(U)+1,4
        over=sum(E*max(table[b,i,0][1],table[b,i,2][1]) for (b,i),E in core.ENV.items())
        harmonic=F()
        for b,i,p in TYPES:
            stride=(16 if b else 1)*(9 if i else 1)*(25 if p else 1)
            harmonic+=table[b,i,p][2]*(F(3,8) if b else F(1,16))*F(blocks(R//stride,T//stride),stride)
        root=isqrt(isqrt(U))
        far=2*B*F(3,8*T)*(2*k)**(2**k)*(root+int(root**k<U))
        new=over+harmonic+far
        eold=F(len(plane.powers(5,U)),N)
        btrans=sum(trans.values())
        delta=sum(max(0,fx-F(1,8)) for fx in f.values())
        old=2*B*((5*delta+2*btrans)*sum(core.ENV.values())+(5+2*btrans)*eold*F(3,8)*blocks(R,T))+far
        core.where(harmonic,(797124884,797250074)[j],12)
        core.where(new,(797406969,797532159)[j],12)
        core.where(old,(3775101546976,3775088310879)[j],12)
        assert old/new>4700 and new>d
    print('PASS #2834 same frozen weights, R=4096, T=floor(sqrt U)+1, k=4 and exact physical W')
    print('PASS #2834 new upper bounds 0.000797406970 / 0.000797532160; >4700-fold arithmetic reduction; no onset')

if __name__=='__main__':
    assert __debug__
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(20000)
    w,d=frozen()
    direct_control(w)
    exact_cut(w,d)

