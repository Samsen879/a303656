"""Rebuild true row periods and forbidden-y lookup tables."""
from math import gcd,lcm,isqrt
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

