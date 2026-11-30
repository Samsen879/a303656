from fractions import Fraction as F
import sys

C,U,W = 20186395111860173428050,696150,156026934144900
d,B = 170000,18981
a,b = U//2,(U+W)//2
weights = sorted(i*a+j*b for i in range(3) for j in range(3-i))
assert min(y-x for x,y in zip(weights,weights[1:])) == 348075 > d
assert 2*B+26 < 38000 and 2*(B+516)+6 == 39000
V = 2*B+8+3*(2*b+d)
assert V == 468080805071120 < C//2

rows = sys.stdin.read().splitlines()
assert len(rows)==11 and rows[-1]=="det=5^170000"
D = [list(map(int,row.split())) for row in rows[:-1]]
assert all(len(row)==10 for row in D)
M = [[F(v) for v in row]+[F(i==j) for j in range(10)]
     for i,row in enumerate(D)]
for k in range(10):
    j = next(i for i in range(k,10) if M[i][k])
    M[j],M[k] = M[k],M[j]
    M[k] = [v/M[k][k] for v in M[k]]
    for i in range(10):
        if i!=k:
            M[i] = [x-M[i][k]*y for x,y in zip(M[i],M[k])]
q = max(sum(map(abs,row[10:])) for row in M)
assert q < F(1,2**400) and q/(1-10*q)<1

def mul(z,w):
    x,y=z
    u,v=w
    return x*u-y*v,x*v+y*u

def poles(z):
    return (mul(mul(z,z),z),)+(mul(mul(z,z),(z[0],-z[1])),)*2

labels=(3**6+5**2,3**6+1,3**2+5**2)
coords=((1,6),(6,5),(26,-9))
good,bad=poles((5,5)),poles((2,1))
assert all(x*x+y*y==125000 for x,y in good)
assert all(x*x+y*y==125 for x,y in bad)
assert all(x*x+y*y+h==791 for h,(x,y) in zip(labels,coords))
assert labels[0]<791<=2*labels[0]
offsets=[(x-u//25,y-v//25) for (x,y),(u,v) in zip(coords,good)]
assert all((u+25*x,v+25*y)==(25*s,25*t)
           for (u,v),(x,y),(s,t) in zip(good,offsets,coords))
badnorm=[((u+25*x)**2+(v+25*y)**2)%625
         for (u,v),(x,y) in zip(bad,offsets)]
assert badnorm==[275,0,250]
u,v=bad[1]
x,y=offsets[1]
assert (F(u+25*x,25),F(v+25*y,25))==(F(-18,5),F(-24,5))
assert labels[1]+36==766
print("PASS",V,791,offsets,badnorm)
