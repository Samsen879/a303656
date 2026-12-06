from math import gcd, lcm
from itertools import product
p=30006084203
J=3279130681565408613073639942881179923469685167430
k=lcm(*(2*d for d in (3,5,19,29,31,47,89,529,709,698471)))
assert k==561529657158778008390 and J%k==0
def times(a,b,m):
    i,j,k,l=a; u,v,w,x=b
    return ((i*u+j*w)%m,(i*v+j*x)%m,(k*u+l*w)%m,(k*v+l*x)%m)
def read(j,m):
    a=(1,0,0,1); t=(4,3,5,4)
    while j:
        if j&1:a=times(a,t,m)
        t=times(t,t,m)
        j//=2
    return (a[0]+a[1])%m
for s,q,digits in ((2,211,19412),(6,p,256237701072583176287),(10,1187,280132)):
    assert (70*read(J,q*q)**2+4-s)%(q*q)==digits and digits%q==0 and 0<digits<q*q
h=7501521051;a=1759616049
assert [i%9 for i in (a,-1-a)]==[3,5]
assert all(i%gcd(3*k,h) for i in (a,-1-a))
s2=((106,56),(89,32));s6=((h,a),);s10=((27,1),(297,21),(141,42))
routes=[]
for clocks in product(s2,s6,s10):
    periods=[x[0] for x in clocks]
    for phases in product(*[(a,(-1-a)%h) for h,a in clocks]):
        if all((phases[i]-phases[j])%gcd(periods[i],periods[j])==0 for i in range(3) for j in range(i)):
            routes.append(list(zip(periods,phases)))
cases=0
for powers in product((1,2,4),(1,3,9,27,81,243),*((1,q) for q in (11,47,53,89,30870457))):
    order=lcm(*powers)
    got=any(all(a%gcd(order,h)==0 for h,a in route) for route in routes)
    assert got==all(order%d for d in (9,1551,4717,15960026269))
    cases+=1
print("Independent 2x2 modular matrix reads match all three residues; forced 3-depth checked.")
print(cases,"CRT grid controls include the reflected exterior case and 9-clock boundary.")
