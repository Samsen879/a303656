from fractions import Fraction as F
from collections import defaultdict
from math import gcd,isqrt
from runpy import run_path

def log_bounds(r):
    x=(r-1)/(r+1)
    lo=2*sum(x**(2*j+1)/(2*j+1) for j in range(28))
    return lo,lo+2*x**57/(57*(1-x*x))

def richert():
    b,y,D=F(115,1000),F(380,1000),F(470,1000)
    lam=F(38,53)
    a=D-3*b
    assert (a,D-b,D-y)==(F(125,1000),F(355,1000),F(90,1000))
    assert b<a<D-b<y and 4*b<D
    assert lam*(4-F(990,1000)/y)==1
    assert F(493,1000)-F(12,1000)-D==F(11,1000)
    first=(log_bounds(a/b)[1]-(a-b)/y)/3
    second=b/D*log_bounds(y/a)[1]+b*(1/D-1/y)*log_bounds((D-a)/(D-y))[0]
    I=first+second
    assert I<F(11,50) and lam*I<F(4,25)
    print("direct log integral upper ppm",(I*10**6).__ceil__(),"margin >9/100")

def addresses():
    s,t=3206,62174
    h=(s-t)//9
    for N in (11**2*17,11*17*19,11**2*17*19):
        mapping=defaultdict(set)
        overlap=False
        for C in range(1,N+1):
            if N%C or C%4!=3:
                continue
            e=N//C
            pstar=((443-s)//9)*pow(C,-1,168)%168
            P=e*(pstar*pow(e,-1,168)%168)
            for R in range(5,4*N+5):
                if R%4!=3 or gcd(C,R)!=1 or gcd(C*R,h)!=1 or gcd(R,168*N)!=1:
                    continue
                a=(h+C*P)*pow(R,-1,168*N)%(168*N)
                if gcd(a,168*N)>1:
                    continue
                assert R*a%N==h%N
                mapping[a].add(R)
                overlap|=gcd(C,e)>1
                m=(R*a-h)//C
                assert m%168==pstar and m%e==0
        assert mapping and max(map(len,mapping.values()))<=4
        if N==11**2*17:
            assert overlap
        print("factored modulus",168*N,"classes",len(mapping),"max R multiplicity",max(map(len,mapping.values())))
    X=2**67
    C,R,e=557*1087,29*15889*727,11*17
    s,t=3**4+5**5,3**10+5**5
    h=(s-t)//9
    r=84018495079
    assert all(r%d for d in range(2,isqrt(r)+1))
    n=t+9*R*r
    p=(R*r-h)//C
    assert F(X-t,9*R)<r<=F(2*X-t,9*R) and X<n<=2*X
    assert n==s+9*C*p and n%1512==443 and p%e==0
    assert (R*r-h)%(C*e)==0
    print("literal endpoint",n,r,p)

def mul(a,b,p):
    return ((a[0]*b[0]+250*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)

def power(a,n,p):
    b=(1,0)
    for bit in bin(n)[2:]:
        b=mul(b,b,p)
        if bit=="1":
            b=mul(b,a,p)
    return b

def factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def W(z):
    return 100*z**4+36*z*z+5

def separator():
    v=run_path("sources/pr-1400/verify.py")
    R,M=v["R"],v["M"]
    beta=(39480499,2496966)
    p,q,T=839,45307,419
    B=T*p*q
    sieve=bytearray(b"\1")*(q+1)
    sieve[:2]=b"\0\0"
    for d in range(2,isqrt(q)+1):
        if sieve[d]:
            sieve[d*d::d]=b"\0"*len(sieve[d*d::d])
    touched=[]
    for r in range(3,q+1,4):
        if not sieve[r] or gcd(r*(r-1)*(r+1),B)==1:
            continue
        length=r-1 if pow(250,(r-1)//2,r)==1 else r+1
        a=power(beta,2*M,r)
        assert power(a,length,r)==(1,0)
        for d in list(factors(length)):
            while length%d==0 and power(a,length//d,r)==(1,0):
                length//=d
        init=power(beta,2*R,r)
        s=init
        roots=[]
        for j in range(length):
            if W(s[1])%r==0:
                roots.append(j)
            s=mul(s,a,r)
            assert (s==init)==(j+1==length)
        if roots and gcd(r*length,B)>1:
            touched.append((r,length,roots))
    assert touched==[(p,T,[36,55]),(q,p,[408,438])]
    lifts=[]
    for r,period,roots in touched:
        step=power(beta,2*M*period,r*r)
        row=[]
        for k in roots:
            state=power(beta,2*(R+M*k),r*r)
            residues=[]
            for j in range(r):
                if W(state[1])%(r*r)==0:
                    residues.append((k+period*j)%r)
                state=mul(state,step,r*r)
            assert len(residues)==1
            row+=residues
        lifts.append(row)
    assert lifts==[[428,418],[27569,27626]]
    A,B=set(lifts[0]),{408,438}
    assert not A&B
    base=1-F(2,T)
    boost=F(p,T*(p+1))
    qtail=F(1,q+1)
    messages=[(base+boost*(i in A),qtail if i in B else F(1)) for i in range(p)]
    joint=sum(a*b for a,b in messages)/p
    marginal=sum(a for a,b in messages)*sum(b for a,b in messages)/p**2
    assert joint==F(1660459213783,1672400060940) and joint-marginal==F(45307,3344800121880)
    print("native component",touched,lifts,joint,joint-marginal)

if __name__=="__main__":
    richert()
    addresses()
    separator()
