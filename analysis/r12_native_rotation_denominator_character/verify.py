E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
exps = (E//2,(K+U)//2,K//2,U//2,(U+W)//2)

def row(p):
    return [pow(b,e,p) for b,e in zip((3,3,3,5,5),exps)]

def char(a,p):
    t = pow(a%p,(p-1)//2,p)
    return -1 if t == p-1 else t

def data(p,sign):
    x,u,v,z,w = row(p)
    return ((4*x*x-u*u-v*v-z*z-w*w)%p,
            (u*v+sign*z*w)%p,(sign*u*w-z*v)%p)

assert row(5) == [3,2,1,0,0]
x,u,v,z,w = row(25)
assert [x,u,v,z,w] == [18,7,1,0,0]
assert (4*x*x-(u-v)**2)%25 == 10
assert [data(67,t) for t in (1,-1)] == [(18,48,51),(18,58,0)]
assert ((27**2-3**2)%67, (2*27*3)%67, (27**2+3**2)%67) == (50,28,1)

gate = []
for p in (13,17,29,37):
    _,u,v,z,w = row(p)
    gate.append((char(p,5)*char(p,67),(u*u+z*z)%p,(v*v+w*w)%p))
assert gate == [(1,0,0),(-1,4,8),(1,0,2),(-1,0,0)]

m,n,q = -2184,-6887,7225
assert m*m+n*n == q*q
def numerator(p,sign):
    a,b,c = data(p,sign)
    return (a*q+2*(b*m-c*n))%p
assert [numerator(5,t) for t in (1,-1)] == [4,4]
r = [numerator(67,t)*pow(q,-1,67)%67 for t in (1,-1)]
assert r == [34,50] and all(char(a,67)==-1 for a in r)
print("PASS")
