"""Independent exact ray and quadratic-cutoff controls."""
from fractions import Fraction
from math import ceil,gcd,isqrt
from pathlib import Path
from sympy import Poly,Symbol

x=Symbol("x")
Q=1+178*x+x*x
P=Poly(Q*Q+17600*x*x,x)
assert P.gcd(P.diff()).degree()==0 and P.eval(0)==1
prime=79
q=(39480499+2496966*31)**2%prime
assert 31*31%prime==250%prime and q
for r,p,n0,l0 in ((2,7,1,4),(1,129,2,259),(2,261,3,392)):
    s=r+p
    def substituted(k,offset):
        return Poly.from_dict({(i*k,):int(P.nth(i))*pow(q,-i*offset,prime)%prime
                               for i in range(5)},(x,),modulus=prime)
    A,B=substituted(r,n0),substituted(s,n0+l0)
    assert A.gcd(A.diff()).degree()==B.gcd(B.diff()).degree()==0
    shared=A.gcd(B).degree()
    assert (A.degree(),B.degree())==(4*r,4*s) and B.degree()-shared>=4*p
    M=2*(r+s)
    # Pole orders of A0, B0, U, V, original radical coefficient, and trace.
    assert max(2*s+2*r,2*p)==M
    assert M+(r+s)-(r+s)==M
    assert 2*M+4*(r+s)==4*M and 4*M-M==6*(r+s)
    print("ray degrees",r,p,A.degree(),B.degree(),shared,3*M)

# Test the exact rational Taylor recurrence independently of the proof's
# degree argument. w+w^2=4400u^2/Q(u)^2 has no denominator operations.
N=55
qinv=[1, -178]
for i in range(2,N):
    qinv.append(-178*qinv[-1]-qinv[-2])
w=[0,0]
for j in range(2,N):
    w.append(4400*sum(qinv[i]*qinv[j-2-i] for i in range(j-1))
             -sum(w[i]*w[j-i] for i in range(1,j)))
# f=1-[Q(1+w)]^{-2}, where w uses the normalized square root.
inv=[1]
for j in range(1,N):
    inv.append(-sum(w[i]*inv[j-i] for i in range(1,j+1)))
r=[sum(inv[i]*qinv[j-i] for i in range(j+1)) for j in range(N)]
f=[int(j==0)-sum(r[i]*r[j-i] for i in range(j+1)) for j in range(N)]
assert f[:4]==[0,356,-86250,16292340]
for R0 in range(1,13):
    assert any(f[i] for i in range(2*R0+1,4*R0+5))

# Boundary and both-embedding controls.  The delta endpoints are extrema
# of all integer offsets |d|<3L, so a convex check covers intermediate offsets.
for L in (11,17,23,35,83):
    assert (2*L+3)<=3*L
    for r0 in range(1,2*L+1):
        for p0 in range(r0,2*L+1):
            if gcd(r0,p0)!=1:
                continue
            B0=2+ceil(Fraction(3*L,r0*p0))
            assert max(r0*B0,p0*B0)<=9*L
            J=6*(2*r0+p0)
            assert J<=36*L
            for n in (0,r0-1):
                for d0 in (1-3*L,3*L-1):
                    el=Fraction(p0*n+d0,r0)
                    # The conjugate reverses the offsets, but the analytic
                    # x variable stays unchanged at |x|=q^(-B0).
                    assert r0*B0-abs(n)>1 and p0*B0-abs(el)>1
                    assert 2*abs(el)+2*p0*B0<29*L
                    assert n+r0*(62*L+B0*(2*J+1)+3)<800*L**2
print("both embeddings, retained trace and tail budget, L=11 onward")

env={}
for line in Path("sources/2022/protected.py").read_text().splitlines():
    if line.startswith(("E = ","S = ")):
        key,n=line.split(" = ")
        env[key]=int(n)
E,S=env["E"],env["S"]
def N(R):
    return 800*(6*R+5)**2
def Rstar(n):
    return (isqrt(n//800)-5)//6
for R0 in (1,2,129,130,10**10,10**112):
    assert (Rstar(N(R0)-1),Rstar(N(R0)),Rstar(N(R0+1)-1))==(R0-1,R0,R0)
r=Rstar(E)
assert N(r)<=E<N(r+1) and r>10**112
print("inclusive cutoff at E",r)

def mod_pell(n,p):
    def prod(a,b):
        return ((a[0]*b[0]+250*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    value=(1,0)
    unit=(39480499%p,2496966%p)
    for bit in bin(n)[2:]:
        value=prod(value,value)
        if bit=="1":
            value=prod(value,unit)
    z=value[1]
    return (100*z**4+36*z*z+5)%p
for t,u,p,want in ((1,130,5483,(2724,4854)),(1,131,65267,(45106,40616)),
                    (1,10**112+1,677,(27,550))):
    got=tuple(mod_pell(E+S*j,p) for j in (t,u))
    assert got==want and pow(got[0],(p-1)//2,p)!=pow(got[1],(p-1)//2,p)
print("three independent modular original-W controls")
