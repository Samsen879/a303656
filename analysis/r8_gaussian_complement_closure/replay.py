"""Independent Smith-index and Gaussian-Euclidean checks of the norm interface."""
from itertools import combinations,product
from math import gcd,isqrt,prod

def norm(z):return z[0]**2+z[1]**2
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def bar(z):return (z[0],-z[1])
def div(x,y):
    N=norm(y);a,b=mul(x,bar(y))
    return ((2*a+N)//(2*N),(2*b+N)//(2*N))
def ggcd(x,y):
    while y != (0,0):
        z=mul(y,div(x,y))
        z=(x[0]-z[0],x[1]-z[1])
        assert norm(z)<norm(y)
        x,y=y,z
    return x
def index(v):
    return gcd(*(a*d-b*c for (a,b),(c,d) in combinations(v,2)))
def true_norm(n):
    return any(isqrt(n-u*u)**2==n-u*u for u in range(isqrt(n)+1))
total=0
for x,y in product(range(-35,36),repeat=2):
    N=x*x+y*y
    if N==0:continue
    for d in range(1,isqrt(N)+1):
        if N%d:continue
        for m in {d,N//d}:
            k=N//m
            nom=ggcd((m,0),(x,y))
            small=gcd(m,x,y,k)
            idx=index([(m,0),(0,m),(x,y),(-y,x)])
            assert norm(nom)==idx==m*small
            eta=div((m,0),nom)
            assert mul(eta,nom)==(m,0) and norm(eta)==m//small
            assert true_norm(small)==true_norm(m)
            total+=1
print("PASS Euclidean/Smith cross-check",total)
m=25
left,right=(10,5),(10,-5)
tau=lambda z:gcd(m,*z,norm(z)//m)
assert tau(left)==tau(right)==5 and tau(ggcd(left,right))==1
assert 33**2+48**2==3393 and (1131*3)==3393 and (70**2+1)%377==0
print("PASS nonprimitive and closure controls")
