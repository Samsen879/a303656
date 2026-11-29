from itertools import product
from math import lcm, prod


def vp(x,p):
    assert x
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def good(x,p,e):
    r=x%p**e
    if not r or p%4==1:
        return True
    j=vp(r,p)
    if p==2:
        return j+1==e or (r>>j)%4==1
    return j%2==0


def passes(a,c,d,E):
    return all(good(a-pow(3,c,p**e)-pow(5,d,p**e),p,e)
               for p,e in E.items())


def crt(pairs):
    M=prod(m for m,b in pairs)
    return sum(b*(M//m)*pow(M//m,-1,m) for m,b in pairs)%M


def compress(a,c,d,E):
    assert passes(a,c,d,E)
    L=lcm(2,*(p-1 for p in E if p!=2))
    s={}
    for p in E:
        j=1
        while pow(5,L,p**j)==1:
            j+=1
        s[p]=j-1
    J=prod(p**s[p] for p in E)
    P=prod((p-1)*p**(s[p]-1) for p in E if p!=3)
    v=s.get(3,0)
    c0=c if c<v else v+(c-v)%P
    d0=d%L
    assert pow(3,c0,J)==pow(3,c,J)
    assert pow(5,d0,J)==pow(5,d,J)
    pair=[]
    for p,e in E.items():
        if e<=s[p]:
            continue
        k=min(e,s[p]+2)
        m=p**k
        for t in range(p*p):
            r=(a-pow(3,c0,m)-pow(5,d0+L*t,m))%m
            decided=r and (p!=2 or vp(r,2)+2<=k)
            if good(r,p,k) and (e==k or decided):
                pair.append((p*p,t))
                break
        else:
            raise AssertionError((p,e,s[p]))
    d1=d0+L*crt(pair)
    assert c0<v+J and d1<L*prod(p*p for p in E)
    assert passes(a,c0,d1,E)
    return c0,d1,J,L


def factors(m):
    out={}
    p=2
    while p*p<=m:
        if m%p==0:
            v=vp(m,p)
            out[p]=v
            m//=p**v
        p+=1
    if m>1:
        out[m]=1
    return out


def powers(b,X):
    v=[1]
    while b*v[-1]<=X:
        v.append(b*v[-1])
    return v


def labels(X):
    return sorted({x+y for x,y in product(powers(3,X),powers(5,X)) if x+y<=X})


def firsts(S,E):
    M=prod(p**e for p,e in E.items())
    return [next((h for h in S if all(good(a-h,p,e) for p,e in E.items())),0)
            for a in range(M)]


def census(B=1600,X=600,Z=7):
    S=labels(X)
    least={}
    crossed=0
    largest=0
    moduli=0
    for m in range(1,B+1):
        if m*m>B:
            break
        f=factors(m)
        if any(p%4!=3 for p in f):
            continue
        for a in range(B.bit_length()):
            M=m*m*2**a
            if M>B:
                break
            E={p:2*e for p,e in f.items()}
            if a:
                E[2]=a
            L={p:e for p,e in E.items() if p<=Z}
            K=prod(p**e for p,e in L.items())
            large=[p for p in E if p>Z]
            small,full=firsts(S,L),firsts(S,E)
            moved=[0]*K
            for n,h in enumerate(full):
                if not h:
                    continue
                h0=small[n%K]
                assert h0 and h0<=h
                if h0<h:
                    assert any((n-h0)%p==0 and not good(n-h0,p,E[p])
                               for p in large)
                    moved[n%K]+=1
                    crossed+=1
                least[h]=min(least.get(h,(B+1,0)),(M,n))
            assert max(moved)<=sum(M//(K*p) for p in large)
            moduli+=1
            largest=max(largest,max(full))
    assert (moduli,len(least),largest,crossed)==(45,8,34,462)
    assert least=={2:(1,0),4:(4,1),6:(16,0),8:(36,1),10:(144,50),
                   14:(288,0),26:(576,574),34:(1152,866)}
    print('census modulus count, attained endpoints, largest in window,'
          ' strict fibre moves',moduli,len(least),largest,crossed)
    print('least pairs',sorted(least.items()))


def native():
    E={2:17,3:12,7:8}
    c,d=1000,20000
    H=3**c+5**d
    x,y,J,L=compress(H,c,d,E)
    assert (x,y,J,L)==(16,8594,504,6)
    M=prod(p**e for p,e in E.items())
    n=H+M*M
    assert n%M==H%M and 3**x+5**y<H
    print('compress true endpoint class',c,d,'to',x,y,'J,L',J,L)
    for c,d in ((0,3),(1,15),(2,1),(24,81),(111,118)):
        H=3**c+5**d
        for a in (H,H+1,H+2,H+3**6):
            if passes(a,c,d,E):
                x,y,_,_=compress(a,c,d,E)
                assert passes(a,x,y,E)


def independent():
    S=labels(14)
    seen=[]
    for M in range(1,289):
        square={x*x%M for x in range(M)}
        norm={(x+y)%M for x in square for y in square}
        E=factors(M)
        literal=[next((h for h in S if (a-h)%M in norm),0) for a in range(M)]
        assert literal==firsts(S,E)
        seen.extend((M,a) for a,h in enumerate(literal) if h==14)
    assert min(seen)==(288,0)
    assert 14==3**2+5 and 288==14+7**2+15**2
    assert all(any(not good(288-h,p,e) for p,e in ((2,5),(3,2)))
               for h in S if h<14)
    print('literal all-modulus optimum at H=14',min(seen),'true target',288)


if __name__=='__main__':
    native()
    census()
    independent()
