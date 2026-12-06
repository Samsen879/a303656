from math import prod, isqrt

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
L = U//2
phi = prod(p**(e-1)*(p-1)
           for p,e in ((3,2),(5,2),(7,1),(13,1),(17,1)))
assert K%U==W%U==0 and L%2==1 and (W//2)%2==0
assert (L+W,phi,2*(W//U)*phi) == \
       (156026934492975,138240,61966999572480)

def ch(a,p):
    t = pow(a%p,(p-1)//2,p)
    assert t in (1,p-1)
    return 1 if t==1 else -1

for p,i,vals,want in (
    (701,0,(26,2,566),(1,-1,-1,-1,1)),
    (53,1,(49,51,30),(-1,-1,-1,-1,1)),
):
    assert all(p%d for d in range(2,isqrt(p)+1))
    m = p*p
    u,v,z,w = [pow(b,e,m) for b,e in zip(
        (3,3,5,5),((K+U)//2,K//2,U//2,(U+W)//2))]
    h = ((u*u+z*z)%m,(v*v+w*w)%m)
    assert h[i]%p==0 and h[i]!=0 and h[1-i]%p!=0
    c = pow(3,L,p)*pow(5,W//2,p)%p
    g = h[i]//p
    assert (g,h[1-i]%p,c)==vals
    assert (ch(p,5),ch(p,67),ch(3,p),
            ch(g*(1+c),p),ch(g*(1-c),p))==want
print("PASS")
