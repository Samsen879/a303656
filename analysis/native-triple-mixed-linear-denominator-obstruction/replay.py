from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
B=18981
assert all(x%2==0 for x in (C,K,U,W))
assert C-K-U>=2 and 2*(U+W)<C-1 and C-U-W>=16
assert 4*128**2 < 5**16
assert (1+2*64)**2 < 2**15 and 16*28**2 < 2**14
assert 4*28**2+2**14*(1+2*64)**2*4 < 2**32
assert 2*B+32<38000 and 2*(B+516)+6==39000
assert 2*B+2<41000 and 60000<2*170000<U//2

def logbounds(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,u2=logbounds(2)
l3,u3=logbounds(3)
l5,u5=logbounds(5)
es=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),
    (0,U//2),(K//2,0),(0,(U+W)//2))
terms=[]
for row in cw(range(7),6):
    a=sum(es[i][0] for i in row)
    b=sum(es[i][1] for i in row)
    terms.append((a*l3+b*l5,a*u3+b*u5))
terms.sort()
assert len(terms)==924
assert min(y[0]-x[1] for x,y in zip(terms,terms[1:]))>38000*u2

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

c,u,v=12,(36,0),(-27,9)
D=((11,5),(13,11),(11,13))
for i in (1,2):
    w=tuple(x-y for x,y in zip(D[i],D[0]))
    assert (2*dot(u,w),2*dot(v,w))==((c*c,0) if i==1 else (0,c*c))
    assert dot(D[i],D[i])-dot(D[0],D[0])==c*c

def check(Y):
    labels=(1+Y**2,3**2+1,1+1)
    T=Y+1
    a,b=(labels[0]-h-T*T for h in labels[1:])
    coords=[tuple(F(x*a+y*b+z*T*T,c*T) for x,y,z in zip(u,v,w))
            for w in D]
    ns=[h+dot(w,w) for h,w in zip(labels,coords)]
    assert ns[0]==ns[1]==ns[2] and labels[0]<ns[0]<=2*labels[0]
    return coords,ns[0]

z,n=check(5)
assert z==[(0,1),(1,4),(0,5)] and n==27
assert check(25)[1]==F(1781867,1521)
print("PASS mixed line",len(terms),n,check(25)[1])
