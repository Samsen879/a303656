from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def crt(a, m, b, n):
    return a + m * ((b-a) * pow(m, -1, n) % n)

def verify(phase, rows, M, mm, h, X, N):
    L = 864*65
    D = M//L
    m = mm[0]
    v = [b-a for a,b in zip(m, mm[1])]
    det = v[1]*m[0] - v[0]*m[1]

    def nu(p, i):
        a = pow(M//p**2*mm[1][i], -1, p*p)
        b = pow(M//p**2*m[i], -1, p*p)
        assert (a-b) % p == 0
        return ((a-b) % (p*p))//p

    twist = sum(F(2*(nu(p,0)-nu(p,1)), p) for p in (7,11)) % 1
    assert twist == F(53,77)
    for i,(a,b,c,_,_) in enumerate(rows(0)[1]):
        r0 = round(F(-m[i], v[i]))
        for r in range(r0-1, r0+2):
            t = m[i]+r*v[i]
            assert gcd(t,M*v[i]) == 1
            assert 100*77**3*216*65*abs(t) > abs(v[i])
        x = m[i]//3
        while gcd(x,M*m[i]*v[i]) > 1:
            x += 1
        rejected = 0
        for b5 in range(5):
            for c5 in range(5):
                B0,C0 = b+b5*M//5,c+c5*M//5
                B = crt(B0,M,x,m[i])
                C = crt(C0,M,-4*pow(x,-1,m[i]),m[i])
                E,rem = divmod(4+B*C,a)
                assert rem == C%4 == E%4 == 0
                assert E%L == ((4+B0*C0)//D)*pow(m[i],-1,L)%L
                Y = 9*(a*a+B*B)+(C*C+E*E)//4-12
                assert Y%216 == phase
                if b5 == c5 == 0:
                    assert Y*(Y+24)%65 == 0
                rejected += Y*(Y+24)%65 != 0
        assert rejected

    cases = (((17,19,23),(53,17,19)) if phase == 73
             else ((23,19,31),(53,19,23)))
    for active,(p,r,s) in zip((True,False),cases):
        assert gcd(p*r*s,M*h*v[0]*v[1]*det) == 1
        u = []
        for a,l in zip(m,(r,s)):
            t = l*l
            while 2*p*p*t*l*l <= a:
                t *= l*l
            assert t**5 > X and 2*p*p*t <= a < 2*l*l*p*p*t
            u.append(t)
        x,y = u
        Q = p*p*x*y
        k = crt(0,p,-4*h*pow(M,-1,r)*v[0]*y,r)
        k = crt(k,p*r,4*h*pow(M,-1,s)*v[1]*x,s)
        step = p*r*s
        k += step*((Q*(F(1,N)-twist)-k)//step)
        assert F(k,Q)+twist <= F(1,N) < F(k+step,Q)+twist
        for w in (k,k+step):
            P = p*p
            hist = Counter((
                4*h*pow(M*x*(m[0]+v[0]*j),-1,P)
                -4*h*pow(M*y*(m[1]+v[1]*j),-1,P)
                -w*pow(x*y,-1,P)*j) % P for j in range(P)
                if gcd(p,(m[0]+v[0]*j)*(m[1]+v[1]*j)) == 1)
            nonzero = any(len({hist[t+p*a] for a in range(p)}) > 1
                          for t in range(p))
            assert w%p == 0 and gcd(w,r*s) == 1 and nonzero == active
    print(phase, twist, cases, "passed")

p = Path(__file__).with_name("q-reciprocity-prefix.py").resolve()
src = p.read_text()
marker = "    print(phase,'nonzero mod-77"
assert src.count(marker) == 1
hook = "    verify(phase,rows,M,mm,h,X,root(X,40))\n"
exec(compile(src.replace(marker,hook+marker),str(p),"exec"),
     {"__name__":"__main__","__file__":str(p),"verify":verify})
