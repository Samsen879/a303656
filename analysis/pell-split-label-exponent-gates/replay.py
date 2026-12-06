S=((14,0),(16,2),(34,8))
def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
def shifts(m,seed,n):
    x,z=tuple(v%m for v in seed)
    origin=(x,z)
    out=set()
    for i in range(n):
        check(i==0 or (x,z)!=origin)
        out.add((x+18)%m)
        x,z=(4*x+15*z)%m,(x+4*z)%m
    check((x,z)==origin)
    return out
def powers(q,m,start=1):
    x=start%m
    a=[]
    while x not in a:
        a.append(x)
        x=x*q%m
    return a
def allshifts(m,d):
    return [shifts(m,s,d) for s in S]
def sums(a,b,m):
    return {(x+y)%m for x in a for y in b}
for r in allshifts(120,60):
    check(not r.intersection(sums([1],powers(3,120)+powers(5,120),120)))
for r in allshifts(162,27):
    check(86==(3**4+5)%162 and 3**5%162==3**4%162 and 86 not in r)
r=allshifts(72,12)
for a in (1,2):
    for b in (1,2):
        z=sums(powers(9,72,3**a),powers(25,72,5**b),72)
        if b==1:
            check(not(z&r[1] or z&r[2]))
            if a==2: check(not(z&r[0]))
        else:
            check(not(z&r[0]))
z=sums([27],powers(25,1650,125),1650)
for r in allshifts(1650,150): check(not z&r)
p=powers(3,125)
check(len(p)==100 and (p[-1]*3)%125==1)
want=[2,3,7,10,15,22,23,27,30,42,43,47,50,62,63,67,70,82,83,86,87,90]
for r in allshifts(125,250): check([i for i,x in enumerate(p) if x in r]==want)
p=powers(5,81)
check(len(p)==54 and (p[-1]*5)%81==1)
u,v,w=allshifts(81,27)
check([i for i,x in enumerate(p) if x in u]==[5,19,23,41])
for r in (v,w): check([i for i,x in enumerate(p) if x in r]==[2,14,20,22,32,38,50])
print("all six literal state tables and exact power orbits: PASS")
