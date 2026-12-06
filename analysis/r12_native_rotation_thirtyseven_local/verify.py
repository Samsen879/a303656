E,U,V = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
exps = (E//2,(K+U)//2,K//2,U//2,(U+V)//2)

def row(p):
    return [pow(b,e,p) for b,e in zip((3,3,3,5,5),exps)]

def sq(a,p):
    return a%p in {j*j%p for j in range(p)}

def cycle(p,s,j):
    x,u,v,z,w = row(p)
    A,P,Q = 4*x*x-u*u-v*v-z*z-w*w,u*v+s*z*w,s*u*w-z*v
    d = pow(37,-1,p)
    a,b = 35*d%p,12*d%p
    c,f,R = 1,0,[]
    while True:
        R.append((A+2*(-1 if j==2 else 1)*(P*c-Q*f))%p)
        c,f = (a*c-b*f)%p,(a*f+b*c)%p
        if (c,f)==(1,0):
            return R

p,m,i = 37,37**3,41187
assert i%p==6 and i*i%m==m-1
x,u,v,z,w = row(m)
def vu(n):
    n %= m
    assert n
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e,n%p
assert [vu((v+s*t*i*w)*(u-t*i*z))
        for s in (1,-1) for t in (1,-1)] == \
       [(1,21),(1,13),(0,33),(2,15)]
assert (4*x*x-u*u-v*v-z*z-w*w)%p==4
assert [sq(a,p) for a in (21,13,31,14,26,19)] == \
       [True,False,False,False,True,False]

for t,expected in ((1,[31,14]),(-1,[26,19])):
    root=t*i
    G=(v+root*w)*(u-root*z)%m
    A=4*x*x-u*u-v*v-z*z-w*w
    assert G%p==0
    factor=35+t*12*root
    assert factor%p
    assert [(A+sign*(G//p)*factor)%p for sign in (1,-1)]==expected
assert cycle(3,1,0)==[0,2]
assert cycle(7,1,2)==[0,3,0,4]
assert cycle(23,1,2)==[20,10,20,11,2,12,2,11]
assert cycle(11,-1,0)[-1]==10 and not sq(10,11)
assert cycle(3,-1,2)[-1]==2
assert [len(cycle(p,1,0)) for p in (5,67)]==[4,34]
assert [cycle(5,1,0)[e%4] for e in (5,-5)]==[1,1]
assert [cycle(67,1,0)[e%34] for e in (5,-5)]==[54,14]
assert all(sq(a,67) for a in (54,14))
print("PASS")
