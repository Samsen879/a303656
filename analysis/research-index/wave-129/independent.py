"""Independent norm identity, protected local lifts, and fixed-J Jacobian checks."""
from ast import Assign, Name, literal_eval, parse
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

# Laurent-polynomial derivation of the norm numerator.
def multiply(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            out[i+j]=out.get(i+j,0)+x*y
    return out
a={2:1,-2:-1}
a2=multiply(a,a)
a4=multiply(a2,a2)
numerator={i+8:a4.get(i,0)+360*a2.get(i,0)+50000*(i==0)
           for i in set(a4)|set(a2)|{0}}
assert numerator=={16:1,12:356,8:49286,4:356,0:1}

def f(x):
    return sum(c*x**i for i,c in numerator.items())
def df(x):
    return sum(i*c*x**(i-1) for i,c in numerator.items() if i)

p=5483
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert pow(11,(p-1)//2,p)==p-1 and pow(10,(p-1)//2,p)==1
def lift(x, fun, deriv, prime):
    assert fun(x)%prime==0
    return x+prime*((-fun(x)//prime)*pow(deriv(x),-1,prime)%prime)

s=lift(267,lambda x:x*x-10,lambda x:2*x,p)
alpha=lift(4535,f,df,p)
w=lift(4358,lambda x:x*x-alpha,lambda x:2*x,p)
assert f(alpha)%p**2==0 and df(alpha)%p==3689
assert w*w%p**2==alpha
assert 4443**2-10*1405**2==-1

src=Path("sources/1618/frozen_orbit.py").read_text()
settings={}
for node in parse(src).body:
    if isinstance(node,Assign) and isinstance(node.targets[0],Name):
        k=node.targets[0].id
        if k in {"R","M","K","T"}:
            settings[k]=literal_eval(node.value)
R,M,K,T=(settings[k] for k in ("R","M","K","T"))
history=Path("receipts/nine-and-47.stdout").read_text()
assert f"R = {R}\n" in history and f"M = {M}\n" in history
m=R+M*(K+2695*T)
beta=pow(4443+1405*s,2,p*p)
x=pow(beta,m,p*p)
assert (x%p,pow(4443+1405*s,m,p))==(4535,4358)
assert (100*x**8)%p
z=((x*x-pow(x,-2,p*p))*pow(10*s,-1,p*p))%(p*p)
assert (100*z**4+36*z*z+5)%(p*p)==5483*4895
assert f(x)%(p*p)!=0 and f(x)%p==0

for e in (0,1,2,20,100):
    # Recover each 2^e-th root modulo p via the odd-order square subgroup.
    unit=alpha*pow(x,-1,p*p)%(p*p)
    power=1<<e
    residue=pow(unit,pow(power,-1,(p-1)//2),p)
    y=lift(residue,lambda z:pow(z,power,p*p)-unit,
           lambda z:power*pow(z,power-1,p),p)
    assert pow(y,power,p*p)==unit
assert 2*(36+11*2)-16==100

# Separate native e73 valuation in the original Pell coordinates.
def pell(e,mod):
    def matmul(a,b):
        return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%mod
                     for i in range(2) for j in range(2))
    a=(1,0,0,1)
    base=(39480499,250*2496966,2496966,39480499)
    for bit in bin(e)[2:]:
        a=matmul(a,a)
        if bit=="1":
            a=matmul(a,base)
    return a[0],a[2]
q=4259**2
assert pell(M,q)==(1,0)
z=pell(2*m,q)[1]
assert (1000*z**4+360*z*z+73)%q==4259*4017
print("1618 independent Laurent norm, simple p^2 lift, even-cover roots and protected residues")

# Load the frozen local fixtures. Check the full Jacobian directly in
# coefficient order, independently of the determinant factorization.
with redirect_stdout(StringIO()):
    u=run_path("sources/1620/verify.py")
def square(f):
    out=[0]*34
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            out[i+j]+=x*y
    return out
def residual(P,Q,D,J):
    pp,qq,dd=map(square,(P,Q,D))
    target=[0]*34
    for i,x in enumerate(J):
        for j,y in enumerate(u["G"]):
            target[i+j]+=x*y
    t=u["t"]
    return [pp[i]+qq[i]-t*dd[i]+(dd[i-1] if i else 0)-target[i]
            for i in range(34)]
def jacobian(P,Q,D,which):
    cols=[]
    for f in (P,Q):
        for k in range(16):
            cols.append([0]*k+[2*c for c in f]+[0]*(17-k))
    f=(P,Q)[which]
    cols.append([0]*16+[2*c for c in f]+[0])
    dcol=[0]*34
    for i,d in enumerate(D):
        dcol[16+i]-=2*u["t"]*d
        dcol[17+i]+=2*d
    cols.append(dcol)
    assert len(cols)==34 and all(len(c)==34 for c in cols)
    return list(map(list,zip(*cols)))

def det_and_solution(A,B):
    rows=[list(map(F,r))+[F(v)] for r,v in zip(A,B)]
    n=len(rows)
    determinant=F(1)
    for j in range(n):
        i=next(i for i in range(j,n) if rows[i][j])
        if i!=j:
            rows[i],rows[j]=rows[j],rows[i]
            determinant=-determinant
        val=rows[j][j]
        determinant*=val
        for i in range(j+1,n):
            m=rows[i][j]/val
            if m:
                for k in range(j,n+1):
                    rows[i][k]-=m*rows[j][k]
    answer=[F(0)]*n
    for i in range(n-1,-1,-1):
        answer[i]=(rows[i][-1]-sum(rows[i][j]*answer[j] for j in range(i+1,n)))/rows[i][i]
    return determinant,answer

def vp(v,p):
    assert v
    e=0
    while v%p==0:
        e+=1;v//=p
    return e
for p,k,e,which,names in [(2,77,38,1,("P","Q","D")),(3,3,1,0,("P3","Q3","D3"))]:
    P,Q,D=(u[x][:] for x in names)
    J=u["K"]
    old=residual(P,Q,D,J)
    assert all(x%p**k==0 for x in old)
    determinant,delta=det_and_solution(jacobian(P,Q,D,which),[-r for r in old])
    assert determinant.denominator==1 and vp(determinant.numerator,p)==e
    new_k=2*(k-e)
    modulus=p**new_k
    changes=[x.numerator*pow(x.denominator,-1,modulus)%modulus for x in delta]
    assert all(x%p**(k-e)==0 for x in changes)
    for i in range(16):
        P[i]+=changes[i];Q[i]+=changes[16+i]
    (P,Q)[which][-1]+=changes[32]
    D[-1]+=changes[33]
    assert all(x%modulus==0 for x in residual(P,Q,D,J))
    print("1620 direct fixed-J Jacobian",p,e,"first Newton step reaches",new_k)

def eval_poly(f,x):
    return sum(c*x**i for i,c in enumerate(f))
assert eval_poly(u["K"],u["t"]+1)==-1249921365823188009402374
assert eval_poly(u["G"],u["t"]+1)>0
