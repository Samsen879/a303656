"""Independent exact Wave 180 controls."""
import ast
from fractions import Fraction as F
from itertools import product
from math import factorial,gcd,isqrt
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def constants(pr,names):
    tree=ast.parse((ROOT/f"sources/{pr}/check.py").read_text())
    return {n.targets[0].id:ast.literal_eval(n.value) for n in tree.body
            if isinstance(n,ast.Assign) and len(n.targets)==1
            and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names}

def kernel_height():
    data=constants(1847,{"E","S","BASE"})
    E,S=data["E"],data["S"]
    a,b=data["BASE"]
    assert 2**26<a+15*b and a+16*b<2**27
    # Strict rational envelopes above the coefficient and for the frozen cutoff.
    assert 2*30**6*3**5*16*3*40*20*200<3*10**18
    for value,target in ((F(7,3),10),(F(2),4),(F(5),120)):
        term=total=F(1)
        for j in range(1,18):
            term*=value/j
            total+=term
        assert total>target
    assert 3+203*F(7,3)<477 and 6+230*F(7,3)<543
    assert 3*10**18*10**203*477**2*543<E<10**230
    m=1439**2
    def mm(A,B):
        return tuple(sum(A[2*i+j]*B[2*j+k] for j in range(2))%m
                     for i,k in product(range(2),repeat=2))
    B=(a,250*b,b,a)
    A=(1,0,0,1)
    for bit in bin(E+S*712015)[2:]:
        A=mm(A,A)
        if bit=="1":
            A=mm(A,B)
    Z=A[2]
    assert (100*Z**4+36*Z*Z+5)%m==389969==271*1439
    W=100*4**4+36*4*4+5
    assert W==2909*9 and 809**2-2909*15**2==-44
    print("rational height constants, modular matrix odd valuation",389969)

def gram():
    M,a=1512,287
    X=5**2880
    x,Y=3*X//5+5,X//100+19
    labels=[[3**c+5**d for c in cs] for cs,d in (
        ((1000,1008,1016),224),((2000,2008,2016),296))]
    assert all(s%7 for ss in labels for s in ss)
    modulus=19*31
    # The full four-component polynomial equals the product of the two gates.
    def profile(n,ls):
        return F(sum((n-s)%19!=0 and (n-s)%31!=0 for s in ls),len(ls))*F(19*31,18*30)
    values=[profile(n,labels[0])*profile(n,labels[1]) for n in range(modulus)]
    haar=sum(values)/modulus
    left,right=(x-a)//M,(x+Y-a)//M
    def prefix(j):
        q,r=divmod(j,modulus)
        return q*sum(values)+sum(values[(a+M*i)%modulus] for i in range(1,r+1))
    endpoint=prefix(right)-prefix(left)-(right-left)*haar
    assert (haar,endpoint)==(F(529511,524880),F(-419957,874800))
    # An additional shared phase control: averaged over complete joint periods,
    # all mixed distinct primitive conductors are orthogonal.
    def component(s,d,n):
        x=F(1)
        for p in (19,31):
            if d%p==0:
                x*=F(1-p*((n-s)%p==0),p-1)
        return x
    for d,e in product((1,19,31,589),repeat=2):
        if d!=e:
            assert sum(component(labels[0][0],d,n)*component(labels[1][1],e,n)
                       for n in range(modulus))==0
    print("direct physical prefix difference and primitive-component control",haar,endpoint)

def red(a,r,b):
    while True:
        t=(r+(a-1)//2)%a-(a-1)//2
        k=(t-r)//a
        b+=2*k*r+k*k*a
        r=t
        if a<=b:
            return a,abs(r) if a==b else r,b
        a,r,b=b,-r,a

def square(D,f):
    a,r,b=f
    t=next(t for t in range(150) if gcd(a+2*r*t+b*t*t,2*D)==1)
    A,R=a+2*r*t+b*t*t,r+b*t
    if A==1:
        return 1,0,D
    q,v=divmod(R*R+D,A)
    assert not v
    R=(R-A*q*pow(2*R,-1,A))%(A*A)
    B,v=divmod(R*R+D,A*A)
    assert not v
    return red(A*A,R,B)

def conductor():
    C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    D=C*65**2
    assert not rem and C%8==1
    for p,u,v in ((5,1,13),(13,41,5)):
        a=u*u+C*v*v
        r=65*u*pow(v,-1,a)%a
        b,rem=divmod(r*r+D,a)
        assert not rem
        assert square(D,(a,r,b))==(p*p,0,D//(p*p))
        # For p-1 with v2=2, -1 has square roots but no fourth roots.
        assert any(pow(x,2,p)==p-1 for x in range(1,p))
        assert all(pow(x,4,p)!=p-1 for x in range(1,p))
    controls=[]
    for C,f,W,want in ((145,17,(19,-3,2206),(5,29)),
                       (73,37,(83,24,1211),(1,73)),
                       (777,97,(293,-27,24954),(21,37))):
        A,R,B=W
        t=R*pow(f,-1,A)%A
        d,n,b=square(C,(A,t,(t*t+C)//A))
        fact=(d,b) if n==0 else ((d//2,2*b-d//2) if 2*n==d else (d-n,d+n))
        assert tuple(sorted(fact))==want
        d,r,s=square(C*f*f,square(C*f*f,W))
        assert d*s-r*r==C*f*f
        controls.append(want)
    print("independent Hensel class squares for literal targets 5,13; projected controls",controls)

kernel_height()
gram()
conductor()
