from math import isqrt, prod

q=(3,5,7,11,13,17,19)
p=(73,1181,29,5501,53,956353,5301533)
F=[[(i&j).bit_count()%2 for j in range(1,8)] for i in range(1,8)]
c=[4*prod(r**a for r,a in zip(q,col)) for col in zip(*F)]
assert c==[20748,45220,13260,184756,15708,20020,12540]
assert len(set(c))==7 and max(c)==c[3]
M=prod(r*r for r in p)

def crt(vals):
    return sum(v*(M//r**2)*pow(M//r**2,-1,r*r)
               for v,r in zip(vals,p))%M

xs,ys=[],[]
for s,r in zip(q,p):
    assert r>max(q) and all(r%d for d in range(2,isqrt(r)+1))
    assert r%4==1 and pow(3,2*s,r)==r-1 and pow(3,4,r)!=1
    m=r*r
    a=pow(3,4*s,m)-1
    assert a%r==0 and 0<a<m
    t=pow(3,s,r)
    t+=r*(-((t*t+1)//r)*pow(2*t,-1,r)%r)
    assert t*t%m==m-1
    rho=(1-pow(3,c[3],m))%m
    xs.append((rho+1)*pow(2,-1,m)%m)
    ys.append((rho-1)*pow(2*t,-1,m)%m)

x,y=crt(xs),crt(ys)
assert (x,y)==(1302372216223483287184420452005880777734497320335,
               6203201577401429554772436340171567850249761071521)
A=x*x+y*y
assert 0<A<2*M*M<2**c[3]

for r,expected in zip(p,F):
    m=r*r
    n=(pow(3,c[3],m)+25+A)%m
    assert n==26
    rr=[(n-pow(3,z,m)-25)%m for z in c]
    assert all(rr)
    v=[int(t%r==0) for t in rr]
    assert v==expected
    print(r,''.join(map(str,v)))

assert sum(map(sum,F))==28
