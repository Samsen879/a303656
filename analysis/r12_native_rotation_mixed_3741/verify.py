E,U,V = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
exps = (E//2,(K+U)//2,K//2,U//2,(U+V)//2)

def row(p):
    return [pow(b,e,p) for b,e in zip((3,3,3,5,5),exps)]

def sq(a,p):
    return pow(a%p,(p-1)//2,p)==1

def vu(n,p):
    n %= p**3
    assert n
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e,n%p

for p,root,tab,chars in (
    (37,6,[(1,21),(1,13),(0,33),(2,15)],[1,0,1,0]),
    (41,9,[(0,15),(1,39),(1,1),(0,11)],[0,1,1,0]),
):
    m = p**3
    i = next(a for a in range(root,m,p) if a*a%m==m-1)
    x,u,v,z,w = row(m)
    assert [vu((v+s*t*i*w)*(u-t*i*z),p)
            for s in (1,-1) for t in (1,-1)] == tab
    assert [sq(g,p) for a,g in tab] == chars

assert sq(37,41) and sq(41,37)
assert [(sq(p,5),sq(p,67)) for p in (37,41)] == \
       [(False,True),(True,False)]

def mul(a,b,m):
    x,y = a
    z,w = b
    return (x*z-y*w)%m,(x*w+y*z)%m

def pw(a,n,m):
    r = (1,0)
    while n:
        if n&1:
            r = mul(r,a,m)
        a = mul(a,a,m)
        n //= 2
    return r

def gens(m):
    a,b = pow(37,-1,m),pow(41,-1,m)
    return (35*a,-12*a),(9*b,-40*b)

def D(m):
    a,b = gens(m)
    c,d = mul((0,1),mul(pw(a,72,m),pw(b,273,m),m),m)
    x,u,v,z,w = row(m)
    return (4*x*x-u*u-v*v-z*z-w*w
            +2*(c*(u*v-z*w)+d*(u*w+z*v)))%m

assert [D(p) for p in (5,67,3**9,7)] == [1,35,3**8,6]
assert sq(35,67) and not sq(6,7)
assert (37**72*41**273).bit_length() == 1838
for m in (5,67,3**9,7):
    assert all(pw(g,892296,m)==(1,0) for g in gens(m))
print("PASS")
