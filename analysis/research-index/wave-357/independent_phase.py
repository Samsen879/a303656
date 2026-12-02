"""Check the exact triangle contact and the separate explicit arithmetic ledger."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from itertools import combinations,product
from math import isqrt,lcm
from pathlib import Path

base=Path(__file__).resolve().parent/'sources/index-356/independent_phase.py'
spec=spec_from_file_location('wave356_phase',base)
prev=module_from_spec(spec)
spec.loader.exec_module(prev)
STATES=prev.STATES


def norm_area():
    low3,high3=prev.atan_bounds(5)
    low5,high5=prev.atan_bounds(239)
    return (16*low3-4*high5)/8,(16*high3-4*low5)/8


def weights(gs,t):
    return tuple(1-sum(g[i]*x for g,x in zip(gs,t,strict=True)) for i in range(8))


def loss(v):
    return tuple(tuple(a*b-1 for a in v) for b in v)


def directed(P,gs,t):
    S=loss(weights(gs,t))
    return -prev.dot(P,S)-prev.signed_upper(S)


def active(P,gs,t):
    S=loss(weights(gs,t))
    total=[list(v) for v in P]
    choices=[]
    for typ,w in prev.ENV.items():
        candidates=[]
        for k in (0,2):
            table=prev.TABLES[typ+(k,)]
            indices=[]
            for j,row in enumerate(table):
                positive=sorted(((K*S[j][i],i,K) for i,K in enumerate(row) if K*S[j][i]>0),reverse=True)
                indices += [(j,i,K) for _,i,K in positive[:2]]
            cost=sum(K*S[j][i] for j,i,K in indices)
            candidates.append((cost,k,indices))
        _,k,indices=max(candidates,key=lambda z:(z[0],-z[1]))
        choices.append(typ+(k,))
        for j,i,K in indices:
            total[j][i]+=K*w/16
    matrix=tuple(tuple((total[i][j]+total[j][i])/2 for i in range(8)) for j in range(8))
    h=tuple(sum(g[i]*sum(matrix[i]) for i in range(8)) for g in gs)
    H=tuple(tuple(sum(g[i]*matrix[i][j]*f[j] for i,j in product(range(8),repeat=2))
                  for f in gs) for g in gs)
    return h,H,choices


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def mv(A,t):
    return tuple(dot(row,t) for row in A)


def quadratic(h,H,t):
    return 2*dot(h,t)-dot(t,mv(H,t))


def solve(A,b):
    ((a,c),(d,e))=A
    det=a*e-c*d
    assert det
    return (b[0]*e-b[1]*c)/det,(a*b[1]-d*b[0])/det


def constrained_candidates(h,H,vertices,inside):
    pool=set(vertices)
    for a,b in zip(vertices,vertices[1:]+vertices[:1]):
        g=tuple(y-x for x,y in zip(a,b,strict=True))
        den=dot(g,mv(H,g))
        if den>0:
            t=(dot(g,h)-dot(g,mv(H,a)))/den
            if 0<t<1:
                pool.add(tuple(x+t*d for x,d in zip(a,g,strict=True)))
    if H[0][0]*H[1][1]>H[0][1]*H[1][0] and H[0][0]>0:
        p=solve(H,h)
        if inside(p): pool.add(p)
    return max((quadratic(h,H,p),p) for p in pool)


def triangle():
    masses=[prev.NP[60][(8-x)%60] for x in STATES]
    pi=tuple(F(n,sum(masses)) for n in masses)
    f=F(sum(masses),8*60**2)
    raw=(tuple(int(x in (34,106)) for x in STATES),
         tuple(int(x in (34,106))-int(x in (14,86)) for x in STATES))
    gs=tuple(tuple(x-dot(pi,g) for x in g) for g in raw)
    assert all(dot(pi,g)==0 for g in gs)
    vset=sorted(set(zip(*gs)))
    vertices=set(solve((a,b),(F(1,2),F(1,2))) for a,b in combinations(vset,2))
    assert vertices=={(F(21,13),F(-21,26)),(F(-105,16),F(105,16)),(F(-105,64),F())}
    assert all(min(weights(gs,x))==F(1,2) for x in vertices)
    P=prev.prefix()
    d1,t1,_,_=prev.optimize(P,gs[0],1/(2*max(gs[0])))
    d2,t2,_,_=prev.optimize(P,gs[1],1/(2*max(gs[1])))
    assert d2>d1
    for g in gs:
        h=sum(g[i]*sum(P[i]) for i in range(8))
        k=prev.dot(P,[[a*b for a in g] for b in g])
        assert h>0 and k>=0
        # Even the prefix upper branch is nonpositive on a negative ray.
    prev.where(d2,30398046001,15)
    h,H,choices=active(P,gs,(F(),t2))
    shp=((F(),F()),(1/(2*max(gs[0])),F()),(F(),1/(2*max(gs[1]))))
    cm,p=constrained_candidates(h,H,shp,lambda p:min(p)>=0 and min(weights(gs,p))>=F(1,2))
    assert cm==d2 and p==(0,t2) and cm==directed(P,gs,p)

    seed=(F(-3,20),F(9,20))
    assert min(weights(gs,seed))>F(1,2)
    h,H,choices=active(P,gs,seed)
    assert choices==[k+(0,) for k in prev.ENV]
    assert H[0][0]>0 and H[0][0]*H[1][1]>H[0][1]**2 and H[0][1]==H[1][0]
    assert directed(P,gs,seed)==quadratic(h,H,seed)
    point=solve(H,h)
    assert mv(H,point)==h
    prev.where(point[0],-145498855289,12)
    prev.where(point[1],452247746242,12)
    vv=weights(gs,point)
    assert dot(pi,vv)==1 and min(vv)>F(1,2)
    d=quadratic(h,H,point)
    assert d==dot(point,h)==directed(P,gs,point)
    prev.where(d,31255556441,15)
    assert d>d2
    r=tuple(dot(point,l) for l in zip(*gs))
    mixed2=[[F(a+b,2) for a in r] for b in r]
    Hlo=prev.dot(P,mixed2)-prev.signed_upper(tuple(tuple(-x for x in row) for row in mixed2))
    var=dot(pi,tuple(g*g for g in r))
    assert Hlo>0 and var>0
    for mu in norm_area():
        m=f*mu
        cap=prev.CAP
        prev.where(m*m*d/(cap*(cap-d)),193858928017,15)
        prev.where(m*m*(d-d2)/((cap-d)*(cap-d2)),5389369192,15)
        prev.where(60*m*m/(cap-d),861586154199931,15)
        prev.where(Hlo*Hlo/(m*var),4183511158,15)
    print('PASS #2825 positive-definite rational stationary point, exact contact, triangle vertices')
    print('PASS #2825 directed full-triangle optimum [0.000031255556441, 0.000031255556442]; nonnegative triangle equals best axis')
    print('PASS #2825 directed support increment 0.000193858928017; within-class floor 86.1586154199%; distinct-third surplus 0.000004183511158')
    prev.collision_25()
    assert [x[3] for x in prev.physical(dict(zip(STATES,vv,strict=True)))]==[12,18]
    return vv,d


def powers(b,U):
    result=[]
    next_=1
    while next_<=U:
        result.append(next_)
        next_*=b
    return result


def labels(U):
    a,b=powers(3,U),powers(5,U)
    partial=[0]
    for x in b: partial.append(partial[-1]+x)
    N=S=0
    tag=Counter()
    for i,p in enumerate(a):
        count=bisect_right(b,U-p)
        N+=count
        S+=p*count+partial[count]
        if i>0:
            tag[prev.phase(i,1)]+=count//2
            tag[prev.phase(i,2)]+=max(0,(count-1)//2)
    return a,b,N,S,N-sum(tag.values()),tag


def axis_tv(b,n,m):
    orbit=prev.orbit(b,m)
    actual=Counter()
    u=1%m
    for _ in range(n):
        actual[u]+=1
        u=(u*b)%m
    return 1-sum(min(F(actual[r],n),F(1,len(orbit))) for _,r in orbit)


def finite_arithmetic(vv,d):
    u0=2**2048
    cuts=((0,u0),(u0,2*u0+1))
    units=[]
    for j,(L,U) in enumerate(cuts):
        A,B,N,S,trans,ct=labels(U)
        W=U-L
        deleted=F(len(A)*len(B)-N,len(A)*len(B))
        assert (N, W)==[(1141715,2**2048),(1141719,2**2048+1)][j]
        assert deleted in (F(4,1141719),F())
        rho=F(max(prev.NP[60].values()),60**2)
        def tv(r):
            modulus=lcm(r,120)
            a=axis_tv(3,len(A),modulus)
            b=axis_tv(5,len(B),modulus)
            return min(1,deleted+a+b-a*b)
        prev.where(tv(25),(6281055145,6277551656)[j],12)
        root=isqrt(U)+int(isqrt(U)**2<U)
        boundary=3600*rho*(F(root,3)+12)
        first=max(vv)*(2*boundary/W+norm_area()[1]*rho*(F(S,W*N)+tv(1)))
        prev.where(first,(201911410,201959148)[j],12)
        repeats=N+(len(B)-1)*len(B)
        R=isqrt(U)
        ell=(R-1).bit_length()
        B2=(R+1)**2+8*U*(2+ell)
        prev.where(F(B2*repeats,W*N*N),(12094666628,24212787503)[j],12)
        pre=F()
        for r in range(1,4097):
            b,i,k=(prev.v(r,p) for p in (2,3,5))
            if 0<b<4 or i==1 or k==1: continue
            weight=F(3,8*r) if b else F(1,16*r)
            t=tv(r)
            pre+=2*weight*(min(1,F(2*S,W*N))+F(repeats,N*N)+2*(2*t-t*t))
        prev.where(pre,(96185100706,96182482500)[j],12)
        T=R+1
        power=4096
        bands=0
        while power<T:
            power*=2
            bands+=1
        delta=sum(max(F(),F(n,N)-F(1,8)) for n in ct.values())
        e=F(len(B),N)
        b=F(trans,N)
        harmonic=2*(5+2*b)*e*F(3,8)*bands
        q4=isqrt(isqrt(U))
        far=(2*F(3,8*T))*8**16*(q4+int(q4**4<U))
        surcharge=2*(5*delta+2*b)*sum(prev.ENV.values())+harmonic+far
        prev.where(surcharge,(2940211896762,2940201587918)[j],12)
        assert harmonic>2 and harmonic>d
        units.append((N,bands,int(harmonic*10**12)))
    for L,U in ((0,75),(75,150)):
        a,b,N,S,_,_=labels(U)
        exact=[x+y for x,y in product(a,b) if x+y<=U]
        assert (N,sum(exact),exact.count(28))==(len(exact),S,2)
        rows=Counter(i*i+j*j for j in range(isqrt(U)+1) for i in range(j+1) if i*i+j*j<=U)
        R=isqrt(U)
        assert sum(x*x for x in rows.values())<=(R+1)**2+8*U*(2+(R-1).bit_length())
        assert all(len([n for n in range(L+1,U+1) if n>=s])==max(0,U-s+1)-max(0,L-s+1) for s in exact)
    print('PASS #2829 both finite label, lattice, total-variation, prefix and tail ledgers at the stated large real cut')
    print('PASS #2829 integer label counts, dyadic block counts, harmonic surcharge scaled 1e12 and rounded down',units)
    print('SCOPE #2829 analytic C_epsilon is unpriced; the harmonic surcharge alone exceeds the frozen directed drop')


if __name__=='__main__':
    assert __debug__
    finite_arithmetic(*triangle())

