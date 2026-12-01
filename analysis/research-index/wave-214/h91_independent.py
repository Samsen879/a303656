"""Direct ring powers, independent CRT and integral Laurent identities."""
from math import gcd, isqrt
from pathlib import Path
from sympy import Symbol, Poly, expand

s=Path("sources/2031/protected.py").read_text()
data=dict(line.split(" = ") for line in s.splitlines() if line.startswith(("E = ","S = ")))
E,S=(int(data[k]) for k in "ES")

def pair(z,w,p):
    a,b=z
    c,d=w
    return ((a*c+250*b*d)%p,(a*d+b*c)%p)

def pell(n,p):
    state=(1,0)
    base=(39480499,2496966)
    for bit in bin(n)[2:]:
        state=pair(state,state,p)
        if bit=="1":
            state=pair(state,base,p)
    return state

def W(z):
    return 100*z**4+36*z*z+5

a,b=39480499,2496966
assert a*a-250*b*b==1 and a+a-1>2**26
assert 7*30**6*3**5*16*3*110*44 < 5*2**56
assert E>max(2**59*690**3*10**203,2**53*690*(10**105+4)**2)
assert 2**52 < 2*(a*a+250*b*b)-1
assert 2+4*10**6*(2*10**6+2)<26*E
U=Symbol("U")
z2=(U-U**-1)**2/1000
P=expand(10000*U**4*(100*z2*z2+36*z2+5))
assert P==U**8+356*U**6+49286*U**4+356*U**2+1
D=Poly(U**4+998*U**2+1,U)
assert Poly(P-690000*U**4,U).rem(D).is_zero
assert Poly(P,U).rem(D).as_expr()==-688620000*U**2-690000
assert expand(10**6*U**4*(1+z2)**2)==expand((U**4+998*U**2+1)**2)
sq={r*r%31 for r in range(31)}
assert all(r not in sq for r in (29,26,22))
assert (14**2%31,19**2%31,12**2%31)==(10,20,20)
assert ((178+40*19)**2-4)%31==29
assert tuple((c-178-40*12)%31 for c in (2,-2))==(26,22)
assert (15*22500**4*10**6)**8<10**203

lifts=[]
for p,d,start,slope,step,unit in (
    (5483,2741,1790,4992,3903,686),(65267,32633,8118,37887,45534,48059)):
    assert all(p%i for i in range(2,isqrt(p)+1))
    m=p**3
    seed=pell(E+S*start,m)
    inc=pell(S*d,m)
    assert (inc[0]%p,inc[1]%p)==(1,0)
    # Obtain the divided carry from the derivative and one-step coefficient.
    z=seed[1]
    dz=(pair(seed,inc,m)[1]-z)//p
    # Wrap-around changes dz by a multiple of p^2.
    assert ((400*z**3+72*z)*dz)%p==slope
    assert W(z)%(p*p)==(-slope*step%p)*p
    address=start+d*step
    assert W(pell(E+S*address,m)[1])%m==unit*p*p
    assert pell(S*d*p*p,m)==(1,0)
    lifts.append((address,d*p*p))
M=lifts[0][1]*lifts[1][1]
assert gcd(lifts[0][1],lifts[1][1])==1
r=sum(a*(M//m)*pow(M//m,-1,m) for a,m in lifts)%M
assert (r,M)==(7746345092202937268419016,11454861165570559458861613)
assert pell(E,5)==(1,3) and pell(S,5)==(1,0) and W(3)%5==4
print("Laurent coefficients and norm budgets pass; joint exact phase",r,M,5483*65267)
