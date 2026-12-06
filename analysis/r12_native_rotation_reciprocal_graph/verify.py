E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
P = (41,613,1301)

def bit(a,p):
    t = pow(a%p,(p-1)//2,p)
    assert t in (1,p-1)
    return int(t!=1)

def vu(n,p):
    n %= p**3
    assert n
    a = 0
    while n%p==0:
        n //= p
        a += 1
    return a,n%p

def menu(p,s):
    m = p**3
    u,v,z,w = [pow(b,e,m) for b,e in zip(
        (3,3,5,5),((K+U)//2,K//2,U//2,(U+W)//2))]
    (a,g),(b,h) = vu(u*u+z*z,p),vu(v*v+w*w,p)
    C = pow(3,U//2,p)*pow(5,W//2,p)%p
    if not a or not b:
        e,t = (a,g) if a else (b,h)
        return {bit(t*(1+s*C)*2*(3 if a else 1),p)} if e%2 else set()
    assert C in (1,p-1) and bit(3,p)==0
    if (C-s)%p==0:
        return {bit(t,p) for e,t in ((a,g),(b,h)) if e%2}
    return {bit(g*h,p)} if (a+b)%2 else set()

assert [menu(p,1) for p in P]==[{0},{1},{1}]
assert menu(613,-1)==set()
assert [(bit(p,5),bit(p,67),bit(2,p)) for p in P] == \
       [(0,1,0),(1,0,1),(0,1,1)]
deg = [sum(bit(r,p) for r in P if r!=p)%2 for p in P]
assert deg==[1,0,1]
assert [d^next(iter(menu(p,1))) for p,d in zip(P,deg)]==[1,1,0]
print("PASS")
