from math import gcd, isqrt

X,s,t,R = 442368,32,368,432
x,y = 13,53
h = (t-s)//4
assert gcd(x,y)==1 and x==2**2+3**2 and y==2**2+7**2

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

ps = []
for p in range(8192,16384):
    n,w = 4*p*x+t,p*x+h
    if (p%4==1 and prime(p) and X**2<p**3 and p**4<=X**3
            and X<n<=2*X and n%432==4 and X//4<w<=X//2):
        ps.append(p)
qs = [q for q in range(2048,4096)
      if q%4==1 and prime(q) and X<q**4<=X**3 and X//4<q*y<=X//2]

p0 = (-h*pow(x,-1,y))%y
q0 = (p0*x+h)//y
line = [(p,q0+x*((p-p0)//y)) for p in ps
        if (p-p0)%y==0 and q0+x*((p-p0)//y) in qs]
eq = [(p,q) for p in ps for q in qs if q*y-p*x==h]
crt = [(p,q) for p in ps for q in qs if (q*y-p*x-h)%R==0]
assert eq==line and set(eq)<=set(crt)
print(p0,q0,len(ps),len(qs),eq,len(crt))
assert len(crt) == 40
