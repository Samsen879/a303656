from math import prod, gcd

ps = (103,127,131,151)
P = prod(ps)
S, R = 6*P, (P+1)//2
G = 2*S*S
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*R

def h(i,m):
    if i == -1:
        return (pow(3,C,m)+pow(5,C,m))%m
    j,l = ((R-1,R),(R,R-1))[i]
    return (pow(3,C-U*j,m)+pow(5,C-W*l,m))%m

def delta(i,m):
    a,b = divmod((h(-1,G*m)-h(i,G*m))%(G*m),G)
    assert b == 0
    return a

def T(m):
    return (delta(1,m)-delta(0,m))%m

r,p = 22543,45086
s,k0,M = 491678100994,19329884290578324,40318524394373376

def D(k,s,m):
    return (delta(0,m)+k*(T(m)-1)+k*k+k*(k-1)*s*s)%m

assert gcd(r,30*P)==1 and p==2*r and M==256*27*P*r
assert s%2==0 and T(2)==1 and k0%r==r-1 and s%r==9383
assert (2*9383**2+delta(0,r)-T(r)+2)%r==0
assert D(k0,s,2*p)==0
assert h(-1,8)==2 and h(-1,9)==1

def coords(m):
    q,rem = divmod(D(k0,s,2*m*p),p)
    assert rem==0 and (p+q)%2==0 and M%(2*m*p)==0
    y = ((p+q)//2-k0*s)%m
    v = ((q-p)//2)%m
    a = (T(2*m)-1-s*s)%(2*m)
    assert a%2==0
    x = (a//2-s*y)%m
    return x,y,(y+s)%m,(x+k0)%m,v

offs = {64:128,27:198,127:127**2}
early = dict(zip(ps,((85,40),(1,122),(15,70),(30,36))))
for m in (64,27,*ps):
    x,y,l,a,v = coords(m)
    mod = 512 if m==64 else 243 if m==27 else m**3
    assert G*(a*a+v*v)%mod == offs.get(m,0)
    if m in ps:
        assert (G*(x*x+y*y)%mod,G*((x+1)**2+l*l)%mod) == \
               tuple(t*m*m for t in early[m])

A = 1+s*s
assert C>3000 and K>1000 and 6*K>5*C
assert 2*(U+W)<K-1
assert 243**1000>256*A*G*125**1000
assert 3**1000>16*G*A*(M+p+1)
B = M//p+3
assert 1+(1+s*B)**2+B*B < 10**30*G
print("PASS: full primitive triple, six physical reads, exact size inequalities")
