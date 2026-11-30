import ast
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def data(path,key):
    tree=ast.parse((ROOT/path).read_text())
    expr=next(n.value for n in tree.body if isinstance(n,ast.Assign) and
              any(isinstance(t,ast.Name) and t.id==key for t in n.targets))
    if isinstance(expr,ast.Call):
        return int(ast.literal_eval(expr.args[0]))
    return ast.literal_eval(expr)

def factor(n):
    out=[]
    r=2
    while r*r<=n:
        e=0
        while n%r==0:
            n//=r
            e+=1
        if e:
            out.append((r,e))
        r+=1 if r==2 else 2
    if n>1:
        out.append((n,1))
    return out

def frozen():
    rows=data("sources/pr-213/verify_nine.py","ROWS")
    congruences=[(0,25034856)]+[(r,n) for _,_,_,r,n in rows]
    M=lcm(*(n for _,n in congruences))
    prime_powers={}
    for r,n in congruences:
        for p,e in factor(n):
            pe=p**e
            old,old_r=prime_powers.get(p,(1,0))
            assert (r-old_r)%min(old,pe)==0
            if pe>old:
                prime_powers[p]=(pe,r%pe)
    R=sum(r*(M//n)*pow(M//n,-1,n) for n,r in prime_powers.values())%M
    assert all(R%n==r for r,n in congruences)
    return R,M

def matmul(a,b,m):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%m
                 for i in range(2) for j in range(2))

def matpow(v,j,m):
    a=(1,0,0,1)
    for bit in bin(j)[2:]:
        a=matmul(a,a,m)
        if bit=="1":
            a=matmul(a,v,m)
    return a

from fractions import Fraction as F
from math import factorial, isqrt

def richert():
    a,b,k=F(54,1000),F(225,1000),F(233,1000)
    lam=F(5,8)
    assert 4*a==F(216,1000)<k and k-b==F(8,1000)
    assert lam*(6-F(99,100)/b)==1
    assert F(493,2000)-(F(12,1000)+k)==F(3,2000)
    turn=k-3*a
    assert a<turn<k-a<b
    upper=F()
    for lo,hi in ((a,turn),(turn,k-a),(k-a,b)):
        step=(hi-lo)/400
        for j in range(400):
            l,r=lo+j*step,lo+(j+1)*step
            upper+=step*(1/l-1/b)*max(F(1,3),a/(k-r))
    assert upper<F(2,5)
    log3_lower=2*sum(F(1,2)**(2*j+1)/(2*j+1) for j in range(3))
    assert log3_lower>F(13,12)
    assert log3_lower/4-lam*upper>F(1,48)
    assert sum(F(3,2)**j/factorial(j) for j in range(5))>b/a
    print("Richert integral certified below",f"{(10**6*upper).__ceil__()}/1000000",
          "split exponents",turn,k-a,"margin >1/48")

def matveev():
    C=F(14,10)*30**6*3**5*4**2*3
    assert C<10**14 and C*10**46*10**46*100<10**108
    B=10**20
    Lmax=29*B**2
    Cmax=6*B**2
    assert Lmax<10**42 and Lmax*Cmax<10**83
    assert (12*10**42+3)*66<10**45
    assert 2*(249+10**45)+4*(126+9)<10**46
    assert 2*27<100
    assert 32*10**83+1+24*B*B<10**87
    m0=10**116
    force=87*3+10**108*(1+118*3)
    assert force<2*m0 and F(10**108,m0)<2
    print("Matveev coefficient bound",C,"times heights <10^108; initial comparison PASS")

def native():
    R,M=frozen()
    path="sources/pr-1407/verify.py"
    assert (R,M)==(data(path,"R"),data(path,"M")) and R>10**116
    be=(39480499,250*2496966,2496966,39480499)
    assert all(matpow(be,M,m)==(1,0,0,1) for m in (4,25,4259**2))
    assert matpow(be,R,4)==(1,0,0,1)
    z=matpow(be,2*R,25)[2]
    assert z==8 and (404*z*z-24*z+81)%25==20
    mod=4259**2
    z=matpow(be,2*R,mod)[2]
    assert (2*(500*z**4+180*z*z)+73)%mod==17108403
    a,b,L,C,H,Z=6,1,169,41,51,4
    V=L*Z-3*a*b
    delta=13*H-V
    F0=L*C-9*a*a*b*b
    assert delta==5 and delta*(2*V+delta)==F0
    assert 348**2+99**2==500*Z**4+180*Z**2+25
    assert (250*81-404)**2+9000*16==394007716
    assert isqrt(1+250*Z*Z)**2!=1+250*Z*Z
    print("literal Z mod 25 = 8, e73 = 17108403; square-bound saturation and resultant PASS")

if __name__=="__main__":
    richert()
    matveev()
    native()
