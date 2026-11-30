from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
B=18981
a,b,N,d=U//2,(U+W)//2,C//2,170000
M=4*84**2*2**(2*B)
assert all(x%2==0 for x in (C,K,U,W))
assert C-K-U>=2 and C-U-W>=16
assert 4*128**2<5**16
assert a>2*d and b>3*a+d and N>3*b+d
assert (b+1)//2>3*a+d
assert 8*M<2**38647 and (4+129**2)*M<2**38647
assert (2*(16*M+M*M)).bit_length()<b-2*a
assert (16*M+M*M).bit_length()<a
assert (200*M).bit_length()<b-a
assert F(7,5)**2+F(1,100)<2 and 4+F(1,100)<5
assert F(1,36)>F(1,100)

def logs(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
assert (3*K//2)*l3>(C+b)*u5+4*u2
assert N*l3>b*u5
assert N*u3+3*b*u5+(2*B+24)*u2<N*l5

exps=((0,0),(N,0),(0,N),((K+U)//2,0),(0,a),(K//2,0),(0,b))
intervals=[]
for row in cw(range(7),8):
    x=sum(exps[i][0] for i in row)
    y=sum(exps[i][1] for i in row)
    intervals.append((x*l3+y*l5,x*u3+y*u5))
intervals.sort()
assert len(intervals)==3003
assert min(y[0]-x[1] for x,y in zip(intervals,intervals[1:]))>38647*u2

coords=(F(3,5),F(4,5))
assert sum(x*x for x in coords)==1
assert all(x.denominator==5 for x in coords)
rho=next(r for r in range(125) if r%5==2 and (r*r+1)%125==0)

def v5(n):
    k=0
    while n%5==0:
        n//=5
        k+=1
    return k

assert sorted(v5(3+s*4*rho) for s in (-1,1))==[0,2]
print("PASS 3003 native monomials and split [0,2]")
