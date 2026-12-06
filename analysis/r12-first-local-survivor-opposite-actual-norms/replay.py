from math import gcd, lcm, prod

ps = (103,127,131,151)
P = prod(ps)
R = (P+1)//2
U,V = 696150,156026934144900
c = d = 20186395111860173428050
a,b = c-U*(R-1),d-V*R
assert min(a,b) >= 2
S,Q,M = 12*P,P,72*P**3
period = lcm(8,6,22*23,*(p*p*(p-1) for p in ps))

def delta(m,k=0):
    t = k*period
    return (pow(3,c+t,m)+pow(5,d+t,m)
            -pow(3,a+t,m)-pow(5,b+t,m)) % m

def crt(rs,ms):
    x,n = 0,1
    for r,m in zip(rs,ms):
        x += n*((r-x)*pow(n,-1,m)%m)
        n *= m
    return x

A = ((0,0),(117,0),(0,0),(0,0))
B = ((47,1),(10,0),(14,0),(28,1))
D0,rem = divmod(delta(2*S*S*Q),S*S)
assert rem == 0 and D0%2 == 0
assert delta(2*S*S*Q,1) == delta(2*S*S*Q)
norm = lambda z: sum(t*t for t in z)

for p,X,Y,off in zip(ps,A,B,(0,127**2,0,0)):
    assert (S*S*norm(X)-off)%p**3 == 0
    assert (norm(Y)-norm(X)-D0)%p == 0 and norm(Y)%p
    assert pow(3,U,p)==pow(5,V,p)==1
    w = [pow(g,C,p)*((pow(g,W,p*p)-1)//p)%p
         for g,C,W in ((3,c,U),(5,d,V))]
    assert w[0]==w[1]!=0

x0,y0 = (crt([z[i] for z in A],ps) for i in (0,1))
u0,v = (crt([1]+[Y[i]-X[i] for X,Y in zip(A,B)],(2,*ps))
        for i in (0,1))
assert gcd(u0,2*Q)==1 and v%2==1
vext = v
while gcd(vext,2*Q)>1:
    vext //= gcd(vext,2*Q)
u0 = crt([u0,1],[2*Q,vext])
step = 2*Q*vext
assert gcd(u0,v)==1
assert (D0-u0*u0-v*v-2*(u0*x0+v*y0))%(2*Q)==0

q = 23
assert delta(q*q)==delta(q*q,1)==341
xm,ym = crt([x0,246],[Q,q*q]),crt([y0,0],[Q,q*q])
assert (delta(q*q)+S*S*norm((xm,ym)))%(q*q)==q
assert (xm%Q,ym%Q)==(x0,y0)
assert S*S%72==0 and S*S*Q%M==0
print(M, (S*S*norm((x0,y0)))%M)
print(x0,y0,u0,v,step,xm,ym)

