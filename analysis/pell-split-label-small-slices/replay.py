from math import isqrt

def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
for d,h,C,E,init,want in ((14,2,-10,-81,-1,[1,3]),
                          (46,2,-42,-625,-17,[1]),
                          (1,1,6,-25,11,[1])):
    x,y,a,b=1,0,1,init
    hits=[]
    for k in range(1,30):
        x,y=2*x-d*y,x+2*y
        if k%2:
            check(y==a*h**((k-1)//2))
            if abs(a)==1: hits.append(k)
            a,b=b,C*b+E*a
    check(hits==want)
    print("odd indices for D =",d,":",hits)

for m,n,exponents,count in ((120,60,(1,4,5),2),(504,12,(7,),6)):
    p,powers=5%m,set()
    while p not in powers:
        powers.add(p)
        p=5*p%m
    check(len(powers)==count and p==5%m)
    forbidden={(3**a+p)%m for a in exponents for p in powers}
    for x0,z0 in ((14,0),(16,2),(34,8)):
        x,z=x0%m,z0%m
        for _ in range(n):
            check((x+18)%m not in forbidden)
            x,z=(4*x+15*z)%m,(x+4*z)%m
        check((x,z)==(x0%m,z0%m))

for a,b,s,r in ((2,2,34,30),(3,2,52,120),(6,2,754,2850)):
    check(s==3**a+5**b and isqrt(15*(s-4)*(s-32))==r and r*r==15*(s-4)*(s-32))
print("all finite exclusions and original square controls: PASS")
