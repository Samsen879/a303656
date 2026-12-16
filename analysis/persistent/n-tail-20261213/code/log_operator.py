# OPENBLAS_NUM_THREADS=1 python3 -I -B code/log_operator.py
"""Hasse operators on Stieltjes transforms with reciprocal integer endpoints."""
from collections import Counter
from math import gcd,prod,lcm,comb,factorial
from fractions import Fraction as Rat
from sympy import Matrix,Poly,symbols,S,QQ,expand,diff,cancel
X=symbols("X")
C=Counter()

def divided(f,k):
    return Poly(f,X,domain=QQ).diff((X,k)).as_expr()/factorial(k)
def coeff(f,j):
    return Poly(f,X,domain=QQ).nth(j)
def remainder(f,z):
    h=Poly(f,X,domain=QQ)
    return -sum(t*X**(j-i)*S(1)/(z**i*i) for (j,),t in h.terms() for i in range(1,j+1))
def moment(f,z,k):
    return sum(t*S(1)/(z**(j+1+k)*(j+1+k)) for (j,),t in Poly(f,X,domain=QQ).terms())
def l1(f):
    return sum(abs(x) for x in Poly(f,X,domain=QQ).all_coeffs())
def stieltjes(Z,F,m,G,ops):
    M=max(Poly(f,X).degree() for f in F)+1
    assert len(Z)==len(F)
    assert not expand(sum(F))
    assert all(all(int(t)%z**j==0 and t.is_integer for (j,),t in Poly(f,X).terms())
                for z,f in zip(Z,F))
    for z,f in zip(Z,F):
        assert not Poly(f,X).rem(Poly((1-z*X)**m,X))
    A=lcm(*range(1,M+1))
    for k in range(m+1):
        # Compare the direct derivative of the polynomial plus logs
        # with the result after moving all derivatives under the integral.
        residual=0
        for z,f in zip(Z,F):
            lhs=divided(remainder(f,z),k)-sum(divided(f,k-j)*(-1)**(j+1)/(j*(X-1/S(z))**j)
                                                    for j in range(1,k+1))
            residual+=lhs-remainder(divided(f,k),z)
            assert all((A*x).is_integer for x in Poly(cancel(lhs),X,domain=QQ).all_coeffs())
            C['parts']+=1
        # Lower endpoints cancel only after summation.
        assert not cancel(residual)
    for op in ops:
        r=len(op)-1
        assert r<=m and op[-1]
        W=[sum(c*divided(f,k) for k,c in enumerate(op)) for f in F]
        assert all(not expand(x) for x in W)
        B=expand(sum(c*remainder(divided(f,k),z) for k,c in enumerate(op) for f,z in zip(F,Z)))
        assert A*l1(B)<=A*M*2**(M-1)*sum(map(l1,F))*sum(map(l1,op))
        assert all((A*t/G**(m+1-r)).is_integer for t in Poly(B,X,domain=QQ).all_coeffs())
        C['integrality']+=1
        C['nonzero']+=int(B!=0)
        J=max(Poly(c,X).degree() for c in op if c)
        # Recover precisely from infinity by a separate convolution.
        T=0
        for k,c in enumerate(op):
            for (j,),v in Poly(c,X).terms():
                if not v:continue
                for i in range(j-k):
                    T+=v*X**(j-k-i-1)*(-1)**k*comb(i+k,k)*sum(moment(f,z,i) for f,z in zip(F,Z))
        assert not expand(T-B)
        C['infinity']+=1

def pair(a,b,m,n,p):
    P=(1-a*X)*(1-b*X)
    f=expand(divided(P**(m+n),n))
    # Multiply by (ab)^n if needed. Coefficients must be divisible by z^j.
    M=2*m+n+1
    f*= (a*b)**(M-1)
    f=expand(f)
    assert all(moment(f,a,k)==moment(f,b,k) for k in range(n))
    assert moment(f,a,n)!=moment(f,b,n)
    # Ordinary 2nd-order equation converted to Hasse form.
    D=2*m+n
    op=[-a*b*D*(D+1-2*m),(1-m)*diff(P,X),2*P]
    # Minimal first-order operator with its degree enlarged a little.
    op1=[-diff(f,X),f]
    assert not expand(sum(op[k]*divided(f,k) for k in range(3)))
    if n>0:
        assert n+2>max(Poly(y,X).degree() for y in op if y)
    stieltjes([a,b],[f,-f],m,p,[op,op1])
    C['Jacobi']+=1

def orders():
    for n in [12,13,30,50,1000,100000]:
        for M in [100*n,1000*n,10000*n]:
            L=M//10
            d=M-L-1
            r=7*M//10
            assert n*(M-d)>M+2*n
            for h in [2,3,n//2,n]:
                assert 2*h*(r+1)>h*(M+2*h)
            C['dimension tests']+=1

def main():
    for a,b,p in [(1,3,2),(1,9,8),(2,9,7),(9,25,8),(1,729,7)]:
        for m,n in [(2,0),(2,1),(3,2),(4,3)]:
            pair(a,b,m,n,p)
    orders()
    print(C)
if __name__=="__main__":main()
