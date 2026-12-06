from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm


def cyc(b, m):
    a = [1]
    while a[-1]*b % m != 1:
        a.append(a[-1]*b % m)
    return a


def bad(a, h, p, e):
    r = (a-h) % p**e
    if not r:
        return False
    v = 0
    while r%p == 0:
        r //= p
        v += 1
    return v%2 == 1


def t3(a, x):
    return 1 if a == x else 0 if (a-x)%3 == 0 and (a-x)%9 else 4


def periodic():
    assert [len(cyc(b,m)) for b,m in
            ((5,27),(3,7),(5,7),(3,19),(5,19))] == [18,6,6,18,9]
    assert [pow(b,k,p*p) for p,b,k in
            ((3,5,2),(7,3,6),(7,5,6),(19,3,18),(19,5,9))] == [
                7,43,43,343,115]
    S = [(pow(5,d,27),(pow(3,c,7)+pow(5,d,7))%7,
          (pow(3,c,19)+pow(5,d,19))%19)
         for c,d in product(range(18),repeat=2)]
    tab = {}
    for a,b in product(range(27),range(7)):
        T = [0]*19
        for x,y,z in S:
            T[z] += t3(a,x)*(1 if y==b else 8)
        z = max(range(19),key=T.__getitem__)
        tab[a,b] = (20*sum(T)-19*T[z],a,b,z,sum(T),T[z])
    Q = 18**2*4*8*20
    for H in range(27):
        legal = [v for (a,b),v in tab.items() if not bad(a,H,3,3)]
        best = min(legal)
        assert min(v[-2] for v in legal)==5535
        assert best[0]==103860
        assert all(v[-2:]==(5535,360) for v in legal if v[0]==best[0])
        assert min(v[0] for v in legal if v[2]==0)==(
            103993 if H%9==1 else 103860)
    assert tab[1,2]==(103860,1,2,0,5535,360)
    assert tab[4,0]==(103860,4,0,0,5535,360)
    exact = Fraction(103860,Q)
    sep = Fraction(205,384)*Fraction(341,360)
    assert (exact,sep-exact)==(Fraction(577,1152),Fraction(133,27648))
    print('all 27 phases optimum',exact,'product gap',sep-exact)
    print('7-low-zero penalty at H=1 mod 9',Fraction(133,Q))


    # Mutation: average the third ternary digit before joining to row 19.
    predict = []
    for a in range(9):
        if bad(a,1,3,2):
            continue
        T = [0]*19
        for x,y,z in S:
            x %= 9
            k = 3 if x==a else 0 if (x-a)%3==0 else 4
            T[z] += k*(1 if y==0 else 8)
        predict.append(20*sum(T)-19*max(T))
    assert min(predict)==104259
    print('premature average overstates the locked floor by',Fraction(266,Q))


def scale(x,p,t,e):
    if x:
        return 0 if bad(x,0,p,t) else p**(e-t)
    # Literal count of admissible residues in one high-digit fibre.
    return sum(not bad(j*p**t,0,p,e) for j in range(p**(e-t)))


def literal(H,R):
    # Enumerate the full native three-row periods independently.
    a,b,z = R
    assert all(not bad(r,H,p,e) for r,p,e in zip(R,(3,7,19),(4,2,2)))
    C = [cyc(3,m) for m in (49,361)]
    D = [cyc(5,m) for m in (81,49,361)]
    nc,nd = lcm(*map(len,C)),lcm(*map(len,D))
    assert (nc,nd)==(2394,7182)
    X = [[(C[0][c%len(C[0])],C[1][c%len(C[1])])
          for c in range(i,nc,18)] for i in range(18)]
    V = [[not bad(r,i,p,2) for i in range(p*p)]
         for r,p in ((b,7),(z,19))]
    got = [[0]*18 for _ in range(18)]
    for d in range(nd):
        w,y,q = (A[d%len(A)] for A in D)
        if bad(a,w,3,4):
            continue
        L,M = V
        for i,Y in enumerate(X):
            got[i][d%18] += sum(L[(x+y)%49] and M[(u+q)%361] for x,u in Y)
    den = 3*7*19
    for i,j in product(range(18),repeat=2):
        cap = scale((a-pow(5,j,27))%27,3,3,4)
        cap *= scale((b-pow(3,i,7)-pow(5,j,7))%7,7,1,2)
        cap *= scale((z-pow(3,i,19)-pow(5,j,19))%19,19,1,2)
        assert got[i][j]*den==cap*(nc//18)*(nd//18)
    return Fraction(sum(map(sum,got)),nc*nd)


def outer11():
    a,b = cyc(3,121),cyc(5,121)
    assert (len(a),len(b))==(5,55) and gcd(55,18)==1
    U = Counter((x+y)%11 for x,y in product(cyc(3,11),cyc(5,11)))
    assert max(U.values())==3
    assert pow(5,5,121)==100
    assert Fraction(205,384)*(1-Fraction(11,12)*Fraction(3,25))==Fraction(3649,7680)
    T = Counter((x+y)%121 for x,y in product(a,b))
    assert set(T)=={r for r in range(121) if r%11}
    for r in T:
        m = 2 if r%11 in (1,3,4,5,9) else 3
        L = sum(v for h,v in T.items() if h%11==r%11)
        assert (L,T[r])==(11*m,m)
        assert Fraction(9*L+T[r],101*275)==Fraction(4*m,1111)


def endpoint():
    H = 3**4+5**0
    R = [(3,4,1),(7,2,2),(19,2,0),(11,2,1),(23,2,25),(31,2,37),
         (43,2,51),(47,2,57),(59,2,73),(67,2,93),(71,2,103)]
    x,y = 7316953353126923406058909119969,107961108703965347427685905705
    n = H+x*x+y*y
    assert n==53549461972827917314389303803655275505915500916452228186108068
    for p,e,a in R:
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
        assert n%p**e==a and not bad(n,H,p,e)
    S = {3**c+5**d for c in range(H.bit_length()) for d in range(H.bit_length())
         if 3**c+5**d<H}
    assert len(S)==11
    assert all(any(bad(n,h,p,e) for p,e,a in R) for h in S)
    assert bad(28,H,3,4) and not bad(1,H,3,4)
    return n


if __name__=='__main__':
    periodic()
    assert [pow(5,d,27) for d in (0,6,12)]==[1,19,10]
    assert [(1+pow(5,d,19))%19 for d in (0,6,12)]==[2,8,12]
    finite = literal(82,(1,2,0)),literal(706,(58,0,0))
    assert finite==(Fraction(1819,3591),)*2
    print('literal finite survivors',*finite)
    outer11()
    print('11 corrections 8/1111 and 12/1111')
    print('exact minimum 82 at',endpoint())
