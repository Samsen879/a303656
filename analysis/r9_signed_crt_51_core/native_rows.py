"""Rebuild true row periods and forbidden-y lookup tables."""
from math import gcd,lcm,isqrt
from sys import argv
def factors(n):
    f={}
    for d in range(2,isqrt(n)+1):
        if d*d>n:break
        while n%d==0:
            f[d]=1+f.get(d,0);n//=d
    if n>1:f[n]=1
    return f
def order(g,p):
    if g%p==0:return 1
    n=p-1
    for q in factors(n):
        while n%q==0 and pow(g,n//q,p)==1:n//=q
    if p%4==1 and pow(g,n,p*p)!=1:n*=p
    return n
def row(p):return (p,order(9,p),order(5**18,p))
def core(Y):
    f=bytearray(b'\1')*(Y+1);f[:2]=b'\0\0'
    for p in range(2,isqrt(Y)+1):
        if f[p]:f[p*p::p]=b'\0'*(1+(Y-p*p)//p)
    rows=[row(p) for p in range(5,Y+1) if f[p]]
    rows=[(p,a,b) for p,a,b in rows if p>=max(factors(lcm(a,b)))**2]
    while True:
        top={}
        for p,a,b in rows:
            for i,n in enumerate((a,b)):
                for q,e in factors(n).items():
                    if (i,q) not in top or top[i,q][0]<e:top[i,q]=(e,{p})
                    elif top[i,q][0]==e:top[i,q][1].add(p)
        drop={p for (_,q),(_,S) in top.items() if len(S)<q for p in S}
        if not drop:return rows
        rows=[r for r in rows if r[0] not in drop]

def key_limit(rows,h):
    moduli={1}
    for p,a,b in rows:
        d=gcd(b,h)
        moduli|={lcm(d,e) for e in moduli}
    return sum(moduli)

arg=argv[1:]
if arg[0]=="--small":
    R=[row(p) for p in (7,13,11,19)]
    arg=arg[1:]
else:
    assert not core(12250)
    R=core(12251)
    assert len(R)==51 and all(p%4==3 for p,a,b in R)
    assert tuple(lcm(*(r[i] for r in R)) for i in (1,2))==(70945875,7882875)
    for X,Y,want in [(2027025,225225,26384),(2149875,238875,27659)]:
        A=[(p,a,b) for p,a,b in R if X%a==0 and Y%b==0]
        B=[r for r in R if r not in A]
        assert key_limit(A,6825)+key_limit(B,6825)==want
c,d,N=map(int,arg)
print(len(R))
for p,a,b in R:
    m=p if p%4==3 else p*p
    ys=[0] if p==5 else [pow(5,d+18*j,m) for j in range(b)]
    yd={v:j for j,v in enumerate(ys)}
    assert len(ys)==len(yd)==b
    hit=[yd.get((N-pow(3,c+2*i,m))%m,-1) for i in range(a)]
    print(p,a,b,*hit)
