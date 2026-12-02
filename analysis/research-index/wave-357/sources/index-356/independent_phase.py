"""Independent rational phase convolution, signed tail, and fixed-ray control for #2822."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, lcm
from struct import iter_unpack

STATES=(8,14,28,32,34,52,86,106)
CLASS=8
TYPES=tuple(product((0,4),(0,2),(0,2)))
ENV={(0,0):F('0.001678724883'),(0,2):F('0.000411582467'),
     (4,0):F('0.001127462501'),(4,2):F('0.000433181481')}
CAP=F('0.002315202')


def orbit(base,mod):
    values=[]
    seen={}
    u=1%mod
    while u not in seen:
        seen[u]=len(values)
        values.append(u)
        u=u*base%mod
    first=seen[u]
    return list(enumerate(values[first:],start=first))


def phase(c,d):
    return (pow(3,1+(c-1)%4,120)+pow(5,1+(d-1)%2,120))%120


def fibres(r):
    """Keep actual exponent residues through the lifts and cyclic convolution."""
    q=lcm(r,120)
    left=orbit(3,q)
    right=orbit(5,q)
    assert len(left)%4==len(right)%2==0
    def packs(seq,m):
        seqs=[bytearray(2*r) for _ in range(m)]
        for n,v in seq:
            seqs[n%m][2*(v%r)]=1
        assert all(sum(group)==len(seq)//m for group in seqs)
        return [int.from_bytes(g,'little') for g in seqs]
    arrays={}
    for c,a in enumerate(packs(left,4)):
        for d,b in enumerate(packs(right,2)):
            raw=[w for w, in iter_unpack('<H',(a*b).to_bytes(4*r,'little'))]
            arrays[phase(c,d)]=tuple(raw[k]+raw[k+r] for k in range(r))
    den=len(left)*len(right)
    assert sorted(arrays)==list(STATES) and all(8*sum(f)==den for f in arrays.values())
    # Finite LP upper bounds used later on the signed tails.
    u=r
    while u%3==0: u//=3
    ell=len(orbit(3,u))
    assert all(max(f)*2*ell<=den for f in arrays.values())
    assert max(map(sum,zip(*arrays.values())))*ell<=den
    return tuple(arrays[x] for x in STATES),den


def v(n,p):
    j=0
    while n%p==0:
        n//=p
        j+=1
    return j


def norm_mod(p):
    return Counter((a*a+b*b)%p for a,b in product(range(p),repeat=2))


NP={p:norm_mod(p) for p in (3,5,60)}


def coeff(b,i,k,x,y):
    off=(CLASS-x)%4
    if b:
        g2=F(int(x%4==y%4==CLASS%4 and (x-y)%8==0))
    elif (x-y)%4:
        g2=F(1,2) if CLASS%2==x%2 else F()
    else:
        g2=(F(1,2),F(2),F(),F())[off] if (x-y)%8 else (F(1,4),F(2),F(1),F())[off]
    def odd(p,deep):
        a,b=(CLASS-x)%p,(CLASS-y)%p
        if deep: return F(int(a==b==0))
        return F(NP[p][a]*NP[p][b]-int(a==b==0),p*(p*p-1))
    return g2*odd(3,i)*odd(5,k)


TABLES={typ:tuple(tuple(coeff(*typ,x,y) for x in STATES) for y in STATES) for typ in TYPES}


def prefix():
    table=[[F() for _ in STATES] for _ in STATES]
    for r in range(1,4097):
        b,i,k=v(r,2),v(r,3),v(r,5)
        if 0<b<4 or i==1 or k==1: continue
        weight=F(3,8*r) if b else F(1,16*r)
        mask=TABLES[min(b,4),min(i,2),min(k,2)]
        f,den=fibres(r)
        for j in range(8):
            for h in range(j,8):
                K=mask[j][h]
                if not K: continue
                inner=sum(a*b for a,b in zip(f[j],f[h]))
                table[j][h]+=weight*K*F(inner,den**2)
    return tuple(tuple(table[min(j,h)][max(j,h)] for h in range(8)) for j in range(8))


def dot(P,S):
    return sum(P[j][k]*S[j][k] for j,k in product(range(8),repeat=2))


def signed_upper(S):
    def take(typ):
        return sum(sum(sorted([F(0),F(0)]+[K*s for K,s in zip(row,ss)])[-2:])
                   for row,ss in zip(TABLES[typ],S))
    return sum(w*max(take(typ+(0,)),take(typ+(2,)))/16 for typ,w in ENV.items())


def affine_max(lines):
    """Upper envelope via increasing slopes, eliminating hidden crossings."""
    intercepts={}
    for a,b in lines:
        if b not in intercepts or a>intercepts[b]:
            intercepts[b]=a
    hull=[]
    for slope,intercept in sorted(intercepts.items()):
        start=None
        while hull:
            x,y,cut=hull[-1]
            start=(x-intercept)/(slope-y)
            if cut is None or start>cut: break
            hull.pop()
        hull.append((intercept,slope,start if hull else None))
    return tuple(hull)


def value(hull,t):
    return max(a+b*t for a,b,_ in hull)


def optimize(P,g,limit):
    H=sum(g[i]*sum(P[i]) for i in range(8))
    Q=dot(P,[[a*b for a in g] for b in g])
    rows={}
    cuts={F(),limit}
    for typ,T in TABLES.items():
        rows[typ]=[]
        for j,row in enumerate(T):
            terms=[(-k*(g[j]+g[i]),k*g[j]*g[i]) for i,k in enumerate(row)]+[(F(),F())]*2
            hull=affine_max((a+c,b+d) for (a,b),(c,d) in combinations(terms,2))
            cuts.update(x for _,_,x in hull if x is not None and 0<x<limit)
            rows[typ].append(hull)
    def type_value(typ,t):
        return sum(value(row,t) for row in rows[typ])
    for lo,hi in zip(sorted(cuts),sorted(cuts)[1:]):
        for typ in ENV:
            p=type_value(typ+(0,),lo)-type_value(typ+(2,),lo)
            q=type_value(typ+(0,),hi)-type_value(typ+(2,),hi)
            if p*q<0:
                cuts.add((lo*q-hi*p)/(q-p))
    def loss(t):
        return sum(w*max(type_value(typ+(0,),t),type_value(typ+(2,),t))/16
                   for typ,w in ENV.items())
    outcomes=[]
    for lo,hi in zip(sorted(cuts),sorted(cuts)[1:]):
        y,z=loss(lo),loss(hi)
        b=(z-y)/(hi-lo)
        linear=2*H-y+b*lo
        quad=-Q-b
        spots=[lo,hi]
        if quad<0 and lo<-linear/(2*quad)<hi:
            spots.append(-linear/(2*quad))
        outcomes.extend((t*(linear+t*quad),t) for t in spots)
    best,t=max(outcomes)
    assert best==t*(2*H-t*Q-loss(t))
    weights=tuple(1-t*x for x in g)
    score=tuple(tuple(1-a*b for a in weights) for b in weights)
    assert best==dot(P,score)-signed_upper(tuple(tuple(-v for v in row) for row in score))
    assert all(w>=F(1,2) for w in weights)
    mixed=H-loss(F())/2
    assert mixed>0 and best>0
    return best,t,mixed,weights


def where(n,lo,places):
    assert F(lo,10**places)<=n<F(lo+1,10**places), (lo, places)


def physical(weight):
    X=F(301,4)
    ints=[]
    for L,U in ((0,int(X)),(int(X),int(2*X))):
        pairs=list(product(range(6),repeat=2))
        labels=[(c,d,3**c+5**d) for c,d in pairs if 3**c+5**d<=U]
        assert 3**6+1>U and 5**6+1>U
        offsets=Counter(a*a+b*b for b in range(isqrt(U)+1) for a in range(b+1) if a*a+b*b<=U)
        vals=[]
        for n in range(L+1,U+1):
            if n%60!=CLASS: continue
            pieces=Counter()
            for c,d,s in labels:
                pieces[phase(c,d)]+=offsets[n-s]
            num=sum(pieces.values())
            total=sum(weight[x]*pieces[x] for x in STATES)
            assert (num>0)==(total>0)
            assert not sum(pieces[x] for x in (34,106))*sum(pieces[x] for x in (14,86))
            assert num*num-total*total==sum(pieces[x]*pieces[y]*(1-weight[x]*weight[y])
                                       for x,y in product(STATES,repeat=2))
            vals.append((n,num,tuple(pieces[x] for x in STATES)))
        # Original finite upper cut fixes N, and W is the true integer length.
        ints.append((L,U,U-L,len(labels),vals))
    assert [(row[0],row[1],row[2]) for row in ints]==[(0,75,75),(75,150,75)]
    assert [k for row in ints for k,_,_ in row[-1]]==[8,68,128]
    assert ints[0][-1][0][1]==3 and ints[0][-1][0][2][STATES.index(86)]==1
    labels=[(c,d) for c,d in product(range(6),repeat=2) if 3**c+5**d==28]
    assert [(c,d,phase(c,d)) for c,d in labels]==[(1,2,28),(3,0,52)]
    assert sum((s+t)==54 for s,t in product((26,28,28),repeat=2))==4
    return ints


def collision_25():
    left=orbit(3,600)
    right=orbit(5,600)
    data=Counter(((a+b)%25,phase(c,d)) for (c,a),(d,b) in product(left,right))
    den=len(left)*len(right)
    actual=F(sum(data[r,8]*data[r,28] for r in range(25)),den**2)
    marginal=F(sum(sum(data[r,t] for t in STATES)**2 for r in range(25)),64*den**2)
    assert actual==F(1,320) and marginal==F(1,1280) and coeff(0,0,2,8,28)>0
    assert [r for r in range(25) if data[r,8] and data[r,28]]==[3,8,13,18,23]
    print('PASS #2822 exact mod25 tagged collision 1/320 vs 1/1280')


def atan_bounds(q):
    terms=[F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(32)]
    lo=sum(terms)
    return lo,lo+F(1,65*q**65)


def main():
    assert __debug__
    counts=[NP[60][(CLASS-x)%60] for x in STATES]
    f=F(sum(counts),8*60**2)
    pro=tuple(F(v,sum(counts)) for v in counts)
    assert f==F(7,480) and pro==tuple(F(u,105) for u in (9,4,36,4,16,16,4,16))
    assert pro[0]/pro[3]==F(9,4)
    P=prefix()
    z=sum(map(sum,P))
    zhi=z+signed_upper([[F(1)]*8 for _ in range(8)])
    where(z,2093648800,12)
    assert F('0.002315201649')<=zhi<=F('0.002315201650')<CAP
    print('PASS #2822 independent 4096-modulus joint phase prefix and directed total cap')
    for j,typ in enumerate(TYPES):
        assert all(TABLES[typ][STATES.index(i)][STATES.index(k)]==0
                   for i,k in product((34,106),(14,86)))
    raw_score=tuple(int(x in (34,106))-int(x in (14,86)) for x in STATES)
    mean=sum(a*b for a,b in zip(pro,raw_score))
    g=tuple(x-mean for x in raw_score)
    var=sum(p*x*x for p,x in zip(pro,g))
    assert g==(F(-8,35),F(-43,35),F(-8,35),F(-8,35),F(27,35),F(-8,35),F(-43,35),F(27,35))
    assert var==F(1208,3675)
    d,t,mixed,weights=optimize(P,g,1/(2*max(g)))
    where(t,347023908352,12)
    where(d,30398046001,15)
    where(mixed,87596402638,15)
    compare=tuple(int(x in (34,106)) for x in STATES)
    c0=sum(p*x for p,x in zip(pro,compare))
    g0=tuple(x-c0 for x in compare)
    d0,t0,hm0,_=optimize(P,g0,1/(2*max(g0)))
    assert d>d0 and mixed*mixed/var>hm0*hm0/sum(p*x*x for p,x in zip(pro,g0))
    where(t0,426688219205,12)
    assert sum(w*p for w,p in zip(weights,pro))==1
    a,b=atan_bounds(5); c,e=atan_bounds(239)
    for mu in ((16*a-4*e)/8,(16*b-4*c)/8):
        m=f*mu
        where(m*m/CAP,14165910308648,15)
        where(m*m*d/(CAP*(CAP-d)),188469558824,15)
        where(m*m/(CAP-d),14354379867472,15)
        where(mixed**2/(m*var),4076113449,15)
    print('PASS #2822 signed exact upper-envelope/rational ray optimum [0.347023908352, 0.347023908353]')
    print('PASS #2822 directed support increment 0.000188469558824, third surplus 0.000004076113449')
    collision_25()
    cuts=physical(dict(zip(STATES,weights,strict=True)))
    print('PASS #2822 physical cuts and integer denominators',cuts)


if __name__=='__main__':
    main()

