from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

D, optional = 5*13*17, 29
PHASES=(73,181)
A_PRIMES=(5,13,17)

def norms(row,j):
    g,s,t,c,b=row
    c,b=c+s*j,b+t*j
    m=(g*s-b)**2+(g*t+c)**2
    mp=(g*s+b)**2+(g*t-c)**2
    assert mp-m==24
    return m,mp

def bases(row,alpha):
    return [j for j in range(108) if norms(row,j)[0]%216==alpha]

def native_gate(row, modulus, starts):
    ans=Counter()
    for j0 in starts:
        for w in range(modulus):
            j=j0+108*w
            if prod(norms(row,j))%modulus==0:
                ans[j%D]+=1
    return ans

def field(row,p):
    g,s,t,c,b=row
    return {(v,w) for v in range(p) for w in range(p)
            if (s*w-t*v-6//g)%p==0
            and (g*g*(s*s+t*t)+v*v+w*w-12)%p in (0,(-24)%p)}

def check_native(row):
    g,s,t,c,b=row
    n,A=6//g,s*s+t*t
    assert s*b-t*c==n and gcd(s,t)==1 and s%2==1 and (t|c|b)%2==0
    s_chart=abs(s)>=abs(t)
    pivot,u=(s,t) if s_chart else (t,s)
    sig,q=(1 if pivot>0 else -1),abs(pivot)
    a=gcd(D,q)
    Q,m0=a*q,D//a
    assert a==65 and m0==17 and q%25==q%49==0 and gcd(Q,m0)==1
    original=[j for j in range(D) if prod(norms(row,j))%D==0]
    fields={p:field(row,p) for p in (*A_PRIMES,optional)}
    assert len(original)==prod(len(fields[p]) for p in A_PRIMES)==48
    for p in fields:
        assert fields[p]=={((c+j*s)%p,(b+j*t)%p) for j in range(p)
                           if prod(norms(row,j))%p==0}
    phase_starts={alpha:bases(row,alpha) for alpha in PHASES}
    positive={alpha:native_gate(row,D,phase_starts[alpha]) for alpha in PHASES}
    plus_optional={alpha:native_gate(row,D*optional,phase_starts[alpha]) for alpha in PHASES}
    assert len(fields[optional])==4
    factor=1-F(30,57)*4/optional
    assert factor==F(511,551)
    for alpha in PHASES:
        N0=len(phase_starts[alpha])
        assert N0 and positive[alpha]==Counter({j:N0 for j in original})
        assert plus_optional[alpha]==Counter({j:4*N0 for j in original})
        for j in original:
            assert -F(positive[alpha][j],108*D)+F(30,57)*F(plus_optional[alpha][j],108*D*optional)==-F(positive[alpha][j],108*D)*factor

    for k in (-147,-49,-7,1,7,49,98,147):
        assert gcd(k,D)==1
        complete,from_split=Counter(),Counter()
        observed_gcd=set()
        seen_digits=set()
        for j in original:
            j+=D*(j%2)
            v,w=c+s*j,b+t*j
            assert (v|w)%2==0
            z=v if s_chart else w
            K=s*(w%a)-n if s_chart else n+t*(v%a)
            N=k*sig*pow(m0,-1,Q)*K
            observed_gcd.add(gcd(N,Q))
            assert gcd(N,Q)==gcd(k*n,q)<=n*gcd(k,q)
            actual=F(k*(s*v+t*w),D*A)
            gamma=F(k*n*u*(1 if s_chart else -1),D*pivot*A)
            shared=F(N*pow(u,-1,Q),Q)
            coprime=F(k*sig*pow(Q,-1,m0)*(z%m0),m0)
            assert (actual-gamma-shared-coprime).denominator==1
            assert (actual+k-gamma-shared-coprime).denominator==1
            complete[k*sig*z%(D*q)]+=1
            digit=(((shared+coprime)%1)*D*q)
            assert digit.denominator==1
            from_split[int(digit)]+=1
            seen_digits.add(z%Q)
        assert len(seen_digits)==12 and len({d%q for d in seen_digits})==1
        assert complete==from_split and observed_gcd=={gcd(k*n,q)}
        for alpha in PHASES:
            transformed={k*j%D:v for j,v in positive[alpha].items()}
            assert len(transformed)==48
            assert transformed==Counter({k*j%D:len(phase_starts[alpha]) for j in original})
    j=13**2*7
    assert gcd(j,D)==13
    v,w=c+s*original[0],b+t*original[0]
    K=s*(w%a)-n if s_chart else n+t*(v%a)
    bad=j*sig*pow(m0,-1,Q)*K
    assert gcd(bad,Q)==13*gcd(j*n,q)
    smaller=D//13
    assert (108*smaller*j)%D==0
    print("st",s,t,"active",len(original),"gcd1",gcd(n,q),"gcd49",
          gcd(49*n,q),"negative control",gcd(bad,Q),gcd(j*n,q),
          "signed contraction",factor)

for row in ((1,-15925,2,15922,-2),(3,1,31850,0,2)):
    check_native(row)

def divisors(x):
    small=[u for u in range(1,isqrt(x)+1) if x%u==0]
    return small+[x//u for u in small if u*u!=x]

def radical(x):
    for d in range(isqrt(x),0,-1):
        if x%(d*d)==0:
            return d,x//(d*d)

def mu(x):
    sign=1
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            if x%p==0:return 0
            sign=-sign
        p+=1
    return sign if x==1 else -sign

def g_expand(d):
    # J(d) = sum_{e|d} mu(e) sqrt(d/e), independently of its product form.
    return [(d//e,mu(e)) for e in divisors(d) if mu(e)]

def add_surd(vec, n, weight=F(1)):
    root,sqfree=radical(n)
    vec[sqfree]+=root*weight

def clean(vec):
    return {d:w for d,w in vec.items() if w}

def check_weights(a,k,T,R,U):
    through=set(divisors(k))
    assert gcd(a,k)==1 and any(a*d>T for d in through) and any(R<a*d<=U for d in through)
    for p,lo,hi in ((1,1,T),(3,R,U)):
        direct,expanded=defaultdict(F),defaultdict(F)
        for t in range((lo+a-1)//a,hi//a+1):
            q=a*t
            pred=F(a*len(divisors(a*q)),q**((p+1)//2))
            add_surd(direct,q*gcd(k,q),pred)
        late_count=0
        for d in through:
            low=(lo+a*d-1)//(a*d)
            for ell in range(low,hi//(a*d)+1):
                t=d*ell
                q=a*t
                pred=F(a*len(divisors(a*q)),q**((p+1)//2))
                for rd,sgn in g_expand(d):
                    add_surd(expanded,q*rd,sgn*pred)
                late_count+=d*a>R
        assert clean(direct)==clean(expanded)
        if p==3:assert late_count
    print("exact prefix/tail surd expansion",a,k,T,R,U,"PASS")
check_weights(65,539,65*90,65*12+1,65*600)
check_weights(65,539,64,4,65*15)

def average_identity(M):
    naive,reordered=defaultdict(F),defaultdict(F)
    for k in range(1,M+1):
        for d in divisors(k):
            for n,sgn in g_expand(d):
                add_surd(naive,n,F(sgn*len(divisors(d)),d))
    for d in range(1,M+1):
        for n,sgn in g_expand(d):
            add_surd(reordered,n,F((M//d)*sgn*len(divisors(d)),d))
    assert clean(naive)==clean(reordered)
average_identity(128)

A_exponents=(F(7,12)+F(1,30)+F(1,24),F(7,12)+F(2,30),
             F(1,6)+F(1,30),F(1,3)+F(2,30))
B_exponents=(F(7,12)+F(3,40),F(1,6)+F(1,20),F(1,3)+F(1,20))
assert max(A_exponents)==max(B_exponents)==F(79,120)
assert F(2,3)-max(A_exponents)==F(1,120)
print("average divisor identity and both 79/120 cutoff exponents PASS")

def ceil_cbrt(m):
    lo,hi=0,1 << ((m.bit_length()+2)//3)
    while hi-lo>1:
        r=(lo+hi)//2
        if r**3>=m:hi=r
        else:lo=r
    return hi

def scale(value):
    r=ceil_cbrt(F(value).__ceil__())
    X,H=r**3,r*r
    assert X>=max(optional**100,D**20,49**30)
    assert F(X,3)<=value-H<=value<=X
    return X,H

q=15925+216*D**3*7**3*2*10**60
s,t,c,b=-q,2,q-3,-2
row=(1,s,t,c,b)
assert s*b-t*c==6 and gcd(D,q)==65 and gcd(49,q)==49 and q%125
A=s*s+t*t
a0=A+F(36,A)-12
x=F(s*c+t*b,A)
X,H=scale(a0)
def radius_squared(cut):
    return max(F(0),(cut-a0)/A)
third=F(1,3)
assert radius_squared(a0-H)==radius_squared(a0)==0
assert radius_squared(a0+third)==third/A
assert radius_squared(a0+H)==F(H,A)
for alpha in PHASES:
    j=next(j0+108*w for j0 in bases(row,alpha) for w in range(D) if prod(norms(row,j0+108*w))%D==0)
    m,mp=norms(row,j)
    assert m%216==alpha and m*mp%D==0 and a0+A*(x+j)**2==m
    X,H=scale(m)
    inside=lambda Z:int(m<=Z+H)-int(m<=Z)
    assert (inside(m-H),inside(m),inside(m-third),inside(m-H-third))==(1,0,1,0)
    print("eligible real-window D=1105 k=49 phase",alpha,"shift",j,"turns and atoms PASS")

