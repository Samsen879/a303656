import sympy as s

x,u,v,z,w,d,k,m,e,X,t,l = s.symbols(
    "x u v z w d k m e X t l", real=True)
h1,h2 = u*u+z*z, v*v+w*w
r = h2-h1
a = d/(2*k*m)
q = m*r+e*v*X
b = X-t
D = d*d*v*v*b*(X+t)
P = q*(-a*v+l*t)+e*a*v*v*(X+t)
I = d*v*t*(a*v+l*X)
J = d*v*X*(a*v+l*X)

def eq(A,B):
    assert s.cancel(A-B) == 0

eq(q*I-d*v*X*P, D*r/(2*k*b))
eq(q*P+d*v*X*I, q*P+d*v*t*J)
for eps in (-1,1):
    W = eps*k*b/2
    lhs = P**2+I**2+(q*q+d*d*v*v*X*X)*(k*b)**2/4
    lhs -= (P-d*v*t*W)**2+(J+q*W)**2
    avg = -(a*v+l*X)**2+(k*b)**2/4
    avg -= eps*k*(q*(a*v+l*b)-e*t*v*v*a)/(d*v)
    eq(lhs,D*avg)
    hj = h1 if eps == 1 else h2
    eq(avg.subs(l,0)-x*x+(h1+h2)/2,
       (k*b/2-eps*e*v/(2*m*k))**2-x*x+hj
       -(a*a+e*e/(4*m*m*k*k))*v*v)
Q,Q0 = r+s.I*v*(x+u),r+s.I*v*u
eq(Q*s.conjugate(Q)-Q0*s.conjugate(Q0),v*v*x*(x+2*u))
for root in (0,-2*u):
    assert s.hessian(Q.subs(x,root),(u,v,z,w)).det() == 12
print("PASS")
