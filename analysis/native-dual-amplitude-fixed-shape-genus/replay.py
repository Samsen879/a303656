from math import prod

ps = (103,127,131,151)
P = prod(ps)
R = (P+1)//2
C = 20186395111860173428050
U,V = 696150,156026934144900
labels = ((R-1,R),(R,R-1))
r = 2349199168378848088

def gap(i,m):
    x,y = labels[i]
    assert min(C-U*x,C-V*y)>=2
    return ((pow(3,C,m)-pow(3,C-U*x,m))%m,
            (pow(5,C,m)-pow(5,C-V*y,m))%m)

def Q(i,F,m):
    d,e = gap(i,m)
    return (r*r*F*F+F*(e+(1+r*r)*d)+d*e)%m

for p,F,off,roots in zip(
    ps,(2,2,1,3),(0,127**2,0,0),((20,1),(44,20),(38,53),(13,6))
):
    m = p**3
    assert F*r*r%m==off
    d,e = zip(*(gap(i,m) for i in (0,1)))
    assert all(x%p==0 and x%(p*p) for x in d+e)
    assert (d[0]+d[1])%p**2==0
    diff = d[0]+e[0]-d[1]-e[1]
    assert diff%p**2==0 and diff%p**3
    assert (d[0]*e[0]-d[1]*e[1])%p**3==0
    assert all(Q(i,F,m)==p*p*(z*z%p) and z%p
               for i,z in enumerate(roots))

assert r%16==8 and r%3==1
assert 2*r*r%8==0 and 9*(1+r*r)%9==0
for i,v in enumerate((6,4)):
    assert Q(i,2,2**(v+3))==2**v and (2+gap(i,8)[0])%8==2
    assert Q(i,9,3**5)==81 and (9+gap(i,27)[0])%27==9

d,e = gap(1,256)
assert d%8==e%32==0 and d//8%8==5 and e//32%8==1
assert ((e+(1+r*r)*d)//8)%4==1
assert all(min(6+2*k,3+k,8)%2 for k in (-2,0,2,4))
print("PASS: six local controls, disjoint branches, dyadic square-F obstruction")
