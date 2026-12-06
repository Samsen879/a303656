from itertools import product
from gate import enumerate_gate

def point_brute(F,x,p):
    n=len(x)
    points=[x]
    for j in range(2,5):
        z=p**j
        points=[q for y in points for vec in product(range(p),repeat=n)
                if not any(F(q:=tuple(y[i]+z*vec[i] for i in range(n)),p*z))]
    return len(points)

def coupled(x,m,p):
    a,x,y,z=x
    return tuple(v%m for v in (a+y*(x+z), y*y-p*p+x*z,x*z+a*y))

for p in (3,5):
    for u in (1,2):
        def F(x,m):return ((x[0]**2-p**4*u)%m,(x[1]**2-p*p)%m)
        cnt=sum(enumerate_gate(F,(0,k*p),p,True)[0] for k in (1,p-1))
        check=sum(point_brute(F,(0,k*p),p) for k in (1,p-1))
        assert cnt==check==((4*p**3) if u==1 else 0)
    F=lambda x,m:coupled(x,m,p)
    x=(0,0,p,0)
    gate=enumerate_gate(F,x,p,True)
    target=(p-1)*p**5
    assert gate[0]==point_brute(F,x,p)==target,(p,gate,target)
    assert gate[1][:3]==(3,1,2)
    print("PASS literal separated and coupled",p,target)

# An independently chosen polynomial of degree 5 in the original
# coordinates can contribute to the fifth quadratic gate at a nonzero base.
p=3
for u in (0,1,2):
    def F(x,m):
        a,b,c=x
        return ((b-a*a)%m, ((a-1)**2+(c-1)**2+u*(c**5-1-5*(c-1))-p**4)%m)
    x=(1,1,1)
    got=enumerate_gate(F,x,p,True)[0]
    assert got==point_brute(F,x,p)==(4,2,6)[u]*p**4,(u,got)
print("PASS nonzero base and retained original high term")
