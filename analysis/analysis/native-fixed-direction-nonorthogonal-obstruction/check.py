from math import gcd

M, N = 46189, 11305
b, c = 3**M, 3**N
P, Q = b-c, b+c
A, B = (b*b-c*c)//2, (b*b+c*c)//2
C = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)

assert gcd(P,Q)==2*c and P%32==16 and Q%4==2
assert (M-N)%8==4 and P%24==0 and Q%6==0
u,r,k = 3*P//4, -(P//4), Q//2
x,y = Q//3-3*P//8, P//6
assert A%u==0 and 2*x+u==A//u
assert (2*x+u)*r+2*y*k==0
assert r*r+k*k-u*r==B and u*r!=0

V = ((x,y), (x+u,y), (x+r,y+k), (x+u-r,y-k))

def norm(z):
    return z[0]**2+z[1]**2

def double_product(z,w):
    return (2*(z[0]*w[0]-z[1]*w[1]),
            2*(z[0]*w[1]+z[1]*w[0]))

S = list(map(norm,V))
assert [z-S[0] for z in S]==[0,A,B,A+B]
U = b*b+2*S[0]
n, H = 25+U*U, 25+b**4
assert H<n<=2*H
assert norm(double_product(V[0],V[3]))==n-H
assert norm(double_product(V[1],V[2]))==n-(25+c**4)
assert (U%2**32,U%3,U%64)==(4086466537,0,41)
assert all((U*U-pow(3,e,p))%p for p in F for e in C)
bad = [(p,j,(U*U-pow(3,e,p*p))%(p*p))
       for p in I for j,e in enumerate(C,1)
       if (U*U-pow(3,e,p))%p==0]
assert bad==[(23,1,460)]
print("PASS", U%2**32, bad)
