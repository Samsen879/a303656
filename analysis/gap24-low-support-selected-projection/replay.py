"""Exact independent finite controls for the low negative-support proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod


def grids(p,det):
    for a,b,c in product(range(p),repeat=3):
        if a:
            yield a,b,c,(det+b*c)*pow(a,-1,p)%p
        elif (det+b*c)%p==0:
            for d in range(p):
                yield a,b,c,d


def matmul(g,h,p):
    a,b,c,d=g
    e,f,j,k=h
    return ((a*e+b*j)%p,(a*f+b*k)%p,(c*e+d*j)%p,(c*f+d*k)%p)


def determinant(M):
    a,b,c,d=M
    return a*d-b*c


p=5
G=tuple(grids(p,1))
one=(1,0,0,1)
den=2*(p-1)
Eplus={g:p*((p+1)*sum(a==0 for a in g)-4) for g in G}
Eminus={g:p*(p+1)*den//2*(sum(a==0 for a in g)==2)-den-Eplus[g] for g in G}
inverses={g:(g[3],-g[1]%p,-g[2]%p,g[0]) for g in G}
assert sum(Eplus.values())==sum(Eminus.values())==0
for left,right,ans in ((Eplus,Eplus,Eplus),(Eminus,Eminus,Eminus),
                       (Eplus,Eminus,None),(Eminus,Eplus,None)):
    for h in G:
        assert sum(left[g]*right[matmul(inverses[g],h,p)] for g in G)==(
            0 if ans is None else len(G)*den*ans[h])
assert all(d[g]==d[inverses[g]] for g in G for d in (Eplus,Eminus))
assert (Eplus[one]//den,Eminus[one]//den)==(5,9)
print("full regular SL2(F5): orthogonal ranks 5 and 9")


def prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))


def split_primes(n):
    return [p for p in range(5,n+1,4) if prime(p)]


def box(p,v):
    j=0
    while p*p<=v:
        p*=p
        j+=1
    return j


def table(p,state):
    y=F(p+1,2*p-1)
    G=F(2*(2*p-1),p*(p+1))
    kplus=F((p-2)*state,p-1)-F(4*(p-2),p*p-1)
    kminus=F(state,p-1)-int(state==2)-F(2,p*(p-1))
    assert G+kplus+kminus==int(state>0)
    r=1-y*int(state>0)
    e=1-y*(G+kplus)
    c=F(p-2,2*p-1)
    beta=F(p+1,p*(p-1))
    z=2*y/(p*(p-1))
    assert (r,e)==((1,1-z),(c,c*(1+beta)),(c,-c/p))[state]
    assert F(1,p*p)<=z<=F(2,p*p)
    return r,e


for states in product(range(3),repeat=4):
    primes=(5,13,17,29)
    rr,ee=zip(*(table(p,S) for p,S in zip(primes,states)))
    direct=prod(rr[:1])*(prod(rr[1:])-prod(ee[1:]))
    words=0
    for labels in product(range(3),repeat=4):
        if 2 in labels[1:]:
            words+=prod((1-F(2,p),e-1+F(2,p),r-e)[j]
                        for p,r,e,j in zip(primes,rr,ee,labels))
    assert direct==words and direct>=-F(14,13*12)
print("81 complete local states: exact selected words and signed source table")


def W(v,values):
    bins={}
    for q,x in values.items():
        bins.setdefault(box(q,v),[]).append(x)
    uv=[]
    for j,terms in bins.items():
        coeff=[F(1)]+[F(0)]*len(terms)
        count=0
        for x in terms:
            count+=1
            for k in range(count,0,-1):
                coeff[k]+=x*coeff[k-1]
        K=12+2*j
        U=sum((-1)**k*value for k,value in enumerate(coeff[:K+1]))
        V=coeff[K+1] if K+1<len(coeff) else F(0)
        uv.append((U,V))
    return prod(U for U,_ in uv)-sum(V*prod(x for k,(x,_) in enumerate(uv) if j!=k)
                                     for j,(_,V) in enumerate(uv))


v=149
x={q:F(2,q) for q in split_primes(v)}
assert max(Counter(box(q,v) for q in x).values())>12
assert [q for q in x if box(q,v)==box(5,v)]==[5]
a_v=W(v,x)
assert a_v>0
for state in range(3):
    r,e=table(5,state)
    assert W(v,x|{5:1-r})-W(v,x|{5:1-e})==a_v*(r-e)/(1-F(2,5))
print("literal Brun overflow outside the selected prefix at v=149")


def norm_reps(m):
    for x in range(-isqrt(m),isqrt(m)+1):
        y=isqrt(m-x*x)
        if x*x+y*y==m:
            yield x,y
            if y:
                yield x,-y


def kernel_state(M,p):
    a,b,c,d=M
    i=next(i for i in range(p) if i*i%p==p-1)
    return sum((c+s*f*b+i*(s*d-f*a))%p==0 for s,f in product((-1,1),repeat=2))


for alpha,weight,mult in ((73,F(1349,5597),64),(181,F(2327,29241),128)):
    first=[(s+x,y+t,y-t,s-x) for (x,y),(s,t) in product(norm_reps(alpha),norm_reps(alpha+24))]
    assert len(set(first))==mult and all(determinant(M)==24 for M in first)
    exceptions=[p for p in split_primes(alpha+24) if alpha*(alpha+24)%p==0]
    assert all(alpha*(alpha+24)%p**2 for p in exceptions)
    assert prod(F(p-2,2*p-1) for p in exceptions)==weight
    assert all(all(kernel_state(M,p)==1 for p in exceptions) for M in first)
print("original first shells: 64 and 128, with the exact local products")


def prefix(v):
    P,p=1,0
    for q in range(5,10000,4):
        if not prime(q):
            continue
        if P*q>2*v.bit_length() or q>v:
            break
        P*=q
        if len(split_primes(q*q-1))<=12+2*box(q,v):
            p,selected_P=q,P
    assert p
    lo=isqrt(isqrt(p**3))
    s=max(5,lo+int(lo**4<p**3))
    return p,selected_P,s


def right_hnf(g):
    a,b,c,d=g
    return 4*a,6*b,4*c,6*d


def native(M):
    a,b,c,d=M
    assert (a-d)%2==(b+c)%2==0
    return ((a-d)//2)**2+((b+c)//2)**2


def combine(residues,moduli):
    x,N=0,1
    for a,m in zip(residues,moduli):
        x+=N*((a-x)*pow(N,-1,m)%m)
        N*=m
    return x


def lift(g,N):
    a0,b0,c0,d0=g
    c=c0 or N
    a=next(a0+N*j for j in range(c+1) if gcd(a0+N*j,c)==1)
    if c==1:
        b0x,d0x=-1,0
    else:
        d0x=pow(a,-1,c)
        b0x=(a*d0x-1)//c
    j=(d0x*(b0-b0x)-b0x*(d0-d0x))%N
    out=(a,b0x+j*a,c,d0x+j*c)
    assert determinant(out)==1 and tuple(x%N for x in out)==g
    return out


def central(M,N,X,H):
    a,b,c,d=M
    ux,uy=(a-d)//2,(b+c)//2
    dx,dy=N*c//2,N*d//2
    AA=dx*dx+dy*dy
    BB=2*(ux*dx+uy*dy)
    CC=ux*ux+uy*uy
    goal=X+(H+2)//3
    t=max(0,(-BB+isqrt(BB*BB+4*AA*(goal-CC)))//(2*AA))
    def at(j):
        return (ux+dx*j)**2+(uy+dy*j)**2
    while at(t)<goal:
        t+=1
    while t and at(t-1)>=goal:
        t-=1
    out=(a+t*N*c,b+t*N*d,c,d)
    m=native(out)
    assert determinant(out)==24 and m==at(t)
    assert H<=3*(m-X)<=2*H
    # R'(Y) >= 1/(3X) on the literal ring, so middle-third
    # distance exceeds the total four-disk radius H/(100X).
    assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
    return out,m


X,H,v=17**98304,17**65536,17**768
assert v**128==X and H**3==X**2
p,P,s=prefix(v)
assert (p,P,s)==(17,1105,9)
primes=split_primes(p)
moduli=(216,*primes)
N=prod(moduli)
norm=prod(1/(1-F(2,q)) for q in primes)
for alpha,seed in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    assert determinant(seed)==1 and native(right_hnf(seed))%216==alpha
    for desired in ((0,0,0),(0,1,0)):
        residues=[seed]
        for q,S in zip(primes,desired):
            residues.append(next(g for g in grids(q,1) if kernel_state(right_hnf(g),q)==S))
        full=tuple(combine(column,moduli) for column in zip(*residues))
        M,m=central(right_hnf(lift(full,N)),N,X,H)
        assert m%216==alpha and m.bit_length()==401814
        states=tuple(kernel_state(M,q) for q in primes)
        assert states==desired
        rr,ee=zip(*(table(q,S) for q,S in zip(primes,states)))
        value=norm*rr[0]*(prod(rr[1:])-prod(ee[1:]))
        if desired==(0,1,0):
            assert value==-F(4981,59400)
        else:
            assert value>=norm/p**2
        print("native",alpha,states,"m bits",m.bit_length(),"weight",value)

assert F(1,2)+6*F(1,3)-F(11,2)*F(3,8)==F(7,16)
assert F(2,3)-F(7,16)==F(11,48)
assert F(1,3)-F(29,128)==F(41,384)
assert F(4,3)*2<F(3)
assert F(2,9)+F(11,9)==F(13,9)
print("same-level far margin, b=5 growth, nodal widths and reciprocal exponents")
