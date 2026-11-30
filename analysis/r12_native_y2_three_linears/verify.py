import sympy as s

x,y = s.symbols("x y")
L,t,a,b,A,B,c,d,e,f,g,h = s.symbols("L t a b A B c d e f g h")
P = L*(y+t*x+a)*(y-t*x+b)
E = B*x*x+A*x*y+c*x+d*y+e
M = f*x+g*y+h

def cf(q,i,j):
    return s.Poly(s.expand(q),x,y).coeff_monomial(x**i*y**j)

assert (cf(P*E,1,3),cf(P*E,2,2)) == (L*A,L*B)
assert [cf(P*M,i,j) for i,j in ((1,3),(2,2),(4,0),(3,1))] == [0]*4
assert [cf(E**2,i,j) for i,j in ((2,2),(4,0),(3,1))] == [A**2,B**2,2*A*B]
print("PASS")
