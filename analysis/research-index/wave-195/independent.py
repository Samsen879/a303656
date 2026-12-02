from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from sys import argv


def native():
    primes=(7,11,19,31)
    P=prod(primes)
    Q0=11*P
    q,e=539,43
    Q=q*Q0
    # Direct integer residues with iterative powers, keeping both physical
    # exponent indices in the joint modulus at all times.
    def hist(d0):
        def progression(first, ratio):
            for _ in range(100):
                yield first
                first=first*ratio%(Q*e)
        sums=Counter((a+b)%(Q*e) for a,b in product(
            progression(pow(3,360,Q*e),pow(3,360,Q*e)),
            progression(pow(5,d0,Q*e),pow(5,11880,Q*e))))
        out=Counter()
        for z,n in sums.items():
            out[z%Q]+=n
        return sums,out
    a,b=hist(8),hist(3968)
    counts=tuple(sum(v*y[k] for k,v in x.items()) for x,y in zip(a,b))
    assert counts==(199,158898)
    # Independently invert a stride-11 restriction by a digit lift rather
    # than counting the image set of compressed values.
    mod=11**6
    anchor=pow(3,720,mod)
    step=pow(3,3960,mod)
    for want in range(11**3):
        pos=0
        for i in range(3):
            T=11**i
            target=(anchor+11**3*want)%(11**(4+i))
            choices=[pos+j*T for j in range(11) if
                     anchor*pow(step,pos+j*T,11**(4+i))%(11**(4+i))==target]
            assert len(choices)==1
            pos=choices[0]
        assert anchor*pow(step,pos,mod)%mod==(anchor+11**3*want)%mod
    # Exact physical residues for prescribed unequal depths, one optional
    # odd companion, and the primitive divided progression.
    W=prod(p**(2*k) for p,k in zip(primes,(1,3,2,1)))
    for r,d in ((71,8),(179,3968)):
        s=3**360+5**d
        want=(r-s)*pow(W,-1,216)%216
        squares={x*x%216:x for x in range(216)}
        a,next_b=next((a,(want-a*a)%216) for a in range(216) if (want-a*a)%216 in squares)
        b=squares[next_b]
        x=1+P**2*((a-1)*pow(P**2,-1,216)%216)
        y=P**2*(b*pow(P**2,-1,216)%216)
        n=s+W*(x*x+y*y)
        step=216*W*(10*pow(216,-1,P**2)%P**2)
        assert n%216==(n+step)%216==r
        assert gcd((n-s)//W,216*P)==1 and ((n-s)//W)%4==1
        assert all(((n-s)//W)%p==1 for p in primes)
        assert ((n+step-s)//W)%121==11
    print("physical phase and joint collisions",counts,"all 1331 inverse addresses; unequal-depth true fixtures")


def cubic():
    C,rr=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    assert not rr
    s=isqrt(C)+452
    P=s*s-C
    M=C**3
    X=isqrt(M)
    Y=isqrt(X*(P//s))
    # Visit the residue classes from the top down and stop on the
    # original inequality, without using a ceil-square-root routine.
    sizes=[]
    for root in (pow(s,3,P),-pow(s,3,P)%P):
        x=X-(X-root)%P
        size=0
        while M-x*x<=P*Y*Y:
            assert x>0 and (M-x*x)%P==0
            d=(M-x*x)//P
            t=isqrt(d)
            assert t*t!=d
            x-=P
            size+=1
        sizes.append(size)
    assert sizes==[451,451] and Y.bit_length()==629
    def mm(A,B):
        return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))
                           for j in range(3)) for i in range(3))
    for p,s0,x,y,h,w,D in ((31,12,1201,4,(0,-6,-1),(-12,-7,3),837),
                        (367,36,12431,1328,(-1,-9,12),(82,1,-13),1101)):
        c=s0*s0-p
        a,b,d=h
        A=((0,0,-d),(1,0,-b),(0,1,-a))
        A2=mm(A,A)
        tr=lambda z:sum(z[i][i] for i in range(3))
        W=tuple(tuple(w[0]*(i==j)+w[1]*A[i][j]+w[2]*A2[i][j] for j in range(3))
                for i in range(3))
        assert (tr(W),tr(mm(W,W)),tr(mm(mm(W,W),W)))==(0,6*c,6*x)
        # These discriminants are field discriminants. The 3P case is
        # squarefree. For 27P the defining polynomial is Eisenstein at 3
        # after a shift and has all integral traces divisible by 3.
        assert abs(y)*2*(3 if D==3*p else 1)==isqrt(108*p*y*y//D)
        if D==27*p:
            assert (d+b+a+1)%3==0 and (d+b+a+1)%9!=0
            assert (b+2*a+3)%3==(a+3)%3==0
        else:
            assert all(D%(j*j) for j in range(2,isqrt(D)+1))
    print("top-down native window",sizes,"trace and field discriminant controls 837 1101")


def joint():
    defs={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            if node.targets[0].id in {"E","S","BASE"}:
                defs[node.targets[0].id]=literal_eval(node.value)
    E,S,base=(defs[k] for k in ("E","S","BASE"))
    p,T,d=1439,719,385826307
    def mul(z,w,mod):
        return ((z[0]*w[0]+250*z[1]*w[1])%mod,(z[0]*w[1]+z[1]*w[0])%mod)
    def power(e,mod):
        # Left-to-right binary power, independent of frozen implementation.
        z=(1,0)
        for bit in bin(e)[2:]:
            z=mul(z,z,mod)
            if bit=="1":
                z=mul(z,base,mod)
        return z
    def raw(z,mod):
        trace=(2*z[0]**2-1)%mod
        return (trace*trace+178*trace+12321)*pow(2500,-1,mod)%mod
    def roots(start,period,count,precision):
        mod=p**precision
        z=power(E+S*start,mod)
        step=power(S*period,mod)
        out=[]
        for k in range(count):
            if raw(z,mod)==0:
                out.append(start+period*k)
            z=mul(z,step,mod)
        return out
    first=roots(0,1,T,1)
    assert first==[205,327,335,457]
    depth2=[roots(a,T,p,2) for a in first]
    assert all(len(row)==1 for row in depth2)
    depth3=[roots(row[0],T*p,p,3) for row in depth2]
    assert all(len(row)==1 for row in depth3)
    depth4=[roots(row[0],T*p*p,p,4) for row in depth3]
    assert all(len(row)==1 for row in depth4)
    common=lambda depth: sorted({row[0] for row in depth}&
                                {(row[0]-d)%(T*p**(depth is depth3 and 2 or 3)) for row in depth})
    assert common(depth3)==[238977830,1463853418] and common(depth4)==[]
    x=power(S*d,p**4)[0]
    assert (x**4-12322*x*x+7921)%p**4==179*p**3
    mass=Fraction(713,T)+Fraction(4,T*(p+1))+Fraction(2*(p-1),T*p*p)
    assert mass==Fraction(531515772361,535985423640)
    # Conditional single-root even valuations truncated at exponent 8.
    finite=sum(Fraction(p-1,p**(j+1)) for j in (1,3,5,7))
    assert 0 < Fraction(1,p+1)-finite < Fraction(1,p**8)
    print("exhaustive root-digit walk through p^4; local density",mass)


def slope():
    def factors(n):
        out=[]
        i=2
        while i*i<=n:
            if n%i==0:
                out.append(i)
                while n%i==0:
                    n//=i
            i+=1
        if n>1:
            out.append(n)
        return out
    def phi(g,n):
        fs=factors(n)
        top,bot=1,1
        for k in range(len(fs)+1):
            for subset in combinations(fs,k):
                v=3**(g*n//prod(subset))-1
                if k%2:
                    bot*=v
                else:
                    top*=v
        assert top%bot==0
        return top//bot
    def odd_block(g,indices):
        z=prod(phi(g,n) for n in indices)
        return z//(z&-z)
    a0=2*odd_block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
    m=97*3**951*odd_block(1,(432,816,912,2448,5168,139536))
    B,C=3**92378,3**22610
    S,A=(B+C)//2,(B-C)//2
    n=a0
    u,v=S//m,A//n
    assert S%m==A%n==0
    M=(m*m+n*n)*(u*u+v*v)
    # Recover the literal Gaussian target from the two halves.
    x,rx=divmod(3*v+2*u-13*(3*n+2*m),26)
    y,ry=divmod(3*u-2*v-13*(-2*n+3*m),26)
    assert not (rx or ry)
    U=B+2*(x*x+y*y)
    z=isqrt(U*U-M)
    X,Y=U-z,U+z
    assert X*Y==M and U%2**32==174009051
    q=92737
    assert factors(q)==[q] and factors(1656)==[2,3,23]
    assert pow(3,1656,q)==1 and all(pow(3,1656//l,q)!=1 for l in (2,3,23))
    assert (X%q**2,Y%q)==(3527530006,83729)
    for s,t in ((-m,-289),(m,289)):
        assert (s*t+96*n)%q==(n*t-96*s)%q==0
    phi_q=phi(1,1656)
    assert gcd(X,phi_q)==q and gcd(Y,phi_q)==1
    D=lcm(139536,1656,1002)
    # Test A^D mod each literal factor without constructing A^D.
    assert gcd(X,pow(3,D,X)-1)==prod((5,13,41,8017,q))
    assert gcd(Y,pow(3,D,Y)-1)==1
    V=isqrt(2*B*B+25)
    J=isqrt(V*V-M)
    assert 2*(V-J)>X and V+J<5*X and X%6==1 and Y%6==3
    N,r,a=267693434114019453312,22206515082113635201,530820533305921
    assert 2*a*q<N and r*q%N==a and X*a>(V+J)*q
    primes=(73,1181,29,5501,53,956353)
    assert N==384*prod(primes)
    assert (X*r+Y*pow(r,-1,128)-54)%128==0 and r%6==1
    assert all((X*r+Y*pow(r,-1,p))%p in (2,p-2) for p in primes)
    print("independent accepted slope, both orientations, cyclotomic gcds and literal reconstruction")


{"1913":native,"1914":cubic,"1915":joint,"1916":slope}[argv[1]]()
