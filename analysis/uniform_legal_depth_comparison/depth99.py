from fractions import Fraction as F
from itertools import product


def vp(x,p,e):
    if x%p**e==0:
        return e
    j=0
    while x%p==0:
        x//=p
        j+=1
    return j


def good(x,p,e):
    j=vp(x,p,e)
    return j==e or j%2==0


def counts(p,e):
    Q=p**e
    allowed=[good(a,p,e) for a in range(Q)]
    pool=[a for a in range(Q) if allowed[a]]

    def corr(d):
        return sum(allowed[(a-d)%Q] for a in pool)

    C=[corr(p**k) for k in range(e+1)]
    assert C==[corr(2*p**k) for k in range(e+1)]
    return len(pool),C


def laws():
    for p in (3,7,11):
        depths=(0,2,4,6) if p!=11 else (0,2,4)
        stats={e:counts(p,e) for e in depths}
        U,D=p*p-p,p*p-2*p
        A,B=stats[2][0],stats[2][1][0]
        assert (A,B)==(U+1,D+2)
        prev=None
        for e in depths[1:]:
            legal,C=stats[e]
            low,deep=stats[e-2]
            mass=F(low,p**(e-2))
            eps=1-mass
            assert F(legal,p**(e-2))==U+mass
            for k,c in enumerate(C):
                if k==0:
                    expect=D+2*mass
                elif k==1:
                    expect=U
                else:
                    expect=U+F(deep[k-2],p**(e-2))
                assert F(c,p**(e-2))==expect
            if prev is not None:
                oldA,oldC=prev
                L=F(2*eps*(p-1),B*(B-2*eps))
                R=F(2*eps*U,B*(B-2*eps))
                gaps=[F(C[k],C[0])-F(stats[2][1][min(k,2)],B)
                      for k in range(1,e+1)]
                assert (min(gaps),max(gaps))==(L,R)
                for k in range(1,e+1):
                    j=min(k,e-2)
                    assert F(C[k],C[0])>F(oldC[j],oldC[0])
                    raw=F(C[k],legal)-F(oldC[j],oldA)
                    assert (raw>0 if k<e-2 and k%2
                            else raw==0 if k==e else raw<0)
                assert F(C[0],legal)<F(oldC[0],oldA)
            prev=legal,C


def orbit(b,mods,start=0):
    out=[]
    head=tuple(pow(b,start,m) for m in mods)
    x=head
    while not out or x!=head:
        out.append(x)
        x=tuple(b*y%m for y,m in zip(x,mods))
    return out


def literal(H,E):
    # Fixed deterministic 11-row 2, uniform outer rows at 7 and 3.
    assert good(2-H,11,2)
    A,U=counts(3,E)
    B,V=counts(7,2)
    X=orbit(3,(49,121),E)
    Y=orbit(5,(3**E,49,121))
    assert (len(X),len(Y))==(210,2310*3**(E-2))
    T=[0]*6
    for d,(t,y,z) in enumerate(Y):
        G=U[vp(H-t,3,E)]
        T[d%6]+=G*sum(V[vp(H-x-y,7,2)] for x,u in X
                       if good(2-u-z,11,2))
    area=len(X)*len(Y)
    return F(sum(T),area*U[0]*V[0]),F(sum(T),area*A*B),F(T[0],area*A*B)


def phase_formula(H,E):
    assert pow(3,30,7*11)==pow(5,30,9*7*11)==1
    X,Y=orbit(3,(121,)),orbit(5,(121,))
    assert (len(X),len(Y))==(5,55)
    T11=[(x[0]+y[0])%121 for x,y in product(X,Y)]
    g=F(sum(good(2-z,11,2) for z in T11),275)
    assert g==F(49,55)==min(
        F(sum(good(a-z,11,2) for z in T11),275)
        for a in range(121) if good(a-H,11,2))
    d0=next(d for d in range(6) if pow(5,d,9)==H%9)
    d7=next(d for d in range(6) if pow(5,d,7)==H%7)
    assert (d0,d7)==((0,1) if H==82 else (2,0))
    s=F(3,4)+F(1,4*3**(E-2))
    A,B=6+s,3+2*s
    S=[B/A,6/A,(6+s*s)/A]
    W=F(6,259)
    T=[]
    for d in range(6):
        j=2 if d==d0 else 1 if (d-d0)%2==0 else 0
        T.append(g*S[j]*(1 if d==d7 else 1+W)/6)
    return sum(T)/S[0],sum(T)*F(37,43),T[0]*F(37,43)


def endpoint():
    H,h=106,34
    assert H==3**4+5**2 and h==3**2+5**2
    Q=(9,49,121)
    a,b=1191247,337471
    assert a==H+210**2+1071**2
    assert b==H+126**2+567**2==h+294**2+501**2
    assert all(a%m==b%m==r for m,r in zip(Q,(7,8,2)))
    assert (a%81,b%81)==(61,25)
    assert (a-h)%81==27


if __name__=='__main__':
    laws()
    table={}
    for H,E in product((82,106),(2,4)):
        f=phase_formula(H,E)
        assert literal(H,E)==f
        table[H,E]=f
        print(H,E,'normalized/raw/slice',*f)
    for H in (82,106):
        a,b=table[H,2],table[H,4]
        assert b[0]>a[0] and b[1]<a[1]
    assert table[106,4][2]>table[106,2][2]
    assert table[82,2][0]-table[106,2][0]==F(7,10175)
    assert table[82,4][0]-table[106,4][0]==F(91,83435)
    endpoint()
    print('PASS literal uniform laws, common-tuple phases, true endpoint lifts')
