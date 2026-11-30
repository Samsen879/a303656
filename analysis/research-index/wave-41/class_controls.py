"""Independent quaternion arithmetic and binary-form controls."""
from itertools import combinations, product
from math import gcd, isqrt

NORMALS = tuple((1,y,z) for y,z in product((1,-1), repeat=2))
ONE = (1, 0, 0)
C, remainder = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert remainder == 0 and C.bit_length() == 832 and C%48 == 17


def inner(v, w):
    return sum(x*y for x,y in zip(v,w))


def qmul(q, h):
    a,u = q
    b,v = h
    cross = (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
    return a*b-inner(u,v), tuple(a*y+b*x+z for x,y,z in zip(u,v,cross))


def walk(v, start, limit):
    h,w,word = start,v,[]
    for _ in range(limit):
        s,d = divmod(inner(h,w),3)
        assert d == 0
        w = tuple(x-2*s*y for x,y in zip(w,h))
        word.append(h)
        if w == v:
            return word
        [h] = [n for n in NORMALS if n != h and inner(w,n)%3 == 0]
    raise AssertionError("return not found")


def loop(v, word):
    D,L = inner(v,v),len(word)
    assert gcd(*v)==1 and D%12==5 and L%2==0
    P = (1,(0,0,0))
    for h in word:
        P = qmul((0,h),P)
    a,u = P
    i = next(i for i in range(3) if v[i])
    b,r = divmod(u[i],v[i])
    assert r==0 and u==tuple(b*x for x in v)
    assert a*a+D*b*b==3**L and (a%2,a%3!=0,b%3!=0,b%4)==(1,True,True,0)
    S = 3**(L//2)
    parts = [(S-a)//2,(S+a)//2]
    assert min(parts)>0 and gcd(*parts)==1
    factors = [gcd(D,pow(t,D.bit_length(),D)) for t in parts]
    assert factors[0]*factors[1]==D and gcd(*factors)==1
    for c,t in zip(factors,parts):
        assert t%c==0 and isqrt(t//c)**2==t//c and c%4==S%4
    for h in word:
        quotients = []
        for n in NORMALS:
            x,y = qmul(P,(0,n))
            if all(z%3==0 for z in (x,*y)):
                quotients.append((n,(-x//3,tuple(-z//3 for z in y))))
        [(got,P)] = quotients
        assert got==h
    assert P in ((1,(0,0,0)),(-1,(0,0,0)))
    return tuple(sorted(factors))


def extended_gcd(a,b):
    r,s = (1,0),(0,1)
    while b:
        q = a//b
        a,b = b,a-q*b
        r,s = s,(r[0]-q*s[0],r[1]-q*s[1])
    if a<0:
        a,r = -a,(-r[0],-r[1])
    return a,*r


def group(K):
    def reduce(a,b,c):
        assert b*b-4*a*c==-4*K
        while True:
            n=(a-b)//(2*a)
            a,b,c=a,b+2*a*n,c+b*n+a*n*n
            if a<=c:
                return a,abs(b) if a==c else b,c
            a,b,c=c,-b,a

    def mul(f,g):
        a,r,_=f
        b,s,_=g
        r,s=r//2,s//2
        lattice=((a*b,0),(a*s,a),(b*r,b),(r*s-K,r+s))
        index=gcd(*(u*y-x*v for (u,v),(x,y) in combinations(lattice,2)))
        x,d=0,0
        for u,v in lattice:
            D,j,k=extended_gcd(d,v)
            x,d=j*x+k*u,D
        A,Q=divmod(index,d*d)
        assert Q==x%d==0
        B=2*(x//d)
        Z,R=divmod(B*B+4*K,4*A)
        assert R==0
        return reduce(A,B,Z)
    return reduce,mul


def order(D, j, limit=1000):
    K=D*4**j
    red,mul=group(K)
    P=red(3,2,(1+K)//3)
    x=(1,0,K)
    for i in range(1,limit+1):
        x=mul(x,P)
        if x==(1,0,K):
            return i
    raise AssertionError("class order not found")


def independent_controls():
    expected={737:(10,(11,67)),161:(16,(1,161)),593:(48,(1,593)),425:(24,None)}
    for v in ((2,2,27),(1,4,12),(8,23,0),(0,8,19),(1,10,18)):
        D=inner(v,v)
        L,factors=expected[D]
        [h,g]=[n for n in NORMALS if inner(v,n)%3==0]
        direct=[walk(v,n,L) for n in (h,g)]
        assert [len(w) for w in direct]==[L,L] and order(D,1)==L
        f1,f2=(loop(v,w) for w in direct)
        assert f1==f2 and (factors is None or f1==factors)
        print("loop controls",D,v,L,f1)
    assert 161%49==14 and 8**2+23**2==593
    for D,tower in ((17,[4,8,8,8,8,16]),(737,[10,10,10,10,20,40])):
        assert [order(D,j) for j in range(6)]==tower
        print("conductor tower",D,tower)
    for D in (17,737,C):
        red,mul=group(4*D)
        S=red(8,-4,(D+1)//2)
        T=red(4,0,D)
        unit=(1,0,4*D)
        assert mul(S,S)==T and T!=unit and mul(T,T)==unit
    print("literal S^2=T, T^2=1 (index-of-lattice calculation by minors)")


if __name__ == "__main__":
    independent_controls()
