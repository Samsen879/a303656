from collections import Counter, defaultdict
from itertools import combinations
from math import ceil, lcm, isqrt

def primes(n):
    flags = bytearray(b'\1')*(n+1)
    flags[:2]=b'\0\0'
    for q in range(2,isqrt(n)+1):
        if flags[q]:
            flags[q*q::q]=b'\0'*(1+(n-q*q)//q)
    return [i for i,v in enumerate(flags) if v]

def factors(n):
    out = {}
    q = 2
    while q*q <= n:
        while n%q==0:
            n//=q
            out[q]=out.get(q,0)+1
        q+=1
    if n>1: out[n]=1
    return out

def order(base,p):
    if base%p==0: return 1
    o=p-1
    for q in factors(o):
        while o%q==0 and pow(base,o//q,p)==1: o//=q
    if p%4==1 and pow(base,o,p*p)!=1: o*=p
    return o

def reduced_core(Y):
    rows={p:(order(9,p),order(pow(5,18),p)) for p in primes(Y) if p>=5}
    while True:
        high={}
        for p,ab in rows.items():
            for i,a in enumerate(ab):
                for q,e in factors(a).items():
                    if (i,q) not in high or high[i,q][0]<e:
                        high[i,q]=(e,{p})
                    elif high[i,q][0]==e:
                        high[i,q][1].add(p)
        remove={p for (_,q),(_,group) in high.items() if len(group)<q for p in group}
        if not remove: return rows
        rows={p:ab for p,ab in rows.items() if p not in remove}

def benchmark():
    C=reduced_core(20483)
    B={p:ab for p,ab in C.items() if all(a%19 for a in ab)}
    M,N=(lcm(*(ab[i] for ab in B.values())) for i in (0,1))
    assert (len(B),len(C),M,N)==(82,107,1206079875,134008875)
    classes=defaultdict(list)
    caps={}
    for p,(a,b) in C.items():
        if p in B: continue
        assert p%4==3 and 19*M%a==19*N%b==0
        x,y=pow(9,M,p),pow(5,18*N,p)
        assert (x,y)!=(1,1) and pow(x,19,p)==pow(y,19,p)==1
        direction='x' if y==1 else ('y' if x==1 else next(k for k in range(1,19) if pow(y,k,p)==x))
        classes[direction].append(p)
        if 1 in (x,y):
            caps[p]=0
            continue
        G=[pow(x,j,p) for j in range(19)]
        rep={}
        for z in range(1,p):
            if z not in rep:
                for v in G: rep[z*v%p]=z
        caps[p]=max(Counter((rep[z],rep[(1-z)%p]) for z in range(2,p)).values())
    return list(classes.values()),caps

def bound(p,m,sizes,P):
    d,*v=sorted(sizes,reverse=True)
    def guaranteed(a,b):
        return max(0,*(t*(min(p,a+b-t)-d) for t in range(1,min(a,b)+1)))
    star=sum(guaranteed(v[0],b) for b in v[1:])
    prefixes=0
    w=0
    for j,b in enumerate(v,1):
        w+=sum(guaranteed(a,b) for a in v[:j-1])
        prefixes=max(prefixes,(2*w+j-1)//j)
    k=v.count(2)
    rigid=(k-1+sum(guaranteed(2,b) for b in v if b!=2)) if p>3 and d==3 and k>=5 else 0
    return p*m+P-d*(m-d)-max(star,prefixes,rigid)

if __name__=='__main__':
    C,cap=benchmark()
    assert sorted(map(len,C))==[1]*8+[2]*2+[3]*3+[4]
    flat=sum(C,[])
    assert len(flat)==25
    for m,expected in ((20,359),(21,360),(22,371)):
        hi=-1
        for removed in combinations(flat,25-m):
            absent=set(removed)
            s=[len([r for r in c if r not in absent]) for c in C]
            hi=max(hi,bound(19,m,[x for x in s if x],sum(cap[r] for r in removed)))
        assert hi==expected,(m,hi)
        print(m,hi)
    print('PASS rebuilt native order classes and finite upper bounds')
