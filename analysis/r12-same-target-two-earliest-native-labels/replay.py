from math import gcd, lcm, prod

ps = (103,127,131,151)
P = prod(ps)
S,R = 6*P,(P+1)//2
c = 20186395111860173428050
U,V = 696150,156026934144900
labels = ((R-1,R),(R,R-1))
q,m = 223,23**2
period = lcm(8,6,23*22,q-1,*(p*p*(p-1) for p in ps))

def D(i,M,t=0):
    C = c+t*period
    x,y = labels[i]
    assert min(C-U*x,C-V*y)>=2
    a = S*S
    z = (pow(3,C,a*M)+pow(5,C,a*M)
         -pow(3,C-U*x,a*M)-pow(5,C-V*y,a*M))%(a*M)
    assert z%a==0
    return z//a

def N(x): return sum(a*a for a in x)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def det(x,y): return x[0]*y[1]-x[1]*y[0]

def crt(rs,ms):
    a,n = 0,1
    for b,m in zip(rs,ms):
        a += n*((b-a)*pow(n,-1,m)%m)
        n *= m
    return a

data = (((0,0),(1,56),(16,89)),((107,0),(10,10),(31,66)),
        ((0,0),(1,8),(10,41)),((0,0),(1,28),(102,59)))
W,Z = [(1,0)],[(1,1)]
assert (D(0,8),D(1,4)) == (0,2)
for p,(A,w,z),off in zip(ps,data,(0,127**2,0,0)):
    B = tuple(a+2*b for a,b in zip(A,w))
    C = tuple(a+b for a,b in zip(A,z))
    assert (S*S*N(A)-off)%p**3==0
    assert (N(B)-N(A))%p==D(0,p) and (N(C)-N(A))%p==D(1,p)
    assert N(B)%p and N(C)%p and w[0]%p and det(w,z)%p==q%p
    assert dot(B,z)%p
    assert pow(3,U,p)==pow(5,V,p)==1
    coeff = [pow(g,c,p)*((pow(g,d,p*p)-1)//p)%p
             for g,d in ((3,U),(5,V))]
    assert coeff[0]==coeff[1]!=0
    W.append(w)
    Z.append(z)

Am,w,z = (80,3),(267,263),(0,195)
assert det(w,z)%m==q
assert (N(tuple(a+2*b for a,b in zip(Am,w)))-N(Am))%m==D(0,m)
assert S*S*(N(Am)+D(1,m))%m==23
W.append(w)
Z.append(z)

w = z = (2,76)
assert (D(0,q)*pow(4,-1,q)-N(w))%q == (
    (D(1,q)-N(z))*pow(2,-1,q))%q
W.append(w)
Z.append(z)

ms = (2,*ps,m,q)
L = prod(ms)
u,v = [crt([w[j] for w in W],ms) for j in (0,1)]
assert gcd(u,L)==1
v = crt([v,1],[L,u])
r = crt([crt([z[0] for z in Z],ms),-q*pow(v,-1,u)],[L,u])
s,rem = divmod(q+v*r,u)
assert rem==0 and s%L==crt([z[1] for z in Z],ms)
w,z = (u,v),(r,s)
assert det(w,z)==q

def anchor_mod(M,t):
    b = D(0,4*M,t)//4-N(w)
    d = (D(1,2*M,t)-N(z))//2
    return ((s*b-v*d)*pow(q,-1,M)%M,
            (u*d-r*b)*pow(q,-1,M)%M)

for t in (0,1):
    assert all(anchor_mod(p,t)==A for p,(A,_,_) in zip(ps,data))
    assert anchor_mod(2,t)==(1,1)
    A = anchor_mod(m,t)
    k = (A[1]-Am[1])*pow(2*P*u,-1,m)%m
    assert k==96
    assert tuple((a+2*P*k*b)%m for a,b in zip(A,(v,-u)))==Am
print("PASS: three true norms, then true/odd on the same panel")

