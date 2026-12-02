"""Independent norm-character and Hensel controls, including repeated q."""
from itertools import product
from pathlib import Path
from sympy import Poly,Symbol

d={}
exec(Path("sources/2004/rank7_theta_trace_corestriction.py").read_text().split("assert sha256(','.join")[0],d)
G,J,t=(d[k] for k in ("G","J","t"))
x=Symbol("x")
Gi=Poly.from_list(G[::-1],x)
Ji=Poly.from_list(J[::-1],x).shift(-t)
H=Poly(t-x,x)*Gi*Ji
Hr=H.set_modulus(7)
q=Poly(x*x+2*x+2,x,modulus=7)
g2=Poly(x*x-2*x-2,x,modulus=7)
g20=next(f for f,e in Gi.set_modulus(7).factor_list()[1] if f.degree()==20 and e==1)
assert Hr.gcd(Hr.diff()).degree()==5

def quadchar(n):
    return {0:0,1:1,6:-1}[pow(int(n)%7,3,7)]
def char(poly,f):
    return quadchar(f.resultant(poly.rem(f)))

N=9
M=7**N
def arithmetic(B,C):
    def multiply(a,b,m):
        x,y=a
        z,w=b
        return ((x*z+C*y*w)%m,(x*w+y*z+B*y*w)%m)
    def val(f,a,m):
        r=(0,0)
        for z in f.all_coeffs():
            u,v=multiply(r,a,m)
            r=((u+int(z))%m,v)
        return r
    return val

def valuation(z):
    if z==0:
        return N
    v=0
    while z%7==0:
        v+=1
        z//=7
    return v

def lift_branch(B,C,target):
    v=arithmetic(B,C)
    a=(0,1)
    for i in range(1,N):
        h=7**i
        choices=[(a[0]+h*r,a[1]+h*s) for r,s in product(range(7),repeat=2)
                 if v(H,(a[0]+h*r,a[1]+h*s),7*h)==(target%(7*h),0)]
        a,=choices
    assert v(H,a,M)==(target,0)
    u,w=a
    return a,Poly(x*x-(2*u+B*w)*x+u*u+B*u*w-C*w*w,x)

def crt_lift(f):
    coeff=list(map(int,f.all_coeffs()[::-1]))
    res=[(M*((2 if i==0 else 0)*pow(M,-1,4))+4*c*pow(4,-1,M))%(4*M)
         for i,c in enumerate(coeff[:-1])]+[1]
    result=Poly.from_list(res[::-1],x)
    assert res[0]%4==2 and all(k%2==0 for k in res[1:-1])
    assert all((a-b)%M==0 for a,b in zip(coeff,res))
    return result

def corrected(S):
    words=[]
    R=S.set_modulus(7)
    for f in (q,g2,g20):
        U=R
        m=0
        while U.rem(f).is_zero:
            U=U.exquo(f)
            m+=1
        D=Hr.exquo(f)
        assert char(D,f) and char(U,f)
        words.append((m,char(U,f)*char(D,f)**m))
    return tuple(words)

def repeated(B,C,U):
    roots,fac=zip(*(lift_branch(B,C,y) for y in (49,196)))
    assert min(valuation(a-b) for a,b in zip(*roots))==2
    S=crt_lift(U*fac[0]*fac[1])
    value=arithmetic(B,C)
    for alpha in roots:
        assert value(S,alpha,M)==(0,0)
        assert min(map(valuation,value(S.diff(),alpha,7**3)))==2
        assert value(H,alpha,M) in ((49,0),(196,0))
    assert char(Hr,U.set_modulus(7))==1
    return corrected(S)

result=[]
for seq in ((2,2,3),(3,0,1)):
    a,b,c=seq
    z=repeated(2,2,Poly(x**3+c*x*x+b*x+a,x))
    result.append(z)
assert result==[((0,1),(2,1),(0,1)),((0,1),(2,-1),(0,1))]
print("repeated g2",result)

result={}
for a,b,c in product(range(7),repeat=3):
    U=Poly(x**3+c*x*x+b*x+a,x)
    F=U.set_modulus(7)
    if not F.is_irreducible or char(Hr,F)!=1 or char(q*q*F,g2)!=1 or char(q*q*F,g20)!=1:
        continue
    sign=char(F,q)
    if sign and sign not in result:
        r=repeated(-2,-2,U)
        assert r==((2,sign),(0,1),(0,1))
        result[sign]=(a,b,c)
    if len(result)==2:
        break
assert set(result)=={1,-1}
print("new repeated q controls",sorted(result.items()))

S=crt_lift(Poly(x**5+4*x*x+5,x)*Poly((x-t)**2+49,x))
assert corrected(S)==((0,1),(0,1),(0,1))
value=arithmetic(0,-1)
for alpha in ((t,7),(t,-7)):
    assert value(S,alpha,M)==(0,0)
    assert min(map(valuation,value(S.diff(),alpha,49)))==1
    lead=value(H,alpha,7**7)
    assert min(map(valuation,lead))==6
    assert char(Poly(lead[0]//7**6+(lead[1]//7**6)*x,x,modulus=7),
                Poly(x*x+1,x,modulus=7))==1
print("nonsplit X-2 shell, both exact Hensel starts, all three signs positive")
