from math import gcd

def red(C,F):
    a,b,c=F
    assert a*c-b*b==C
    while True:
        q=(2*b+a)//(2*a)
        b,c=b-q*a,c-2*q*b+q*q*a
        if a<=c:
            return a,abs(b) if a==c or 2*abs(b)==a else b,c
        a,b,c=c,-b,a

def conj(C,F):
    a,b,c=F
    return red(C,(a,-b,c))

def branch(C,F,p,e):
    a,b,c=F
    assert gcd(2*C,p)==1
    good={}
    for j,side in [(j,0) for j in range(p)]+[(0,1)]:
        def f(t):
            if side:
                return a+2*b*t+c*t*t
            return a*t*t+2*b*t+c
        if f(j)%p:
            continue
        t=j
        der=2*(a*j+b) if not side else 2*b
        for k in range(1,e):
            assert f(t)%p**k==0
            t=(t-p**k*(f(t)//p**k)*pow(der,-1,p))%(p**(k+1))
        P=p**e
        v,r=divmod(f(t),P)
        assert r==0
        g=(P*a,a*t+b,v) if not side else (v,b+c*t,P*c)
        good[side,j]=red(C,g)
    assert len(good)==2
    return good

def start(C,c):
    N=C-c*c
    i=pow(2,(N-1)//4,N)
    assert (i*i+1)%N==0
    r=c*i%N
    t,rem=divmod(r*r+C,N)
    assert rem==0
    return red(C,(N,r,t))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
S={start(C,2370)}
sizes=[]
for p in (3,5,13,79,179):
    S|={g for F in S for g in branch(C,F,p,2).values()}
    sizes.append(len(S))
assert sizes==[3,9,27,81,243]
assert all(gcd(a*b*c,C)==1 for a,b,c in S)
assert not S.intersection(conj(C,F) for F in S)
print("literal",sizes,"conjugate intersection 0; 5^5 midpoint words excluded")

M=129
F=start(M,10)
key=(0,5)
assert F==(5,1,26)
assert branch(M,F,7,2)[key]==conj(M,F)==(5,-1,26)
A,R,B=branch(M,F,7,1)[key]
assert (A,R,B)==(6,3,23) and A==2*R
d,e=A//2,2*B-A//2
assert (d,e)==(3,43) and d*e==M and gcd(d,e)==1
assert M%9!=0 and M%3==0
print("real midpoint control: 129 = 3 * 43")
