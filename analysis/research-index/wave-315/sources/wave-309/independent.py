"""Independent rational guards and all signed tangent-lattice intervals."""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
from math import gcd, isqrt, prod

def log_unit(z,n=48):
    y=F(z-1,z+1)
    low=2*sum(y**(2*j+1)/(2*j+1) for j in range(n))
    return low,low+2*y**(2*n+1)/((2*n+1)*(1-y*y))

def logs(z):
    x=F(z)
    e=0
    while x>=2:
        x/=2
        e+=1
    ll,uu=log_unit(2)
    l,u=log_unit(x)
    return l+e*ll,u+e*uu

def ceil(a):
    return -(-a.numerator//a.denominator)

def terminal_and_guards():
    Z=2**59
    H3,H5=27554**2,15092**2
    assert (isqrt(isqrt(Z)),isqrt(isqrt(9*Z//100)))==(27554,15092)
    L2,U2=logs(2)
    l,r0,r1=50*L2,59*L2,59*U2
    L3=logs(3)[0]
    assert L3-U2/H3>F(2197,2000)
    loglog=logs(F(2197,2000)*H3)[0]
    assert loglog>8*F(251,100) and F(5,37)/8==F(5,296)
    K=F(167,500)*H3**2+F(49,100)*H5**2
    err=(F(3,2)/l**2+F(1,2)/r0**2+1/l-1/r1)/840
    ordinary=logs(F(59,50))[1]/2+err
    added=K/(Z*r0)
    ratio=ordinary+added
    assert err<F(4,100000) and ratio<F(47,500)
    assert added<F(1,100) and K/((Z-1)*r0)<F(1,100)
    C0=F(693147,10**6)*2**61
    c=F(99,100)*C0
    assert F(693147,10**6)<L2
    assert C0/2-F(1001,1000)*Z-K-230*U2>0
    assert F(2**61,2**13)>4*60011+400 and F(621,1000)*c>Z
    assert F(1098613,10**6)*(F(91,100)*c+4)+F(1386295,10**6)<c
    assert F(1609438,10**6)*(F(621,1000)*c+4)+F(1386295,10**6)<c
    for p,e in ((5,25),(17,14)):
        assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
        for b in (3,5):
            if b!=p:
                assert pow(b,(p-1)//2,p)==p-1 and pow(b,p-1,p*p)!=1
    # Small exact model of the Gaussian terminal support, with nontrivial
    # 2/3 primary factors, checking both the mass and the v_3^2 moment.
    factors=[(2,3),(3,3),(7,1),(11,1),(19,1)]
    cutoff=7
    w_total,w_upper=[F(),F()],[F(),F()]
    for exponents in product(*(range(e+1) for _,e in factors)):
        d=prod(p**e for (p,_),e in zip(factors,exponents))
        w={0:1,1:0}.get(exponents[0],4)
        for moment,k in enumerate((1,exponents[1]**2)):
            value=F(w*k,d)
            w_total[moment]+=value
            if any(p>cutoff and e for (p,_),e in zip(factors,exponents)):
                w_upper[moment]+=value
    fraction=1-prod(F(p,p+1) for p,_ in factors if p>cutoff)
    assert all(b==a*fraction for a,b in zip(w_total,w_upper))
    for r in (F(411,4),F(857,6),F(109,2),F(65,1)):
        N=(2*r).__floor__()-r.__floor__()
        assert abs(N-r)<=F(1,2)
        for s in (0,9,28,28,84):
            assert (2*r-s).__floor__()-(r-s).__floor__()==N
    print("s61 terminal reciprocal-mass upper in 10^-12 units",ceil(ratio*10**12))
    print("s61 independent log-log lower in 10^-9 units",(loglog*10**9).__floor__())
    print("terminal projection mass and weighted v3^2 identity, both literal translated floors")


def bounded_convergent(value,limit):
    # Euclidean quotients multiplied through a continuant recurrence.
    x,y=value.numerator,value.denominator
    x0,x1=0,1
    y0,y1=1,0
    while y:
        t,rem=divmod(x,y)
        den=t*y1+y0
        if den>limit:
            break
        x0,x1=x1,t*x1+x0
        y0,y1=y1,den
        x,y=y,rem
    return x1,y1


def signed_tangent():
    K=22610
    B,C=3**92378,3**K
    A,S=(B-C)//2,(B+C)//2
    Q=169*A*S
    H=isqrt(169*(isqrt(2*B*B+25)**2-B*B))
    cstar=F(65*B,8)
    lo,hi=ceil(cstar-14*C**2),(cstar+14*C**2).__floor__()
    assert hi-lo+1==28*C*C and 0<lo<=hi<H
    step=2*3**(K+1)
    a0=5*H//8+173
    assert lo<=a0<=a0+262144*step-1<=hi
    assert isqrt(89)**2!=89
    assert F(169,8)*(1-F(4,13*C))>14
    assert A%32==16 and S%2 and A%13==0 and A%169 and S%13
    assert gcd(A,S)==C and all(x//C%3 for x in (A,S))
    # U == 2 mod 3 means exactly one unit in the pair splits.
    for k in range(2,20):
        for i in range(k+1):
            for j in range(k+1):
                vals=(i,j,k-i,k-j)
                if vals.count(0)%3==1:
                    assert vals.count(0)==1 and i+j not in (0,k,2*k)
    result=[]
    for l,h in [(lo,hi),(-hi,-lo)]:
        # Test both sides of each root in exact product coordinates.
        x=(l+isqrt(l*l+4*Q))//2
        x+=x*(x-l)<Q
        y=(h+isqrt(h*h+4*Q))//2
        assert (x-1)*(x-1-l)<Q<=x*(x-l)
        assert y*(y-h)<=Q<(y+1)*(y+1-h)
        mid=(x+y)//2
        delta=max(mid-x,y-mid)
        assert 2*B<x and delta<=28*C*C and Q<43*B*B
        count=0
        for begin,end in ((1,K-1),(K+1,2*K-1)):
            for a in range(begin,end+1,1900):
                b=min(end,a+1899)
                Tx=2*13**3*3**a
                Ty=2*3**(2*K-b)
                i0=ceil(F(x,Tx))
                i1=y//Tx
                assert i0<i1 and Tx<=C*C and Q%(Tx*Ty)==0
                alpha=F(Q*Tx,mid*mid*Ty)
                beta=F(2*Q,mid*Ty)
                E=F(Q*delta*delta,mid*mid*x*Ty)
                n=(i1-i0+1)*3**16
                p,q=bounded_convergent(alpha,n)
                k0=p-q*alpha
                assert 1<=q<=n and gcd(p,q)==1 and abs(k0)*(n+1)<=1
                assert abs(k0)*(i1-i0)<F(1,3**16) and q*E<F(28,3**23)
                endpoints=sorted((q*beta+k0*i0,q*beta+k0*i1))
                lower,upper=endpoints[0],endpoints[1]+q*E
                assert upper-lower<1 and ceil(lower)>upper.__floor__()
                count+=1
        result.append(count)
    assert result==[24,24]
    print("actual rational tangent ceilings and floors",result,"with 28*C^2 magnitudes")


def stripped_prime_tool():
    # Tool control only. Compute candidate intervals with the stripped
    # valuations fixed, and compare a per-span residual gcd to the global cap.
    W=2**6*3**5*13**3
    R=5*7
    Q=W*R
    T=2*3*13**3
    stripped=2
    spans=((5,16),(101,112))
    all_g=gcd(R,prod(j for l,h in spans for j in range(l,h+1)))
    for l,h in spans:
        allowed=[j for j in range(l,h+1) if j%stripped==0 and gcd(j//stripped,W)==1]
        g=gcd(R,prod(j//stripped for j in allowed))
        cap=stripped*g
        assert cap<(W//T)*all_g
        assert all(j<=cap for j in allowed if Q%(T*j)==0)
    assert Q%(T*10)==0
    print("per-span stripped-prime cap: exact finite toy control only")


if __name__=="__main__":
    terminal_and_guards()
    signed_tangent()
    stripped_prime_tool()
