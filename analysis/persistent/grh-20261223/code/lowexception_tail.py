# Replay here: python3 -I -B -S code/lowexception_tail.py
# Uniform charges when the common order D is smooth and large.
from fractions import Fraction as F
from math import isqrt,prod
P=[n for n in range(3,242,2) if all(n%i for i in range(3,isqrt(n)+1,2))]
Q=[n for n in P if n>=37]
M=(0,10,16)
U=64
V=1<<360
S=10**30
def ceil(x):
    return -(-x.numerator//x.denominator)
def dyad(e):
    return F(2)**e
def reciprocal(p,a):
    # Round p^(-a/3) up to a multiple of 1/V.
    if a==3:return -(-V//p)
    l,h=0,V
    t=p**a
    while h-l>1:
        j=(h+l)//2
        if t*j**3>=V**3:h=j
        else:l=j
    assert t*l**3<V**3<=t*h**3
    return h
def mass(a,r):
    T=[V]+[0]*(255*U+1)
    beta=prod(F(p-1,p) for p in P[:r])
    out={}
    for m,p in enumerate(P):
        c=F(p,p-1) if m<r else F(1)
        w=reciprocal(p,a)
        h=[-(-w*T[0]//(V-w))]
        k=(p**U).bit_length()
        for i in range(1,len(T)):
            n=max(0,i-k)
            h.append((w*(T[n]+h[n])+V-1)//V)
        if p>=37:
            out[p]=[ceil(v*c*beta) for v in h[1::U]]
            assert len(out[p])==256
            assert all(x>=y>0 for x,y in zip(out[p],out[p][1:]))
        z=c*(F(4,3) if p<=31 else F(2))
        n,d=z.numerator,z.denominator
        T=[x+(n*y+d-1)//d for x,y in zip(T,h)]
    return out
def total():
    L=mass(3,0)
    R=mass(2,0)
    T={m:mass(5,m) for m in M}
    A={}
    for q in Q:
        for b in range(18,255):
            scale=F(105,8*V) if b<30 else F(2081,200*V)
            A[q,b]=min((scale*((1<<254)*T[m][q][b]+(dyad(m) if m else F(1,2))*R[q][b]),m) for m in M)
    return L,A
def head(z):
    return dyad(z)*F(1347+347*max(z,0),1000) if z>=-4 else F(0)
def tier(r,L,A):
    h=dyad(-r)
    cutoff={};wage={};glob=slots=F(0);pick={}
    for q in Q:
        d=next(b for b in range(18,255) if A[q,b][0]<=h)
        cutoff[q]=d
        glob+=A[q,d][0];pick[q]=A[q,d][1]
        z=-5;old=F(0)
        for b in range(18,d):
            cost=F(5*L[q][b],V)
            while cost*head(z+1)<=h:
                z+=1
            now=head(z)
            assert old<=now and cost*now<=h and z<254
            wage[q,b]=z
            slots+=cost*(now-old)
            old=now
    return cutoff,wage,glob,slots,pick
def support():
    # Test all products up to 2^13 with primes <=241 against the majorants at b<=12.
    tests=0
    for a,m in [(3,0),(2,0),(5,0),(5,10),(5,16)]:
        H=mass(a,m)
        rows={q:[F(0)]*13 for q in Q}
        for D in range(37,1<<13,2):
            v=D;d=[]
            for p in P:
                if v%p==0:d.append(p)
                while v%p==0:v//=p
                if v==1:break
            if v>1 or not d or d[-1]<37:continue
            beta=prod(F(t-1,t) for t in P[:m] if D%t)
            g=prod((F(4,3) if p<=31 else F(2)) for p in d[:-1])
            x=reciprocal(D,a)-1
            value=beta*g*F(x,V)
            for b in range(D.bit_length()):
                rows[d[-1]][b]+=value
                tests+=1
        for q in Q:
            for b,z in enumerate(rows[q]):
                assert z*V<=H[q][b]
    return tests
def show(L,A):
    print("precision",U,V,S)
    print("sample",support())
    for r in [18,20,22,24,28,32]:
        C,Z,g,s,F1=tier(r,L,A)
        print("budget",r,ceil(g*S),ceil(s*S),ceil((g+s)*S),max(C.values()))
        print("bits",r,*range(46,226,8))
        for l,h in [(37,37),(37,97),(101,149),(151,199),(211,241),(37,241)]:
            qs=[q for q in Q if l<=q<=h]
            print("block",r,l,h,max(C[q] for q in qs),
                  *(min(Z.get((q,b),999) for q in qs) for b in range(46,226,8)))
        if r==22:
            for q in Q:
                print("tier",q,C[q],F1[q],*(Z[q,b] for b in range(18,C[q])))
    for b in [200,210,215,220,222,224,226,228,230,232,238,245,250]:
        print("all",b,ceil(sum(A[q,b][0] for q in Q)*S))
    print("mass",*(sum(L[q][b] for q in Q) for b in range(256)))
if __name__=="__main__":
    assert __debug__
    show(*total())
