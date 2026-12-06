E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2

def D1(m):
    x,u,v,z,w = [pow(b,e,m) for b,e in zip(
        (3,3,3,5,5), (E//2,(K+U)//2,K//2,U//2,(U+W)//2))]
    return (4*x*x-(v-u)**2-(w-z)**2)%m

assert D1(512) == 64
assert D1(13) == 8 and 8 not in {j*j%13 for j in range(13)}
for p in (3,7,11,19,23,31):
    for a in range(p):
        for h in range(1,p):
            assert any((j*j+(s*s-a)**2-4*h)%p == 0
                       and (j%p or s*(s*s-a)%p)
                       for s in range(p) for j in range(p))
print("PASS")
