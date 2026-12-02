from array import array
from fractions import Fraction as F
from math import factorial, isqrt

B, Y, J, V = 2**28, 35801, 180, 10**30
N = B//2
prime = bytearray(b"\1")*N
prime[0] = 0
fac = array("H", [0])*(N//2)
for q in range(3, isqrt(B)+1, 2):
    if prime[q//2]:
        k = q*q//2
        prime[k::q] = bytes((N-1-k)//q+1)
        if k < len(fac):
            fac[k::q] = array("H", [q])*((len(fac)-1-k)//q+1)

def orders(p):
    a = b = n = (p-1)//2
    while n > 1:
        q = fac[n//2] or n
        while a % q == 0 and pow(9, a//q, p) == 1:
            a //= q
        while b % q == 0 and pow(5**18, b//q, p) == 1:
            b //= q
        while n % q == 0:
            n //= q
    return a, b

def up(n,d):
    return -(-n//d)

def ceil(x):
    return up(x.numerator,x.denominator)

def root(x):
    g = 10**40
    return F(isqrt(x.numerator*g*g//x.denominator)+1,g)

la = F(320000,45074619)
K0 = F(277,1000)
prior = K0*F(2484485959,10**9)**2/la**2
A0 = 1/(1-F(291803558458345998,10**24))
al = A0-1
be = A0*F(271772074279126736580-759407019371064967,10**24)
F0 = (al**2*F(7,20)+2*al*be*F(31,100)+be**2*K0
      +F(1123,200)*F(4*11**11,13**13)*F(13,100)**9)/la**2
mark = F(7,9)*(F(81,85)**2+F(1109,520200))

def add(dst, src, shift, n, d):
    for j,v in enumerate(src):
        dst[min(J,j+shift)] += up(n*v,d)

def conv(x,y):
    z = [0]*(J+1)
    for j,v in enumerate(x):
        if v:
            add(z,y,j,v,V)
    return z

def energy(row,a,b):
    e3=e5=t3=t5=F(0)
    for j,n in enumerate(row):
        if not n:
            continue
        k = root(F(2**j)) if j<J else None
        for e in range(4):
            for i in range(2):
                g=F(n,V)*F(47,16)*F(18,17)/3**e/5**i
                d3=1/a if k is None else min(1/a,4*k/a**2)
                d5=1/b if k is None else min(1/b,4*3**max(0,e-1)*k/b**2)
                e3+=g*(d3+(e+e*e)/a**2)
                e5+=g*(d5+(i+i*i)/b**2)
                t3+=g*e*e
                t5+=g*i*i
    return (root(F(3,2)*(e3+e5))+root(2*t3)/a+root(2*t5)/b)**2

def report(cutoff,count):
    assert sum(new)<=H<V
    test=E[:9]+[E[9]+ceil(2*F(E[1],factorial(9))*F(H,V)**9)]
    rows=[old]
    for j in range(1,9):
        rows.append([up(x,j) for x in conv(rows[-1],new)])
    rows.append([0]*J+[ceil(F(2*sum(old),factorial(9))*F(sum(new),V)**9)])
    expected={(2**26,2048):(112160557,72300716),
              (2**28,2048):(141307973,91088933),
              (2**28,1850):(150690910,97137310),(2**28,1750):(156131797,100644586),(2**28,1700):(159062551,102533793)}
    for L in ((2048,) if cutoff==2**26 else (2048,1850,1750,1700)):
        c=F(99,100)*F(693147,10**6)*L*2**50
        D=[energy(x,F(91,100)*c,F(621,1000)*c) for x in rows]
        result=[]
        for K in (F(2,3),K0):
            u=[F(x,V)*K/K0 for x in test]
            u[0]=F(test[0],V)+be**2*(K-K0)/la**2
            result.append(ceil(2*(10**18+1)*sum(root(mark*x*y)
                                              for x,y in zip(u,D))))
        assert tuple(result)==expected[cutoff,L]
        print(cutoff,count,L,*result,flush=True)

old=[V]+[0]*J
new=[0]*(J+1)
es=[V]+[0]*8
E=[ceil(V*F0)]+[0]*9
H=count=0
for p in range(7,B+1,4):
    if p==2**26+3:
        report(2**26,count)
    if not prime[p//2]:
        continue
    shift=(((p-1)//2)**2-1).bit_length()
    if p<=Y:
        add(old,old[:],shift,1,p)
        continue
    count+=1
    new[shift]+=up(V,p)
    v=up(V,p-1)
    r,s=orders(p)
    j=min(up(V*p,max(r,s)),V+up(V*p*(p-s),r*r*s),
          V+up(V*p*(p-r),s*s*r))
    k=up(prior.numerator*j,prior.denominator*(p-1)**2)
    for i in range(9):
        E[i+1]+=up(k*es[i],V)
    for i in range(8,0,-1):
        es[i]+=up(es[i-1]*v,V)
    H+=v
assert count==7313707
report(B,count)
