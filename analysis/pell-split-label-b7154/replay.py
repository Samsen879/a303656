def check(ok):
    if not ok:
        raise ArithmeticError("certificate failed")

for (x,z),pairs in zip(((14,0),(16,2),(34,8)),
                     (((7,105),(70,42)),((30,2),(3,5)),((3,5),(30,2)))):
    from math import gcd,isqrt
    for d,e in pairs:
        f=gcd(d,e)
        check(d*e==15*f*f)
        for n,m in ((x+14,d),(x-14,e)):
            q,r=divmod(n,m)
            check(r==0 and isqrt(q)**2==q)
        x,z=4*x+15*z,x+4*z

M=(7,9,11,16,23,27,29,41,47,53,59,61,63,67,73,79,81,103,113,131,
   136,151,193,207,243,261,275,433,621,1009,1321,1809,7209)
def shifts(m,x,y):
    a,b=x%m,y%m
    origin=(a,b)
    r=set()
    while True:
        r.add(a)
        a,b=b,(62*b-a-1080)%m
        if (a,b)==origin: return r
def powers(m,a):
    x=pow(3,a,m)
    r=set()
    while x not in r:
        r.add(x)
        x=81*x%m
    return r
def intersects(m,b,S,P):
    v=pow(5,b,m)
    return any((p+v)%m in S for p in P)
panel=[(m,shifts(m,32,452),shifts(m,34,754)|shifts(m,274,15874),
        powers(m,11),powers(m,10)) for m in M]
for b in range(3,7155):
    check(any(not intersects(m,b,odd if b%2 else even,po if b%2 else pe)
              for m,odd,even,po,pe in panel))
check(5**14308<12*10**10000)
print("squarefree seeds, all 7152 full progression exclusions and exact height: PASS")
