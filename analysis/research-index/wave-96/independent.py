from fractions import Fraction as F
from math import isqrt,gcd,prod
from runpy import run_path

def multiply(u,v,d,p):
    return (u[0]*v[0]+d*u[1]*v[1])%p,(u[0]*v[1]+u[1]*v[0])%p

def power(u,j,d,p):
    v=(1,0)
    for char in bin(j)[2:]:
        v=multiply(v,v,d,p)
        if char=="1":
            v=multiply(u,v,d,p)
    return v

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

def separator():
    base=run_path("sources/pr-1400/verify.py")
    R,M=base["R"],base["M"]
    beta=39480499,2496966
    rows=[(11027,5513,[2276,4583]),(30119,1369,[1164,1366]),(42403,7067,[2571,2993])]
    keys=prod(p*T for p,T,_ in rows)
    sieve=bytearray(b"\1")*42404
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(42403)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*len(sieve[p*p::p])
    touched=[]
    for p in range(3,42404,4):
        if not sieve[p] or gcd(p*(p-1)*(p+1),keys)==1:
            continue
        a=power(beta,2*M,250,p)
        T=p-1 if pow(250,(p-1)//2,p)==1 else p+1
        assert power(a,T,250,p)==(1,0)
        for l in list(factors(T)):
            while T%l==0 and power(a,T//l,250,p)==(1,0):
                T//=l
        s=init=power(beta,2*R,250,p)
        roots=[]
        for k in range(T):
            z=s[1]
            if (100*z**4+36*z*z+5)%p==0:
                roots.append(k)
            s=multiply(s,a,250,p)
            assert (s==init)==(k+1==T)
        if roots and gcd(p*T,keys)>1:
            touched.append((p,T,roots))
            g,h=power(beta,2*M*T,250,p*p)
            assert (g%p,h%p)==(1,0)
            for k in roots:
                u,z=power(beta,2*(R+M*k),250,p*p)
                assert ((400*z**3+72*z)*((g-1)//p*z+h//p*u))%p
    assert touched==rows
    fail=[]
    nodes={()}
    private=[]
    prefixes=[]
    for p,T,roots in rows:
        Q=1369 if T%1369==0 else 37
        private.append(p*(T//Q))
        fail.append(F(2*p,T*(p+1)))
        for k in roots:
            r=k%Q
            prefixes.append((Q,r,F(p,(T//Q)*(p+1))))
            nodes.add((r%37,))
            if Q==1369:
                nodes.add((r%37,r//37))
    assert len({r%37 for Q,r,c in prefixes})==6
    assert all(gcd(a,37)==1 for a in private)
    assert all(gcd(a,b)==1 for i,a in enumerate(private) for b in private[i+1:])
    dense=sum(prod(1-c if t%Q==r else F(1) for Q,r,c in prefixes) for t in range(1369))/1369
    assert len(nodes)==9 and dense==1-sum(fail)==F(5704197376126235521,5716239301363655940)
    diff=prod(1-f for f in fail)-dense
    assert diff==F(98212662498794917,93906379242802139782320)
    controls=[(0,3,1,-F(1)),(0,9,4,F(1,2)),(1,3,1,-F(1,3)),(1,9,4,F(1,6)),(2,9,7,-F(1,2))]
    assert sum(prod(1+sum(c for i,q,r,c in controls if i==k and t%q==r) for k in range(3)) for t in range(9))/9==F(77,108)
    print("native CRT",rows,"nodes",len(nodes),"density",dense,"marginal excess",diff)

def continued(d):
    a0=isqrt(d)
    assert a0*a0<d
    m,q,a=0,1,a0
    h,k,u,v=1,0,0,1
    while True:
        h,u=a*h+u,h
        k,v=a*k+v,k
        yield h,k
        m=q*a-m
        q=(d-m*m)//q
        a=(a0+m)//q

def unit(d):
    return next((p,q) for p,q in continued(d) if p*p-d*q*q==1)

def seeds_alt(d,delta,cap):
    Y=isqrt((cap*cap+delta*delta)//d)
    Bmax=isqrt(delta**4//d)+1
    s=continued(d)
    p,q=next(s)
    hp,hq=1,0
    answers=set()
    blocks=0
    for np,nq in s:
        if q>Y:
            break
        if nq>q:
            blocks+=1
            assert abs(p*hq-hp*q)==1
            A=p*p-d*q*q
            B=p*hp-d*q*hq
            for b in range(-Bmax,Bmax+1):
                D=d*b*b-A*delta*delta
                if D<0:
                    continue
                root=isqrt(D)
                if root*root!=D:
                    continue
                for a0 in {-root,root}:
                    a,rem=divmod(a0-b*B,A)
                    X,Y0=a*p+b*hp,a*q+b*hq
                    if not rem and q<=Y0<nq and Y0<=Y and 0<=X<=cap:
                        assert X*X-d*Y0*Y0==-delta*delta
                        answers.update(((X,Y0),(-X,Y0)))
        hp,hq,p,q=p,q,np,nq
    return sorted(answers),blocks,blocks*(2*Bmax+1)

def pell():
    for d,delta in ((5,12),(61,13),(65,8),(3,3),(2,1)):
        cap=delta*(isqrt(2*unit(d)[0])+1)//2+1
        want=[(x,isqrt((x*x+delta*delta)//d)) for x in range(-cap,cap+1)
              if d*isqrt((x*x+delta*delta)//d)**2==x*x+delta*delta]
        assert seeds_alt(d,delta,cap)[0]==want
    a,b=(5,4),(25,6)
    assert (sum(x*x for x in a),sum(x*x for x in b),sum(u*v for u,v in zip(a,b)),abs(a[0]*b[1]-a[1]*b[0]))==(41,661,149,70)
    d,delta,C,J=661,70,149,78013467072450
    eps=unit(d)
    cap=delta*(isqrt(2*eps[0])+1)//2+1
    seeds,blocks,tests=seeds_alt(d,delta,cap)
    assert (cap,len(seeds),blocks,tests)==(200581810479580825296,10,40,15320)
    nmax=1+(3*J+(3*d).bit_length())//(eps[0].bit_length()-1)
    assert nmax==1902767489573
    P=next(i for i in range(1,26) if power(eps,i,d,5)==(1,0))
    active=[(s,n) for s in seeds for n in range(P) if multiply(s,power(eps,n,d,5),d,5)[0]==C%5]
    for j in range(2,22):
        mod=5**j
        assert power(eps,5*P,d,mod)==(1,0)
        jump=power(eps,P,d,mod)
        new=[]
        for s,n in active:
            value=multiply(s,power(eps,n,d,mod),d,mod)
            for k in range(5):
                if n+k*P<=nmax and value[0]==C%mod:
                    new.append((s,n+k*P))
                value=multiply(value,jump,d,mod)
        active=new
        P*=5
        if j==20:
            assert active==[((52731,2051),1072298738041)]
            s,n=active[0]
            assert multiply(s,power(eps,n,d,5**21),d,5**21)[0]==C+4*5**20
    assert not active
    print("B=661 exact ten seeds",seeds,"cap",nmax,"depth 21 empty")

if __name__=="__main__":
    separator()
    pell()
