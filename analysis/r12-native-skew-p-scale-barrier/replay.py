from math import isqrt, lcm, prod

ps = (103,127,131,151)
k = len(ps)
assert all(p>k and p%4==3 and
           all(p%a for a in range(2,isqrt(p)+1)) for p in ps)
P = prod(ps)
L = lcm(6, *(p-1 for p in ps))

def lift(g,U,p):
    assert pow(g,U,p)==1
    b = 1
    while pow(g,U,p**(b+1))==1:
        b += 1
    return b

def unit(g,U,p,b):
    z = (pow(g,U,p**(b+1))-1) % p**(b+1)
    assert z and z%p**b==0
    return z//p**b

a = [lift(3,L,p) for p in ps]
b = [lift(5,L,p) for p in ps]
depths = [max(x,y)|1 for x,y in zip(a,b)]
U = L*prod(p**(w-x) for p,w,x in zip(ps,depths,a))
V0 = L*prod(p**(w-y) for p,w,y in zip(ps,depths,b))
t,m = 0,1
for p,w in zip(ps,depths):
    r = unit(3,U,p,w)*pow(unit(5,V0,p,w),-1,p)%p
    t += m*((r-t)*pow(m,-1,p)%p)
    m *= p
assert 0<t<P and m==P
V = t*V0
assert all(unit(3,U,p,w)==unit(5,V,p,w)
           for p,w in zip(ps,depths))
assert pow(3,U,8)==pow(5,V,8)==pow(5,V,9)==1

R = (P+1)//2
c = d = ((max(U,V)*R+2+L-1)//L)*L
points = [(1,P//p-1) for p in ps]
assert all(1<=x<R and 1<=y<R for x,y in points)
points.append((R-1,R))
period = lcm(L, *(p**(w+1)*(p-1) for p,w in zip(ps,depths)))

def delta(p,e,x,y,c,d):
    m = p**e
    assert c-U*x>=2 and d-V*y>=0
    return (pow(3,c,m)+pow(5,d,m)
            -pow(3,c-U*x,m)-pow(5,d-V*y,m))%m

offsets = []
for i,(p,w) in enumerate(zip(ps,depths)):
    m = p**(w+2)
    assert pow(3,period,m)==pow(5,period,m)==1
    forbid = set()
    for j,(x,y) in enumerate(points):
        if i != j:
            z = delta(p,w+2,x,y,c,d)
            assert z%p**(w+1)==0
            forbid.add(-(z//p**(w+1))%p)
    offsets.append(next(u for u in range(len(forbid)+1)
                        if u not in forbid)*p**(w+1))

for n in (0,1):
    C,D = c+n*period,d+n*period
    for j,(x,y) in enumerate(points):
        assert delta(2,3,x,y,C,D)==delta(3,2,x,y,C,D)==0
        for i,(p,w,off) in enumerate(zip(ps,depths,offsets)):
            z = (delta(p,w+2,x,y,C,D)+off)%p**(w+2)
            e = w+(i!=j)
            assert z%p**e==0 and z%p**(e+1)!=0

print(P,R,depths,offsets)
# 258755261 129377631 [1, 1, 1, 1] [0, 16129, 0, 0]

