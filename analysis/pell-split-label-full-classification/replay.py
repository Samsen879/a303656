from math import lcm

def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
def power_cycle(m,base,start):
    origin=x=pow(base,start,m)
    out=[]
    seen=set()
    while True:
        check(x not in seen)
        out.append(x)
        seen.add(x)
        x=x*base%m
        if x==origin: return out
def shift_cycle(m,seed):
    a,b=origin=tuple(v%m for v in seed)
    out=[]
    while True:
        out.append(a)
        a,b=b,(62*b-a-1080)%m
        if (a,b)==origin: return out
E=(9,7,27,61,31,275,19,433,41,81,17,43,1321,37,151,125)
O=(8,61,7,31,27,275,19,41,433,81,1009)
ce=[2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0]
co=[2,1,1,1,1,1,1,1,1,1,0]
charts=(((34,754),E,2,(2,),ce,(831600,831600,526680),(6,2,1)),
        ((274,15874),E,2,(2,),ce,(831600,831600,526680),(6,2,526678)),
        ((112,5812),O,3,(2,22),co,(1080,2160,1260),(3,2,419)),
        ((52,2032),O,3,(2,22),co,(1080,2160,1260),(3,2,840)))
for seed,panel,aa,bb,expected,last,row in charts:
    A,B,J=4,60,1
    rows=[(aa,b,0) for b in bb]
    counts=[]
    for i,m in enumerate(panel):
        if i==len(panel)-1: check((A,B,J)==last and rows==[row])
        p,q,h=power_cycle(m,3,8),power_cycle(m,5,3),shift_cycle(m,seed)
        N=lcm(A,len(p)),lcm(B,len(q)),lcm(J,len(h))
        rows=[(a,b,j) for x,y,z in rows
              for a in range(x,N[0],A) for b in range(y,N[1],B)
              for j in range(z,N[2],J)
              if (p[(a-8)%len(p)]+q[(b-3)%len(q)])%m==h[j%len(h)]]
        A,B,J=N
        counts.append(len(rows))
    check(counts==expected and not rows)
    print(seed,counts)
for a,b,s,r in ((2,2,34,30),(3,2,52,120),(6,2,754,2850)):
    check(s==3**a+5**b and 15*(s-4)*(s-32)==r*r)
print("all four infinite charts closed; three literal controls verified")
