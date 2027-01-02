# Replay here: python3 -I -B -S code/lowexception_check.py
# Small checks of the charges, independent of the upper-bound recurrences.
from pathlib import Path
from fractions import Fraction as F
from math import prod,gcd,lcm
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_low import Q,P,R,fact,weight,parse,gamma16
from lowexception_height import END,K
from lowexception_price import allcaps
def directions(p,h,g):
    m=(p-1)//2
    D=lcm(h,g)
    C=m//D
    n=gcd(h,g)
    k=D//n
    assert p==2*D*C+1
    both=0
    for a in (0,1):
        for b in (0,1):
            x=(-3**a*pow(5,-b,p))%p
            allowed=pow(3,a*m,p)*pow(5,b*m,p)%p==p-1
            assert (pow(x,D,p)==1)==allowed
            both+=allowed
    assert both in (0,2)
    w=m
    for e in P:
        while w%e==0:w//=e
    s=m//w
    count=0
    for t in (1,4,16,64,256,1024,4096):
        first=C*gamma16(h,g)<=16*t
        second=4*C*C*p<=n*n*(2*t-1)**2
        third=(t*n>=C and
               (208*C*n)**3*k*k<=D*(100*(t*n-C))**3 and
               4*D*C*n<=p*(t*n-C))
        if first or second or third:
            assert w**3<=C**3<=t**3*D<=t**3*s
            count+=1
        if t>=4 and 21**3*C**3*k*k<=D*(10*t)**3:
            assert third
    return (both==0,count)
def one(p,h,g):
    M=(p-1)//2
    D=lcm(h,g)
    C=M//D
    u,v=sorted((h,g))
    assert M==D*C and M%2 and C%2
    q=max(fact(D))
    assert q in Q
    w=M
    for t in P:
        while w%t==0:w//=t
    m=M//w
    f=fact(m)
    s=max(f)
    z=m//s**f[s]
    r=D//q**fact(D)[q]
    assert 37<=q<=s and C%w==0 and m%D==0 and z%r==0
    i=weight(fact(r));b=weight(fact(z))
    assert i<=b
    gam=F(gamma16(h,g),16)
    assert 1<=gam<=F(D,v) and C*gam<=M//v
    j=p.bit_length()-1
    k=D//gcd(h,g)
    T=caps[j]
    tau=min(1,T*b/(C*gam*i)) if w<=T else 0
    rho=b/(C*gam*i) if w==1 and s==q else 0
    assert 0<=rho<=tau<=1
    assert tau*i*gam/D<=T*b/M
    assert C*gam>T or tau==1
    if u>4096:
        a=u.bit_length()-1
        t=next(t for t in END if t>=max(fact(u)))
        logs[a,t]=logs.get((a,t),0)+j
        assert logs[a,t]*K<=mass[a,t]
    return (s>q,w>1,C*gam<=T,gam>1,k>1,*directions(p,h,g))
def labels():
    global caps,mass,logs
    logs={}
    mass={}
    for line in (R/"lowexception_height.txt").read_text().splitlines():
        tag,*z=line.split()
        if tag=="support":
            a,*x=map(int,z)
            for t,y in zip(END,x):mass[a,t]=y
    caps=allcaps(F(1,8),F(1))
    test=[]
    for path in sorted(R.glob("lowexception_low_*.txt")):
        _,points,_=parse(path)
        for p,(t,s,q,h,g,f) in points.items():
            test.append(one(p,h,g))
    D=16199042788163235
    test.append(one(82*D+1,D,D//3))
    print("labels",len(test),*map(sum,zip(*test)),len(logs))
def sieve():
    count=0
    for D in range(37,462,2):
        for m in (0,1,2,3,5,10,16):
            T=prod(P[:m])
            beta=prod((F(t-1,t) for t in P[:m] if D%t),start=F(1))
            H=0
            for x in range(1,500):
                assert H<=beta*x/2+((1<<m) if m else F(1,2))
                if x%2 and gcd(2*x*D+1,T)==1:H+=1
                count+=1
    print("residue",count)
def sums():
    step=0
    for k in range(1,14):
        n=1<<k
        assert sum(F(1,t) for t in range(n+1,2*n,2))<F(347,1000)
        step+=1
    # For the second interval of (4344) use exact short tests.
    for m in range(1,11):
        for z in range(-4,12):
            b=1<<max(z,0)
            y=sum((F(1,t) if t<=b else F(1,t*max(1,m-max(z,0)))) for t in range(1,1<<m,2))
            assert y<=F(1347+347*max(0,z),1000)
            step+=1
    for expo in (F(23,200),F(1,8),F(1,7)):
        c=allcaps(expo,F(1))
        for w in (1,251,499,997,16381,251**2,65537,1000003):
            y=F(0)
            for j in range(47,256):
                y+=c[j]*(w<=c[j])-c[j-1]*(w<=c[j-1])
                assert y+c[46]*(w<=c[46])==c[j]*(w<=c[j])
                step+=1
    print("sum",step)
if __name__=="__main__":
    assert __debug__
    labels()
    sieve()
    sums()
