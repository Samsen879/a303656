from itertools import product
from math import prod

def add(x,y): return x[0]+y[0],x[1]+y[1]
def sc(n,x): return n*x[0],n*x[1]
def sub(x,y): return add(x,sc(-1,y))
def mul(x,y):
    a,b=x; c,d=y
    return a*c-3*b*d,a*d+b*c+b*d
def sq(x): return mul(x,x)
def norm(x): return x[0]**2+x[0]*x[1]+3*x[1]**2
def div(x,y):
    a,b=mul(x,(y[0]+y[1],-y[1]))
    n=norm(y)
    return None if a%n or b%n else (a//n,b//n)
def peel(x,p):
    assert x!=(0,0)
    e=0
    while (z:=div(x,p)) is not None:
        x=z; e+=1
    return e,x
def red(x,m): return x[0]%m,x[1]%m

D,G,F,J,S=(-5,1),(18,8),(20,-60),(4,1),(-14,6)
E=mul(sq(F),G)
b=mul(D,E)
assert b==(1236000,-8000) and sq(J)==add(D,G)
assert [norm(x) for x in (D,G,F,J,S)]==[23,660,10000,23,220]
for pi,vals in (((2,0),(0,1,5)),((0,1),(0,0,1)),
                ((5,-1),(1,0,1))):
    assert tuple(peel(x,pi)[0] for x in (D,S,b))==vals

# p, residue of omega, uniformizer, U, V, approximate Z, symbol
rows=(
 (2,None,(2,0),(0,-2),(1,0),(124,56),-1),
 (3,0,(0,1),(1,0),(0,0),(-5,-3),1),
 (3,1,(1,-1),(1,0),(-1,0),(-2,-3),1),
 (5,4,(1,1),(1,0),(0,0),(-22,11),-1),
 (5,2,(2,-1),(0,0),(1,0),(-257,121),-1),
 (11,6,(-1,2),(1,0),(0,0),(-24,-38),1),
 (23,5,(5,-1),(0,0),(1,0),(59,-19),1),
 (23,19,(4,1),(0,0),(1,0),(427,549),1),
)
signs=[]
for p,w,pi,u,v,z,expected in rows:
    u2,v2=sq(u),sq(v)
    rhs=add(mul(D,sq(u2)),mul(E,sq(v2)))
    delta=peel(sub(sq(z),rhs),pi)[0]
    derivative=peel(sc(2,z),pi)[0]
    assert delta>2*derivative
    f=sub(sub(mul(J,z),mul(D,u2)),mul(mul(F,G),v2))
    a,f0=peel(f,pi)
    c,s0=peel(S,pi)
    # The exact Hensel lift preserves the squareclass used below.
    assert delta-derivative+peel(J,pi)[0]>=a+(3 if p==2 else 1)

    if p==2:
        assert (a,c,red(f0,8),red(s0,8))==(3,1,(2,5),(1,3))
        # A norm would imply 2*x^2 - s0*y^2 = f0 with y a unit.
        residues=set(product(range(8),repeat=2))
        units={red(sq(y),8) for y in residues if y[0]%2 or y[1]%2}
        twice={red(sc(2,sq(x)),8) for x in residues}
        norms={red(sub(x,mul(s0,y)),8) for x in twice for y in units}
        assert red(f0,4) in {red(z,4) for z in norms}
        assert red(f0,8) not in norms
        sign=-1
    else:
        def chi(x):
            t=(x[0]+w*x[1])%p
            assert t
            return 1 if pow(t,(p-1)//2,p)==1 else -1
        sign=(-1)**(a*c*((p-1)//2))*chi(f0)**c*chi(s0)**a
    assert sign==expected
    signs.append(sign)

assert prod(signs)==-1
print(signs, prod(signs))
