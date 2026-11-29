from fractions import Fraction as F
from itertools import product
from math import prod, isqrt


def vp(x,p):
    assert x
    j=0
    while x%p==0:
        x//=p
        j+=1
    return j


def legal(x,p,e):
    r=x%p**e
    if r==0:
        return True
    j=vp(r,p)
    if p==2:
        return j+1==e or (r>>j)%4==1
    return j%2==0


def direct(p,e):
    M=p**e
    good=[legal(a,p,e) for a in range(M)]
    allowed=[a for a in range(M) if good[a]]
    return len(allowed),[F(sum(good[(a-p**j)%M] for a in allowed),
                            len(allowed)) for j in range(e+1)]


def sigma(p,e):
    return F(p,p+1)+F(1,(p+1)*p**e)


def lowfactor(p,e):
    return 1-F(p+1,p*((p-1)*p**e+2))


def laws():
    for p,last in ((3,8),(7,6),(11,4)):
        grid={e:direct(p,e) for e in range(2,last+1,2)}
        for e,(A,S) in grid.items():
            assert A==F(p**(e+1)+1,p+1)
            assert S[0]==2-F(p**e,A)
            assert lowfactor(p,e)==F(p-1,p)/S[0]
            for E,(B,T) in grid.items():
                if E<=e:
                    continue
                z=1-sigma(p,E-e)
                assert F(B,p**(E-e))==A-z
                ratio=[T[j]/S[min(e,j)] for j in range(E+1)]
                assert min(ratio)==T[0]/S[0]==ratio[0]
                assert max(ratio)==A/(A-z)==ratio[1]
                assert all(lowfactor(p,e)<=r<=1+F(1,p**(e+1))
                           for r in ratio)
                for j in range(e):
                    assert T[j]==S[j]+z*(S[j]-2*(j%2==0))/(A-z)


def powers(b,H):
    a=[1]
    while b*a[-1]<=H:
        a.append(b*a[-1])
    return a


def lower(H):
    return sorted({x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<H})


def survivors(S,rows):
    return [h for h in S if all(legal(a-h,p,e) for p,e,a in rows)]


def witness(H,rows,n,x,y):
    assert len({p for p,e,a in rows})==len(rows)
    assert all(p==2 or p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
               for p,e,a in rows)
    assert n==H+x*x+y*y and n>H
    assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in rows)
    assert not survivors(lower(H),rows)
    return prod(p**e for p,e,a in rows)


def universal():
    P=tuple(p for p in range(3,44,4)
            if all(p%d for d in range(2,isqrt(p)+1)))
    assert P==(3,7,11,19,23,31,43)
    partial=prod(lowfactor(p,2) for p in P)
    tail=F(24,23)*(F(1,47**3)+F(1,8*47**2))
    assert F(9285,10000)<partial*(1-tail)<partial<F(9287,10000)
    assert lower(3+1)==[2]
    print('sharp universal raw multiplier in (0.9285,0.9287)')


def material():
    H=3**5+5**2
    frozen=[(2,4,0),(7,2,0),(11,2,17)]
    assert H==268 and len(lower(H))==21
    S=survivors(lower(H),frozen)
    assert S==[8,32,86,128,134,152,206]
    assert all((H-h)%3!=0 for h in S)

    def alternatives(e):
        return {a:survivors(S,[(3,e,a)]) for a in range(3**e)
                if legal(a-H,3,e)}

    A,B=alternatives(2),alternatives(4)
    assert len(A)==7 and len(B)==61
    assert A[2]==[128] and min(map(len,A.values()))==1
    assert B[20]==[] and min(map(len,B.values()))==0
    E2=F(sum(map(len,A.values())),len(A))
    E4=F(sum(map(len,B.values())),len(B))
    assert E2==5 and E4==F(287,61)
    assert E4*lowfactor(3,4)==F(14,3)
    assert (E4*lowfactor(3,4))//1==E4//1==4

    deep=frozen+[(3,4,20)]
    extra=frozen+[(3,2,2),(19,2,147)]
    M=witness(H,deep,3106208,36,1762)
    P=witness(H,extra,225941744,470,15024)
    assert (M,P,F(P,M))==(7683984,308213136,F(361,9))
    print('H=268 means',E2,E4,'unbounded floor',4,
          'optimal residue caps',1,0,'moduli',M,P)


def interior():
    H=3**4+5
    frozen=[(2,5,0),(7,2,0),(11,2,17)]
    assert survivors(lower(H),frozen)==[32] and vp(H-32,3)==3
    s2=direct(3,2)[1][2]
    s4=direct(3,4)[1][3]
    s6=direct(3,6)[1][3]
    limit=s4*(1+F(1,3**5))
    assert s2==1 and s4==F(60,61)<s6<limit==F(80,81)
    M=witness(H,frozen+[(3,4,5)],21320096,909,4527)
    assert M==15367968
    print('H=86 raw means',s2,s4,s6,limit,'unique even optimum',4)


if __name__=='__main__':
    laws()
    universal()
    material()
    interior()
