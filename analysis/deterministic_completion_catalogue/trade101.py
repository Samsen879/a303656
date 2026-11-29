from itertools import combinations, product
from math import isqrt, prod


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def inert():
    p=3
    while True:
        if prime(p):
            yield p
        p+=4


def vp(x,p):
    assert x
    j=0
    while x%p==0:
        j+=1
        x//=p
    return j


def good(x,p,e):
    r=x%p**e
    return r==0 or vp(r,p)%2==0


def powers(b,H):
    a=[1]
    while b*a[-1]<=H:
        a.append(b*a[-1])
    return a


def lower(H):
    return sorted({x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<H})


def survivors(H,rows):
    return [h for h in lower(H) if all(good(a-h,p,e) for p,e,a in rows)]


def first_depth(H,h,p):
    return 2*(vp(H-h,p)//2+1)


def needed(H,h,p,e,a):
    assert e%2==0 and good(a-H,p,e) and good(a-h,p,e)
    if (a-h)%p**e:
        return None
    if (a-H)%p**e:
        return e+2
    return first_depth(H,h,p)


def literal_depth(H,h,p,e,a):
    for k in range(e+2,max(e+2,first_depth(H,h,p))+3,2):
        if any(good(b-H,p,k) and not good(b-h,p,k)
               for b in range(a,p**k,p**e)):
            return k
    return None


def crt(pairs):
    M=prod(m for m,a in pairs)
    return M,sum(a*(M//m)*pow(M//m,-1,m) for m,a in pairs)%M


def construct(H,rows):
    X,Y=[],[]
    for p,e,a in rows:
        q=p**e
        assert p%4==3 and prime(p) and good(a-H,p,e)
        squares={x*x%q:x for x in range(q//2+1)}
        x,y=next((squares[(a-H-y*y)%q],y) for y in range(q//2+1)
                 if (a-H-y*y)%q in squares)
        X.append((q,x))
        Y.append((q,y))
    M,x=crt(X)
    N,y=crt(Y)
    assert N==M
    x,y=min(x,M-x),min(y,M-y)
    assert x or y
    n=H+x*x+y*y
    assert all(n%p**e==a for p,e,a in rows)
    assert H<n and 2*(n-H)<=M*M and not survivors(H,rows)
    return M,n,x,y


def protect(H,h):
    rows=[(3,2,H%9)]
    for s in survivors(H,rows):
        if s==h:
            continue
        q=next(p for p in inert() if p not in {3,7,*[r[0] for r in rows]}
               and (H-s)%p and (h-s)%p)
        rows.append((q,2,(s+q)%(q*q)))
    assert survivors(H,rows)==[h]
    assert all(needed(H,h,p,e,a) is None for p,e,a in rows[1:])
    return rows


def family(H,h,expected):
    base=protect(H,h)
    e=needed(H,h,*base[0])
    assert e==expected==literal_depth(H,h,*base[0])
    v=vp(H-h,3)
    a=(H if v%2 else h+3**(v+1))%3**e
    assert good(a-H,3,e) and not good(a-h,3,e) and a%9==H%9
    assert (H-h)%7 and first_depth(H,h,7)==2
    M,A,x,y=construct(H,[(3,e,a)]+base[1:])
    P,B,u,v=construct(H,base+[(7,2,(h+7)%49)])
    N=prod(p**k for p,k,b in base)
    assert (M//N,P//N)==(3**(e-2),49)
    print('H/h',H,h,'fixed rows',len(base),'added lift/fresh',M//N,P//N,
          'witness bits',A.bit_length(),B.bit_length())
    if H==28:
        print('small actual targets and square coordinates',A,x,y,B,u,v)


def palette(H,base):
    S=survivors(H,base)
    D=[abs(x-y) for x,y in combinations([H]+S,2)]
    fixed={p:(e,a) for p,e,a in base}
    special=set(fixed)
    for p in inert():
        if p>max(D):
            break
        if any(x%p==0 for x in D):
            special.add(p)
    generic=[]
    for p in inert():
        if p not in special:
            generic.append(p)
        if len(generic)==len(S):
            break
    return S,sorted(special|set(generic))


def dp(H,S,base,P,override=None):
    D=[abs(x-y) for x,y in combinations([H]+S,2)]
    fixed={p:(e,a) for p,e,a in base}
    T={0:(1,[])}
    for p in P:
        e,a=fixed.get(p,(0,0))
        v=max(vp(x,p) for x in D)
        E=max(e+2,2*((v+1)//2+1))
        if override and p in override:
            E=override[p]
        masks={}
        for d in range(e+2,E+1,2):
            for b in range(a,p**d,p**e):
                if not good(b-H,p,d):
                    continue
                mask=sum(1<<j for j,h in enumerate(S) if not good(b-h,p,d))
                if mask:
                    masks.setdefault(mask,(p**(d-e),(p,d,b)))
        fresh=dict(T)
        for x,(w,rows) in T.items():
            for y,(u,r) in masks.items():
                z=x|y
                if z not in fresh or w*u<fresh[z][0]:
                    fresh[z]=w*u,rows+[r]
        T=fresh
    return T[(1<<len(S))-1]


def multi():
    H,base=3**3+5,[(3,2,5)]
    S,P=palette(H,base)
    cost,rows=dp(H,S,base,P)
    broad=sorted(set(P)|{p for p in range(3,100,4) if prime(p)})
    assert dp(H,S,base,broad,{3:6})[0]==cost
    matrix={p:(e,a) for p,e,a in base}
    matrix.update({p:(e,a) for p,e,a in rows})
    M,n,x,y=construct(H,[(p,e,a) for p,(e,a) in matrix.items()])
    assert M==9*cost and not survivors(H,list((p,e,a) for p,(e,a) in matrix.items()))
    shallow,more=dp(H,S,base,P,{3:2})
    assert cost==9*49*121*361 and shallow==49*121*361*529
    assert rows==[(3,4,41),(7,2,3),(11,2,17),(19,2,23)]
    assert (n,x,y)==(4330288803465257,64711356,11946933)
    assert construct(H,base+more)[0]==9*shallow
    print('multi',H,S,P,'least lift/fresh factor',cost,'without lift',shallow,
          'rows',rows,'target',n,x,y)

    H,S=28,[2,8,14]
    assert all(h in lower(H) for h in S)
    assert min(sum(good(a-h,3,2) for h in S)
               for a in range(9) if good(a-H,3,2))==1
    assert all(not good(29-h,3,4) for h in S) and good(29-H,3,4)


def controls():
    for H,h,p,e,a,want in (
            (28,2,3,2,2,4),(28,10,3,2,2,None),
            (32,4,7,0,0,2),(28,10,3,0,0,4)):
        assert h in lower(H)
        assert needed(H,h,p,e,a)==literal_depth(H,h,p,e,a)==want


if __name__=='__main__':
    controls()
    for H,h,e in ((28,10,4),(19684,10,4),(244,82,6),(2188,730,8)):
        family(H,h,e)
    multi()
