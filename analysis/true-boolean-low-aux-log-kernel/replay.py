from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

X,Z,T,J,Q = 2**120,2**72,2**128,432,131071
assert all(Q%d for d in range(2,isqrt(Q)+1))

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def subsets(S):
    return (frozenset(v) for j in range(len(S)+1)
            for v in combinations(S,j))

def replay(A,B,b,ps,H,cases):
    K=prod(ps)
    assert Z**5==X**3 and T**15==X**16
    assert prod(ps[1:])<=T<K and K*ps[0]>Z*Z
    for p in ps:
        assert p%4==3 and p**5>X and Q*Q>p and (p-1)%Q==0
        assert pow(2,p-1,p)==1 and gcd(pow(2,(p-1)//Q,p)-1,p)==1
        # 每个素因子模下 2 的阶均被 Q 整除，故素因子大于 sqrt(p)。
    yz=[(Z//(ps[0]*p),Z//(K//(ps[0]*p))) for p in ps[1:]]
    assert all(209<=v<437 for pair in yz for v in pair)

    weights=[]
    for exps,n0,positive in cases:
        c,d,e,f=exps
        s,t=A**c+B**d,A**e+B**f
        assert 0<s<t<X and gcd(t-s,K*11*19*23)==1
        assert (b-s)%16==(b-t)%16==4 and s%3==t%3==2
        found=[]
        for read in product((s,t),repeat=4):
            x,m=b,J
            for p,u in zip(ps,read):
                x=crt(x,m,u,p)
                m*=p
            for n in range(x+m*((X-x)//m+1),2*X+1,m):
                if local(n-s) and local(n-t):
                    found.append(n)
        assert found==[n0]
        w=(F(8,7)-F(H[n0%7],9))**-2
        weights.append(w)

        cap=max(v for pair in yz for v in pair)
        G={p:F(2,p-2) for p in range(11,cap+1,4) if (t-s)%p and
           all(p%d for d in range(3,isqrt(p)+1,2))}
        tab={1:frozenset()}
        for p in G:
            tab.update({d*p:S|{p} for d,S in tab.items() if d*p<=cap})
        eta={p:(-1 if (n0-s)*(n0-t)%p==0 else G[p]) for p in G}

        def val(S,M):
            return prod(M[p] for p in S)

        total=0
        for y,z in yz:
            Uy=[S for d,S in tab.items() if d<=y]
            Uz=[S for d,S in tab.items() if d<=z]
            C=defaultdict(F)
            for U,V in product(Uy,Uz):
                common=U&V
                for D in subsets(common):
                    C[(U|V)-D]+=val(D,G)*prod(G[p]-1 for p in common-D)
            assert max(map(len,C))==3 and min(C.values())>=0

            mean=sum(val(S,G) for d,S in tab.items() if d<=min(y,z))
            actual=sum(val(S,eta) for S in Uy)*sum(val(S,eta) for S in Uz)
            assert C[frozenset()]==mean
            assert sum(c*val(S,eta) for S,c in C.items())==actual
            total+=actual-mean

        assert total!=0 and (total>0)==positive
        print(A,B,b,n0%343,cap,sorted(p for p in G if eta[p]==-1),
              (10**6*w*total)//1)
    assert weights[0]==weights[1]

replay(3,5,220,(4304109499,4315119463,4322983723,4326129427),
       [0,2,2,1,2,1,1],[
       ((41,33,33,41),1428056216230616132961699010649753788,False),
       ((51,15,5,45),2405747200980216176185224681971279500,True)])
replay(7,13,4,(4304109499,4315119463,4339236527,4375412123),
       [0,9,0,0,0,0,0],[
       ((5,6,31,26),2382805018087034177356007914479775828,False),
       ((33,26,37,26),2635959303797183607456355582942995316,True)])
