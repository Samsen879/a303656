from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod


def vp(x,p):
    assert x
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def legal(x,p,e):
    r=x%p**e
    if not r:
        return True
    v=vp(r,p)
    return (v+1==e or (r>>v)%4==1) if p==2 else v%2==0


def passes(a,c,d,E):
    return all(legal(a-pow(3,c,p**e)-pow(5,d,p**e),p,e)
               for p,e in E.items())


def crt(pairs):
    M=prod(m for m,b in pairs)
    return sum(b*(M//m)*pow(M//m,-1,m) for m,b in pairs)%M


def s5(D,p):
    s,m=0,p
    while pow(5,D,m)==1:
        s+=1
        m*=p
    return s


def compress(a,c,d,small,marked):
    assert not (small.keys() & marked.keys())
    E={**small,**marked}
    assert passes(a,c,d,E)
    D0=lcm(2,*(p-1 for p in small if p!=2))
    phi=prod((p-1)*p**(e-1) for p,e in marked.items())
    D=lcm(D0,phi)
    s0={p:s5(D0,p) for p in small}
    s={p:s0[p]+vp(D//D0,p) for p in small}
    assert all(s5(D,p)==k for p,k in s.items())
    K=prod((p-1)*p**(k-1) for p,k in s0.items() if p!=3)
    P=K*D
    J=prod(p**k for p,k in s.items())
    R=prod(p**e for p,e in marked.items())
    assert P%phi==0
    assert P%prod((p-1)*p**(k-1) for p,k in s.items() if p!=3)==0
    v=s.get(3,0)
    c0=c if c<v else v+(c-v)%P
    d0=d%D
    assert pow(3,c0,J*R)==pow(3,c,J*R)
    assert pow(5,d0,J*R)==pow(5,d,J*R)
    digits=[]
    for p,e in small.items():
        if e<=s[p]:
            continue
        k=min(e,s[p]+2)
        m=p**k
        for t in range(p*p):
            z=(a-pow(3,c0,m)-pow(5,d0+D*t,m))%m
            decided=z and (p!=2 or vp(z,2)+2<=k)
            if legal(z,p,k) and (e==k or decided):
                digits.append((p*p,t))
                break
        else:
            raise AssertionError((p,e,s[p]))
    d1=d0+D*crt(digits)
    assert pow(5,d1,R)==pow(5,d,R)
    assert passes(a,c0,d1,E)
    assert c0<s.get(3,0)+K*D and d1<D*prod(p*p for p in small)
    return c0,d1,K,D


def powers(b,X):
    a=[1]
    while a[-1]*b<=X:
        a.append(a[-1]*b)
    return a


def labels(X):
    return sorted({x+y for x,y in product(powers(3,X),powers(5,X)) if x+y<=X})


def first(S,rows):
    return next((h for h in S if all(legal(a-h,p,e) for p,e,a in rows)),0)


def compressor_test():
    small={2:17,3:12,7:8}
    marked={11:4,19:2}
    E={**small,**marked}
    c,d=10**11+17,10**11+31
    # The genuine endpoint is H=3**c+5**d. Use the class of H+1**2.
    pairs=[(p**e,(pow(3,c,p**e)+pow(5,d,p**e)+1)%p**e)
           for p,e in E.items()]
    a=crt(pairs)
    c0,d0,K,D=compress(a,c,d,small,marked)
    assert c0<c and d0<d and K==24
    for c,d in ((0,3),(1,15),(2,1),(24,81)):
        H=3**c+5**d
        for a in (H,H+1,H+5,H+3**6):
            if passes(a,c,d,E):
                x,y,_,_=compress(a,c,d,small,marked)
                assert passes(a,x,y,E)
    print('compressed exponents',c0,d0,'period multipliers',K,D)


def branch_test():
    S=labels(128)
    base=[(2,4,0),(3,2,2)]
    h0=first(S,base)
    assert h0==6
    choices=Counter()
    joint=0
    for a in range(121):
        if legal(a-h0,11,2):
            continue
        h1=first(S,base+[(11,2,a)])
        assert h1 in (28,126)
        choices[h1]+=1
        joint+=sum(not legal(b-h1,19,2) for b in range(361))
    assert choices=={28:1,126:9} and joint==180
    assert F(joint,121*361)<F(1,11*19)
    # A falsely frozen second label reuses the same prime.
    same=sum(not legal(a-6,11,2) and not legal(a-28,11,2)
             for a in range(121))
    assert same==9
    for H,a,b,n,x,y,h1 in (
        (126,28,47,7528020388400,1820215,2053007,28),
        (128,17,145,13833696499904,2660424,2599200,126),
    ):
        rows=base+[(11,2,a),(19,2,b)]
        assert n==H+x*x+y*y and H in S
        assert all(n%p**e==r for p,e,r in rows)
        assert first(S,base+[(11,2,a)])==h1 and first(S,rows)==H
    print('adapted second labels',sorted(choices.items()),
          'joint probability',F(joint,121*361),'same-prime double hit',F(same,121))


def path_test():
    H,n=32,4330288803465257
    assert n==H+64711356**2+11946933**2
    S=labels(H)
    shown=[(3,4,41)]
    unseen=[(7,2,3),(11,2,17),(19,2,23)]
    assert all(n%p**e==a for p,e,a in shown+unseen)
    assert first(S,shown+unseen)==H
    path=[]
    Q=1
    while Q<200:
        h=first(S,shown)
        assert 0<h<H
        p,e,a=next(r for r in unseen if not legal(r[2]-h,r[0],r[1]))
        r=(p,e,a)
        unseen.remove(r)
        shown.append(r)
        Q*=p**(e//2)
        path.append((h,p,Q))
    assert path==[(4,19,19),(6,11,209)] and first(S,shown)==10
    print('root budget 200, actual stopped path',path)


if __name__=='__main__':
    compressor_test()
    branch_test()
    path_test()
