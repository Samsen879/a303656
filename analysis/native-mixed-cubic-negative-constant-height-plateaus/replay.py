from fractions import Fraction as F

C,U,W=20186395111860173428050,696150,156026934144900
a,b=U//2,(U+W)//2
B=18981
M=4*84**2*2**(2*B)
assert M<2**(2*B+15)
assert a>2*B+132 and b-a>=3
assert 2*M<2**(a-7)
assert F(7,5)**2-F(1,100)>1
assert F(3,2)**2+F(1,100)<3

def logs(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,u2=logs(2)
_,u3=logs(3)
l5,u5=logs(5)
assert (C//2)*u3+b*u5+(2*B+132)*u2<(C//2)*l5

def norm(z):
    return sum(x*x for x in z)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

norms={norm((x,y)) for x in range(-2,3) for y in range(-2,3)}
assert [j for j in range(3) if j in norms and j+2 in norms]==[0,2]

d=((0,0),(1,1),(1,1))
e=((5,0),(0,3),(0,3))
p=((-25,4),(-29,8),(11,24))
for i in (1,2):
    assert (norm(d[i])-norm(d[0]),
            2*(dot(d[i],e[i])-dot(d[0],e[0])),
            norm(e[i])-norm(e[0]))==(2,6,-16)
assert 2*5**2+6*5-16==8**2

def numerators(Y,z,X):
    linear=((0,4*X[0]),(4*X[1],0),(4*X[2],0))
    return [tuple(Y*Y*(z*j+k)+Y*l+z*m
                  for j,k,l,m in zip(v,w,b,u))
            for v,w,b,u in zip(d,e,linear,p)]

def targets(X,h2):
    fs=numerators(5,5,X)
    coords=[tuple(F(x,80) for x in f) for f in fs]
    return coords,[h+norm(z) for h,z in zip((34,26,h2),coords)]

coords,ns=targets((3,1,3),10)
assert coords==[(0,1),(0,3),(3,4)] and ns==[35]*3
assert targets((3,1,1),2)[1]==[35,35,F(97,4)]
r0,r1,r2=numerators(-1,1,(0,0,0))
assert norm(r1)-norm(r0)==norm(r2)-norm(r0)==512
print("PASS plateau", [0,2], "literal", ns, "failed", F(97,4), "T=0",512)
