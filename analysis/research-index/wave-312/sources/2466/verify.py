from math import isqrt
from itertools import product

w = 145136801226917022041956472894336429954
a, b, c = 11000*w*w+35600*w-15989, 40000*w*w-492800, -640000

def constants(m):
    u = (3*b-a*a)*pow(3,-1,m) % m
    v = (2*a**3-9*a*b+27*c)*pow(27,-1,m) % m
    return u,v,-27*v%m,11*(391600*w+782401)*pow(3,-1,m)%m

def Q(N,M,u,v,m):
    def mul(*fs):
        r = [1]
        for f in fs:
            s = [0]*(len(r)+len(f)-1)
            for i,a in enumerate(r):
                for j,b in enumerate(f):
                    s[i+j] = (s[i+j]+a*b)%m
            r = s
        return r+[0]*(11-len(r))
    f = [v,u,0,1]
    return [sum(cs)%m for cs in zip(
        mul(f,f,M,M,M,M), mul([0,-6],f,N,N,M,M),
        mul([-8],f,N,N,N,M), mul([-4*u,0,-3],N,N,N,N))]

def ev(f,z,e,m):
    a,b = 0,0
    x,y = z
    for c in reversed(f):
        a,b = (a*x+e*b*y+c)%m,(a*y+b*x)%m
    return a,b

def deriv(f):
    return [i*a for i,a in enumerate(f) if i]

def system(s,k):
    A,B,C,D,X,Z,U,V = s
    p,m,q0 = 11,11**k,11**(k+14)
    q = Q([1,-p*A+p*p*C,-p*p*B+p**4*D],
          [p*A,p*p*B],*constants(q0)[:2],q0)
    def jet(f,j,d):
        ns = [a*p**(j*i) for i,a in enumerate(f)]
        assert all(a%p**d==0 for a in ns)
        return [a//p**d for a in ns]
    f,g,h = jet(q,1,1),jet(q[::-1],1,8),jet(q[::-1],2,14)
    d = deriv(f)
    assert all(a%11==0 for a in d)
    return [ev(t,(x,0),2,m)[0] for t,x in
            [(f,X),([a//11 for a in d],X),(g,Z),(deriv(g),Z)]] + [
            a for t in [h,deriv(h)] for a in ev(t,(U,V),2,m)]

p = 11
s = [6,10,8,7,0,4,0,3]
assert system(s,1) == [0]*8
f = system(s,2)
cols = []
for i in range(8):
    g = system([a+p*(j==i) for j,a in enumerate(s)],2)
    assert all((a-b)%p==0 for a,b in zip(g,f))
    cols.append([(a-b)//p%p for a,b in zip(g,f)])
J = list(map(list,zip(*cols)))
M = [row+[int(i==j) for j in range(8)] for i,row in enumerate(J)]
det = 1
for i in range(8):
    j = next(j for j in range(i,8) if M[j][i]%p)
    if i!=j:
        det = -det
    M[i],M[j] = M[j],M[i]
    det = det*M[i][i]%p
    M[i] = [x*pow(M[i][i],-1,p)%p for x in M[i]]
    for j in range(8):
        if i!=j:
            M[j] = [(a-M[j][i]*b)%p for a,b in zip(M[j],M[i])]
assert det == 6
for k in range(1,9):
    h = p**k
    f = system(s,k+1)
    assert all(a%h==0 for a in f)
    s = [(x-h*sum(a*(b//h) for a,b in zip(row[8:],f)))%(p*h)
         for x,row in zip(s,M)]
    assert system(s,k+1) == [0]*8
assert s == [381357741,1927132008,2081794239,1712432212,
             1233656567,37109758,392285410,158333057]

p = 7
u,v,j,t = constants(p)
assert (u,v,j,t) == (1,3,3,5)
D,disc = j*t%p,(-4*u**3-27*v*v)%p
assert (D,disc) == (1,5)
def chi(x): return {0:0,1:1,6:-1}[pow(x%p,3,p)]
def f(x): return x**3+u*x+v
assert [x for x in range(p) if not f(x)%p] == [5] and chi(disc)==-1
trace = -sum(chi(t*f(x)) for x in range(p))
assert trace == -2 and trace%11 not in (8,3)
assert [z for z in range(-isqrt(4*p),1+isqrt(4*p))
        if (z-trace)%11==0] == [-2]
def ch(f,z):
    a,b = ev(f,z,3,p)
    return chi(a*a-3*b*b)
assert ev([5,5,1],(1,1),3,p) == (0,0)
rows = {}
pts = list(product(range(p),repeat=2))
for b,c in pts:
    q = [c,b,1]
    if not chi(25+5*b+c) or not chi(b*b-4*c) or ch(q,(1,1))!=1:
        continue
    l = 1 if chi(25+5*b+c)==-1 else 3
    a1 = -sum(chi(j*l*f(x)*(x*x+b*x+c)) for x in range(p))
    a2 = (a1*a1+sum(ch([v,u,0,1],z)*ch(q,z) for z in pts))//2
    rows[l,b,c] = a1,a2
assert len(rows)==14 and (-4,18) not in rows.values()
assert rows[1,0,6] == (2,6)

def test(n,m,x):
    N = n[0]+n[1]*x+n[2]*x*x
    M = m[0]+m[1]*x
    G = (x*M+N)**3+u*(x*M+N)*M*M+v*M**3
    q = f(x)**2*M**4-6*x*f(x)*N*N*M*M-8*f(x)*N**3*M-(3*x*x+4*u)*N**4
    psi = 3*x**4+6*u*x*x+12*v*x-u*u
    K = x**6+5*u*x**4+20*v*x**3-5*u*u*x*x-4*u*v*x-8*v*v-u**3
    return (N*G*psi**2+2*K*q)%p
rows = [(n,m) for m in [(1,0)]+[(i,1) for i in range(p)]
        for n in product(range(p),repeat=3)
        if all(test(n,m,x)==0 for x in range(p))]
assert rows == [((1,3,3),(6,1))]
def mm(s,t): return (s[0]*t[0]%7,(s[0]*t[1]+s[1]*t[0])%7)
N,G,psi,K = (1,3),(6,1),(6,1),(4,2)
Qt = Q([1,3,3],[6,1],u,v,7)[:2]
assert Qt == [1,6] and (mm(mm(N,G),mm(psi,psi))[1]+2*mm(K,Qt)[1])%7==3
print("PASS: exact Q11 Hensel certificate and all Q7 reduction arithmetic")
