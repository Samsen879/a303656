from math import lcm, prod

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
exponents = (E//2,(K+U)//2,K//2,U//2,(U+W)//2)

def cycle(p, sign, j):
    x,u,v,z,w = [pow(b,e,p) for b,e in zip((3,3,3,5,5),exponents)]
    A = 4*x*x-u*u-z*z-v*v-w*w
    P,Q = u*v+sign*z*w, z*v-sign*u*w
    inv = pow(25,-1,p)
    a,b = -7*inv%p,24*inv%p
    c,d = 1,0
    out = []
    while True:
        h,f = ((c,d),(-d,c),(-c,-d),(d,-c))[j]
        out.append((A+2*(P*h+Q*f))%p)
        c,d = (a*c-b*d)%p,(b*c+a*d)%p
        if (c,d)==(1,0):
            return out

panels = ((3,17,23,47),(7,17,23,31),(11,),(11,13,17,31),
          (3,17,31),(7,23,59,61),(19,41),(11,))
periods = (24,24,3,24,8,60,5,3)
for n,ps in enumerate(panels):
    live,L = [0],1
    for p in ps:
        r = cycle(p,1 if n<4 else -1,n%4)
        sq = {a*a%p for a in range(p)}
        N = lcm(L,len(r))
        live = [k for j in live for k in range(j,N,L)
                if r[k%len(r)] in sq]
        L = N
    assert L == periods[n] and not live

assert [(lambda r:r[8%len(r)])(cycle(p,1,1))
        for p in (7,17,23,31)] == [3,2,1,4]
M = 10*prod(set().union(*map(set,panels)))
assert M == 47963508691908810
print("PASS")
