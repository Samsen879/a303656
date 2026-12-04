"""Original Brun derivatives and exact paired Gap-24 controls."""
from fractions import Fraction as F
from itertools import product
from math import factorial,gcd,isqrt,prod


v=2**15
ell=1+v.bit_length()
r=109
Y=ell*(1+ell.bit_length())


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def box(p):
    j=0
    while p*p<=v:
        p*=p
        j+=1
    return j


primes=[p for p in range(5,v+1,4) if prime(p)]
L=[]
P=1
for p in primes:
    if P*p>2*(ell-1):
        break
    P*=p
    if sum(prime(s) for s in range(5,p*p,4))<=12+2*box(p):
        L=[q for q in primes if q<=p]
qs=[p for p in primes if p>v//2][:3]
assert L==[5] and r in primes and Y<=r<=ell**6//2
assert box(r)>0 and all(box(q)==0 for q in qs)
assert 5*r<ell**7 and max(qs)*5*r<=v**29
boxes={j:[p for p in primes if box(p)==j] for j in {box(p) for p in primes}}
assert len(boxes[box(5)])<=12+2*box(5)
x={p:F(2,p) for p in primes}


def W(changes=None):
    changes=changes or {}
    uv=[]
    for j,ps in boxes.items():
        K=12+2*j
        coeff=[1]+[0]*(K+1)
        denominator=1
        for p in ps:
            z=changes.get(p,x[p])
            m,n=z.numerator,z.denominator
            for k in range(K+1,0,-1):
                coeff[k]=n*coeff[k]+m*coeff[k-1]
            coeff[0]*=n
            denominator*=n
        uv.append((F(sum((-1)**i*coeff[i] for i in range(K+1)),denominator),
                   F(coeff[K+1],denominator)))
    return prod(U for U,V in uv)-sum(V*prod(U for k,(U,_) in enumerate(uv) if k!=j)
                                     for j,(_,V) in enumerate(uv))


a_v=W()
d_r_value=W({r:x[r]+1})
d_r=d_r_value-a_v
assert a_v>0 and d_r<0
assert W({5:F(1)})==W({5:F(1),r:x[r]+1})==0
d_rq={}
for q in qs:
    d_rq[q]=W({r:x[r]+1,q:x[q]+1})-d_r_value-W({q:x[q]+1})+a_v
    defect=W({r:x[r]+1,q:F(1)})-W({q:F(1)})
    assert defect==d_r+(1-x[q])*d_rq[q]
    assert 0<d_rq[q]<F(3,2)*(-d_r)
assert 150*(2*F(3**13,factorial(13))+F(3**12,factorial(12)))<F(1,4)
print("literal top-box specialization and exact derivative ratios at",qs)


def det(M):
    a,b,c,d=M
    return a*d-b*c


def mul(M,G,p):
    a,b,c,d=M
    e,f,g,h=G
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)


def right(g):
    a,b,c,d=g
    return (4*a,6*b,4*c,6*d)


def physical(M):
    a,b,c,d=M
    assert (a-d)%2==(b+c)%2==0
    return ((a-d)//2)**2+((b+c)//2)**2


tracked=(5,r,*qs)
imag={p:next(i for i in range(p) if i*i%p==p-1) for p in tracked}


def local(M,p):
    a,b,c,d=M
    i=imag[p]
    S=sum((c+s*f*b+i*(s*d-f*a))%p==0 for s,f in product((-1,1),repeat=2))
    kp=F((p-2)*S,p-1)-F(4*(p-2),p*p-1)
    km=F(S,p-1)-int(S==2)-F(2,p*(p-1))
    return S,kp,km


def residue(p,state):
    i=imag[p]
    C=(1,1,i,-i)
    ci=tuple(u*pow(det(C),-1,p)%p for u in (-i,-1,-i,1))
    c=next(a for a in range(1,p) if (24+a)%p)
    A=((1,1,c,24+c),(1,1,0,24),(1,0,0,24))[state]
    M=mul(mul(C,A,p),ci,p)
    g=mul(M,(pow(4,-1,p),0,0,pow(6,-1,p)),p)
    assert local(right(g),p)[0]==state and det(g)%p==1
    return g


moduli=(216,*tracked)
N=prod(moduli)


def combine(column):
    x,n=0,1
    for b,p in zip(column,moduli):
        x+=n*((b-x)*pow(n,-1,p)%p)
        n*=p
    return x


def lift(g):
    a0,b0,c0,d0=g
    c=c0 or N
    a=next(a0+j*N for j in range(c+1) if gcd(a0+j*N,c)==1)
    d=pow(a,-1,c) if c>1 else 0
    b=(a*d-1)//c
    j=(d*(b0-b)-b*(d0-d))%N
    out=(a,b+j*a,c,d+j*c)
    assert det(out)==1 and tuple(e%N for e in out)==g
    return out


def y(p):
    return F(p+1,2*p-1)


X,H=2**1920,2**1280
assert v**128==X and H**3==X**2
Z=F(X,3)+F(7,10)
for phase,seed in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    assert det(seed)==1 and physical(right(seed))%216==phase
    for state in (0,1):
        g=tuple(combine(col) for col in zip(seed,residue(5,1),residue(r,2),
                                            *(residue(q,state) for q in qs)))
        a,b,c,d=right(lift(g))
        ux,uy=(a-d)//2,(b+c)//2
        dx,dy=N*c//2,N*d//2
        A,B,C=dx*dx+dy*dy,2*(ux*dx+uy*dy),ux*ux+uy*uy
        goal=(Z+F(H,3)).__ceil__()
        t=(isqrt(B*B+4*A*(goal-C))-B)//(2*A)
        while physical((a+N*t*c,b+N*t*d,c,d))<goal:
            t+=1
        M=(a+N*t*c,b+N*t*d,c,d)
        m=physical(M)
        assert det(M)==24 and m%216==phase and Z+F(H,3)<=m<=Z+F(2*H,3)
        assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
        states={p:local(M,p) for p in tracked}
        assert tuple(states[p][0] for p in tracked)==(1,2,state,state,state)
        assert m*(m+24)%r**2==0
        z={q:y(q)*states[q][1] for q in qs}
        w=y(r)*states[r][2]
        # Evaluate the original polynomial with all degrees above one in q excluded.
        frozen={5:y(5)}
        with_r=frozen|{r:x[r]+w}
        base=W(with_r)-W(frozen)
        added=0
        for q in qs:
            added+=W(with_r|{q:x[q]+z[q]})-W(with_r)-W(frozen|{q:x[q]+z[q]})+W(frozen)
        paired=(1-y(5))/(1-x[5])*w*(d_r+sum(d_rq[q]*z[q] for q in qs))
        assert base+added==paired
        assert (paired>0 if state==0 else paired<0)
        print("native phase",phase,"top states",state,state,state,
              "signed pair",1 if paired>0 else -1)
print("exact original polynomial and both physical endpoints verified")
