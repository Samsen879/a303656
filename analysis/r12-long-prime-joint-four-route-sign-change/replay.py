from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X,Z,J,B = 2067819897,203349,432,220
D = J//4
S = (23,31,43)
R = prod(S)

def divs(ps):
    return [prod(p for p,b in zip(ps,row) if b)
            for row in product((0,1),repeat=len(ps))]

Qs = sorted(q for q in divs(S) if q**20<=X**3)
assert Qs == [1,23]

def crt(x,M,b,e):
    return x if e==1 else x+M*((b-x)*pow(M,-1,e)%e)

def count(x,P):
    return (2*X-x)//P-(X-x)//P

N = count(B,J)
isp = bytearray(b"\1")*(Z+1)
isp[:2] = b"\0\0"
for p in range(2,isqrt(Z)+1):
    if isp[p]:
        isp[p*p:Z+1:p] = b"\0"*((Z-p*p)//p+1)

def sumq(xs):
    a = list(xs)
    while len(a)>1:
        a = [a[i]+a[i+1] for i in range(0,len(a)-1,2)] + (
             a[-1:] if len(a)%2 else [])
    return a[0] if a else F(0)

for A,E,s,t in ((3,5,3+5,3**7+5**3),(7,13,7+1,7**5+13**4)):
    h = (t-s)//4
    assert h%23==1 and all((B-z)%16==4 and z%3==2 for z in (s,t))
    good = [j for j in range(7,Z+1,4) if isp[j] and gcd(j,J*h)==1]
    assert set(S)<=set(good)

    def enum(i,d,c):
        yield d,c
        for k in range(i,len(good)):
            j = good[k]
            if j*d>Z:
                break
            yield from enum(k+1,j*d,c*F(2,j-2))

    V = sumq(w for _,w in enum(0,1,F(1)))
    scale = 2*prod(F(q,q-2) for q in S)/V**2

    for beta in (F(101,100),F(2)):
        terms, totals, np = [], [0,0,0,0], 0
        for p in range(X//R+1,(beta*X)//R+1):
            if not (isp[p] and p%12==7 and gcd(p,J*h*R)==1):
                continue
            np += 1
            m = p*R
            assert Z//R<7 and Z//p<7 and p*min(S)>Z
            ds = divs(S+(p,))
            assert {(d,e) for d in ds for e in ds
                    if lcm(d,e)==m and max(d,e)<=Z}=={(p,R),(R,p)}

            counts = []
            for s0,t0 in ((s,t),(t,s)):
                h0 = (t0-s0)//4
                k0 = ((B-s0)//4)*pow(p,-1,D)%D
                literal = []
                for q in Qs:
                    a = R//q
                    v0 = k0*pow(a,-1,D)%D
                    vs = [v for v in range((X-s0)//(4*p*a)+1,
                                           (2*X-s0)//(4*p*a)+1)
                          if v%D==v0 and gcd(v,q)==1 and (p*a*v-h0)%q==0]
                    literal.extend(a*v for v in vs)
                    root = crt(crt(B,J,s0,p*a),J*p*a,t0,q)
                    assert count(root,J*m)==len(vs)
                    counts.append(len(vs))

                lo,hi = (X-s0)//(4*p),(2*X-s0)//(4*p)
                dual = []
                for k in range(lo+1+(k0-lo-1)%D,hi+1,D):
                    q = R//gcd(R,k)
                    if q in Qs and (p*k-h0)%q==0:
                        dual.append(k)
                assert sorted(literal)==dual

            assert counts[0]==counts[2]==0
            totals = [a+b for a,b in zip(totals,counts)]
            terms.append(F(p,p-2)*(sum(counts)-F(4*N,m)))

        value = scale*sumq(terms)
        assert value!=0 and (value>0)==(beta<2)
        print(A,E,beta,np,totals,value*10**9//1)

