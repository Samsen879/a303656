from itertools import product
from math import gcd,isqrt


def square_windows():
    # Exact CRT rejection sets, with each residue expressed in target-index coordinates.
    cases=[(2,6,12),(2,128,7),(26,15706,6)]
    rows=[]
    for s,t,want in cases:
        p=7
        overlap=[]
        for rr in (71,179):
            a,b=((z-rr)*pow(216,-1,p*p)%(p*p) for z in (s,t))
            D={((h+k*p)%(p*p)) for h in (a,b) for k in range(1,p)}
            overlap.append(len(D))
        assert overlap==[want,want]
        rows.append(want)
    assert pow(3,4,216)==pow(3,6,216)==81 and pow(5,18,216)==1
    assert [(r-82)%216 for r in (71,179)]==[205,97]
    print("1754: CRT rejection unions",rows,"first residues 205,97")


def quartic():
    T=3**34884
    left=(185*(T*T+1)+306*T)//(26**2*17)
    right=(185*(T*T+1)-306*T)//(8**2*17)
    P=353*1093*3557
    Q,rem=divmod(right,P)
    assert not rem and gcd(Q,P)==1 and Q%8==5
    assert left%5==3

    def tag(a):
        map5={1:0,3:1,4:2,2:3}
        map37={pow(6,k,37):k for k in range(4)}
        return (map5[a%5]+map37[pow(a,9,37)])%4
    profile=[0]*5
    for a,b,c in product((1,5),range(1,5),range(1,37)):
        # CRT over 8,5,37, whose domains fix the complete 1 mod 4 split support.
        n=(a*185*pow(185,-1,8)+b*296*pow(296,-1,5)+c*40*pow(40,-1,37))%1480
        r1=tag(n)==(0 if a==1 else 2)
        r2=tag(n)==0
        for i,draw in enumerate((True,r1,r2,r1 and r2,r1 or r2)):
            profile[i]+=int(draw)
    assert profile==[288,72,72,36,108]
    # Read the primary Gaussian factor orientations of the known split primes.
    support=[]
    for p in (353,1093,3557):
        roots=[i for i in range(p) if (i*i+1)%p==0]
        xs=[i for i in roots if ((13+4*i)*T-(13-4*i))%p==0]
        assert len(xs)==1 and tag(p)==0 and right%(p*p)
        assert all(((13+4*i)*T+(13-4*i))%p for i in roots)
        support.append((p,xs[0]))
    b=3**46189
    h=185**2
    R=3**45216*left*right
    V=isqrt(2*b**4+25)

    def f(d):
        return h*d*d-2*V*d+R
    m=V//h
    assert f(m)<0
    # Find the positive-root interval using an integral discriminant bracket,
    # then check both neighboring integers by direct polynomial evaluation.
    t=isqrt(V*V-h*R)
    lo=(V-t+h-1)//h
    X=(V+t)//h
    assert f(lo-1)>0 and f(lo)<=0 and f(X)<=0 and f(X+1)>0
    assert (lo%2**32,X%2**32)==(3880551174,2156302209)
    print("1752: independent classes",profile,"known Gaussian orientation",support,"height low words",lo%2**32,X%2**32)


def redei():
    def reduced(a,b,c):
        while True:
            u=(a-b)//(2*a)
            b,c=b+2*a*u,c+b*u+a*u*u
            if a<c or (a==c and b>=0):
                return a,b,c
            a,b,c=c,-b,a
    C,c,N=29,4,13
    D=C*N
    assert C==c*c+N and C%8==N%8==5
    assert all(p>1 and all(p%d for d in range(2,isqrt(p)+1)) for p in (29,13))
    # The prime-over-3 ideal has oriented root initially 1 modulo 3.
    r=55
    assert r%3==1 and (r*r+D)%81==0
    assert reduced(3**4,2*r,(r*r+D)//3**4)==(13,0,29)
    R=r%9
    H=(9,2*R,(R*R+D)//9)
    assert H==(9,2,42)
    # The ramified 2-ideal is [2,2,(D+1)/2]. Use its prime represented norm 193.
    q2=(2,2,(D+1)//2)
    q2n=sum(q2)
    assert q2==(2,2,189) and q2n==193 and gcd(9,q2n)==1
    assert all(q2n%k for k in range(2,isqrt(q2n)+1))
    m=9*q2n
    assert gcd(m,2*D)==1 and m%4==1
    assert pow(9,14,29)==1 and pow(m,14,29)==28
    # Independent prime 65 fourth root through the oriented ideal power.
    assert reduced(7**4,4022,(2011**2+65*61)//7**4)==(61,0,65)
    assert 145*6**2+109==73**2 and pow(73,2,5)==4 and pow(29,2,5)==1
    print("1753: C=29,c=4,N=13 actual fourth; H and H*T2 norms",9,m,"u=0,1; L=0")


if __name__=="__main__":
    square_windows()
    quartic()
    redei()

