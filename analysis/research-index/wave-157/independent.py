from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, gcd, lcm, prod


def factors(n):
    q=2
    found=[]
    while q*q<=n:
        e=0
        while n%q==0:
            n//=q
            e+=1
        if e:
            found.append((q,e))
        q+=1
    if n>1:
        found.append((n,1))
    return found


@lru_cache(None)
def atom(n):
    A=Fraction(1)
    ps=[p for p,_ in factors(n)]
    for bits in product((0,1),repeat=len(ps)):
        d=n//prod(p for p,b in zip(ps,bits) if b)
        G=gcd(9**d-1,25**d-1)
        A=A/G if sum(bits)%2 else A*G
    assert A.denominator==1
    return A.numerator


def order(a,m,phi):
    q=phi
    for p,_ in factors(phi):
        while q%p==0 and pow(a,q//p,m)==1:
            q//=p
    return q


def atoms_check():
    assert [atom(n) for n in (3,21,135)]==[7,301,271*541]
    for p in (7,271,541):
        orders=[]
        for e in (1,2,3):
            q=p**e
            r=lcm(*(order(a,q,(p-1)*p**(e-1)) for a in (9,25)))
            orders.append(r)
        assert orders[1]==orders[0]*p and orders[2]==orders[1]*p
    for u,w in ((-5,9),(10,9)):
        assert (pow(9,u,271)*pow(25,w,271))%271==1
        assert (pow(9,u,271**2)*pow(25,w,271**2))%271**2!=1
    print("1738: independent Möbius A3,A21,A135", [atom(n) for n in (3,21,135)])


def ratios():
    def norm(n,N):
        # Determinant of multiplication by n^N-(1+x)^N in Z[x]/(x^N-1).
        coeff=[-comb(N,j) for j in range(N)]
        coeff[0]+=n**N-1
        a=[[coeff[(i-j)%N] for j in range(N)] for i in range(N)]
        scale=sign=1
        for k in range(N-1):
            sel=next((i for i in range(k,N) if a[i][k]),None)
            if sel is None:
                return 0
            if sel!=k:
                a[k],a[sel]=a[sel],a[k]
                sign=-sign
            p=a[k][k]
            for i in range(k+1,N):
                for j in range(k+1,N):
                    a[i][j],r=divmod(p*a[i][j]-a[i][k]*a[k][j],scale)
                    assert not r
                a[i][k]=0
            scale=p
        return sign*a[-1][-1]

    expected=[(2015,[1981,1309],[1,1]),(6551,[6517,5845],[3,1]),(17135,[17101,16429],[2,1])]
    for n,rs,vs in expected:
        found=[n-9**i-25**j for i,j in product(range(3),repeat=2)
               if (n-9**i-25**j)%7==0]
        assert found==rs and all(v>0 for v in found)
        def valuation(v):
            e=0
            while v%7==0:
                e+=1
                v//=7
            return e
        assert [valuation(v) for v in found]==vs
        assert norm(n,3)==(n**3-8)*(n**3+1)**2
    assert gcd(atom(3),norm(2015,3)**2)==7
    for p,N in ((7,3),(11,5),(19,9),(31,15)):
        H={x for x in range(1,p) if pow(x,N,p)==1}
        assert len(H)==N
        hits={(x+y)%p for x,y in product(H,repeat=2)}
        assert {n for n in range(p) if norm(n,N)%p==0}==hits
    p=271
    h={pow(9,k,p) for k in range(15)}
    k={pow(25,i,p) for i in range(27)}
    ratios={y*pow(x,-1,p)%p for x,y in product(h,k)}
    assert len(ratios)==135
    for n,want in ((71,1),(179,3)):
        reads=[(n*pow(1+t,-1,p)%p,n*t*pow(1+t,-1,p)%p) for t in ratios]
        assert sum(x in h and y in k for x,y in reads)==want
    print("1739: norm determinants at four levels and ordinary actual valuation controls",expected)


def corridor():
    D=8721
    ds=[d for d in range(1,D+1) if D%d==0]
    K={d:8*d*prod(p-1 for p,_ in factors(d))//prod(p for p,_ in factors(d)) for d in ds}
    assert len(ds)==16 and K[D]==41472
    W={}
    for d in ds:
        P=Fraction(1)
        primes=[p for p,_ in factors(d)]
        for bs in product((0,1),repeat=len(primes)):
            q=d//prod(p for b,p in zip(bs,primes) if b)
            term=3**(8*q)+1
            P=P/term if sum(bs)%2 else P*term
        assert P.denominator==1
        W[d]=P.numerator//(2 if d==1 else 1)
    assert gcd(W[1],W[17])==17
    assert ((3**(8*D)+1)//2)%(W[1]*W[17])==0
    menu=[K[d] for d in ds if d not in (1,17,D)]
    assert len(menu)==13 and 2*3**len(menu)==3188646
    # Independent degree-only dynamic counting for the two direct replay menus.
    def leaf(u0):
        counts={(u0,0):1}
        for d in menu:
            fresh={}
            for (u,v),n in counts.items():
                for U,V in ((u,v),(u+d,v),(u,v+d)):
                    if max(U,V)<=34885:
                        fresh[U,V]=fresh.get((U,V),0)+n
            counts=fresh
        return (sum(counts.values()),
                sum(n for (u,v),n in counts.items() if max(u,v+2)<=34885 and u-v!=2),
                sum(n for (u,v),n in counts.items() if abs(2-u+v)>22610))
    a,b=leaf(K[1]),leaf(K[1]+K[17])
    assert a==(1594323,1594323,45666) and b==(1594323,1594323,45690)
    print("1740: independent degree-DP counts",a,b,"whole branches",2*3**len(menu))


if __name__=="__main__":
    atoms_check()
    ratios()
    corridor()

