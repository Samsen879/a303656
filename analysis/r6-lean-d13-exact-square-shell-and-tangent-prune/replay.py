"""Independent integer check of one fixed exchange and its local CRT cover."""
from functools import cache
from math import gcd, isqrt, prod

E = (20748,45220,13260,184756,15708,20020,12540)
MARKS = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)


def quotient(n, d):
    a, r = divmod(n, d)
    assert r == 0
    return a


@cache
def phi(n):
    divisors = {x for r in range(1,isqrt(n)+1) if n%r==0 for x in (r,n//r)}
    return quotient(3**n-1,prod(phi(r) for r in sorted(divisors-{n})))


def aur(n):
    return gcd(phi(n),3**(n//6)+1+3**((n//6+1)//2))


def input_chart():
    orders = (3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,
        2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342)
    a = 8*quotient(prod(map(phi,orders))*aur(918)*aur(1026),
        4*19*19441*25480398173*647*806238245474547206594600647)
    d = quotient(3**13*23676985187207678801*prod(map(phi,
        (272,304,816,2448,2736,8208,139536))),
        1155979998277555969873265235621575441*5641553)
    # The one declared stock exchange, with independently checked quotients.
    x = quotient(a,37*2053)*103*307
    B,C = 3**92378,3**22610
    A,S = quotient(B-C,2),quotient(B+C,2)
    K,t = quotient(A,x),quotient(S,d)
    M = ((13*x)**2+t*t)*((13*d)**2+K*K)
    I = 2*(K*t-169*x*d)
    V = isqrt(2*B*B+25)
    assert B < (7*B)//5 <= V
    assert (13*B)**2 < M <= (13*((7*B)//5))**2 <= (13*V)**2
    assert (x*d)%1181==422 and (K*t+169*x*d)%1181==0
    assert M==169*C*C+(K*t+169*x*d)**2
    return M,I,x,d


def crt(values, moduli):
    P = prod(moduli)
    return sum(a*(P//m)*pow(P//m,-1,m) for a,m in zip(values,moduli))%P


def grade(i,j):
    return (i&j).bit_count()%2


def code(n,p):
    return 2 if n%(p*p)==0 else int(n%p==0)


def probe(M,H,r,b=1):
    return (M+b*r*r)**2-676*H*r*r


M,I,x,d = input_chart()
q = 1181
assert M%(q*q)==169*pow(3,45220,q*q)%(q*q)==419424
assert 13*x*d%13==0 and (M%64896,I%338)==(4029,270)
# Prime checking only for the 13 declared read primes.
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*MARKS,*INERT))

moduli = [64896]
witnesses = [(961,28029,1115)]
# Local marker witnesses, with coarse precision at the one obstructing prime.
for i,(p,X,Y) in enumerate(zip(MARKS,(468,13,38,10269376,556,340568460782,4956428569561),
                             (4887,13,829,19991651,2279,574042599853,23149823580554)),1):
    U = 1
    expected = [grade(i,j) for j in range(1,8)]
    moduli.append(p if p==q else p*p)
    witnesses.append((X,Y,U))
    if p==q:
        assert [int((1-pow(3,e,p))%p==0) for e in E]==expected
        roots = [r for r in range(1,p)
                 if (r+M*pow(r,-1,p))*pow(26,-1,p)%p in (1,p-1)]
        assert roots==[13,1168]
        for r in roots:
            for j in range(p):
                x0 = r+j*p
                y0 = M*pow(x0,-1,p*p)%(p*p)
                u0 = (x0+y0)*pow(26,-1,p*p)%(p*p)
                assert code((u0*u0-pow(3,45220,p*p))%(p*p),p)==2
        continue
    assert [code((U*U-pow(3,e,p*p))%(p*p),p) for e in E]==expected
    assert all(code(probe(M,pow(3,e,p*p),X),p)==g for e,g in zip(E,expected))
for p,w in zip(INERT,((2,11,25),(2,118,107),(1,44,210),(1,480,283),
                      (1,913,183),(1,8322185710,2297345066))):
    moduli.append(p*p)
    witnesses.append(w)
    assert all(code(w[2]**2-pow(3,e,p*p),p)==0 for e in E)
    assert all(code(probe(M,pow(3,e,p*p),w[0]),p)==0 for e in E)

assert all(gcd(m,n)==1 for j,m in enumerate(moduli) for n in moduli[:j])
for m,(X,Y,U) in zip(moduli,witnesses):
    assert (X*Y-M)%m==(X+Y-26*U)%m==0
X,Y,U = (crt(column,moduli) for column in zip(*witnesses))
N = prod(moduli)
assert (X,Y,U) == (
    5886961926129403303261009790671788798086492137893399592336625539361888833,
    4567872156959218397429949505088262843571873989985537766114677258918533501,
    7184221069141338401231245034003257831701757477442000358110925681655220315)
assert (X*Y-M)%N==(X+Y-26*U)%N==0
assert (5*(Y-X)+12*I)%338==(-12*(Y-X)+5*I)%338==0
assert (U%64,U%3)==(27,2)
assert all((U-w[2])%p==0 for p,w in zip(moduli,witnesses))

# Use the other orientation of the 53 branch without changing the panel.
p = 53
assert M%p**3==115434 and quotient(M,p)%p**2==2178
assert (72504*556-M)%p**3==(72504+556-26*2810)%p**3==0
assert 72504==p*1368 and gcd(p,1368)==1
for j,e in enumerate(E,1):
    H = pow(3,e,p*p)
    assert code(probe(M,H,72504),p)==2
    assert code(probe(quotient(M,p),H,1368,p),p)==grade(5,j)
print("PASS: literal exchange, exact divisibility, and real height band")
print("PASS: one CRT class for signed phase, both heads, six exact marks, six inert rows")
print("PASS: all 2362 coarse 1181 lifts fail at e=45220; nonunit 53 cofactor recovers row")
