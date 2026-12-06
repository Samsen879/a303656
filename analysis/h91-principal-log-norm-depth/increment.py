from math import gcd

d,g = map(int,input().split())
assert g == 600836544
for p,aux in ((8566145281,1412097157),
              (67763063787851521,53435137531170445)):
    h,M = p-1,p**6
    def mul(u,v):
        a,b=u
        c,f=v
        return ((a*c-49284*b*f)%M,(a*f+b*c-356*b*f)%M)
    def sub(u,v):
        return tuple((a-b)%M for a,b in zip(u,v))
    def D(k,t):
        u,v=(2,0),t
        for bit in bin(k)[2:]:
            w=sub(mul(u,v),t)
            if bit=="1":
                u,v=w,sub(mul(v,v),(2,0))
            else:
                u,v=sub(mul(u,u),(2,0)),w
        return u
    def norm(a,b):
        return (a*a-356*a*b+49284*b*b)%M
    def exact(a,e):
        return gcd(a,p**(e+1))==p**e

    assert exact(D(15*g*d,(38,0))[0]-1,1)
    assert exact(D(1152*h,(38,0))[0]-2,2)
    a,b=D(h,(0,1))
    assert gcd(a-2,b,p*p)==p*p
    assert exact(b,2) and exact(norm(a-2,b),4)
    for m,n,e in ((5,11,4),(25,11,4),(aux,1,5)):
        a,b=D(m*h,(0,1))
        c,f=D(n*h,(0,1))
        assert exact(norm(a-c+356*f,b+f),e)
    print(p,"PASS literal norm depths 4,4 and auxiliary depth 5")
