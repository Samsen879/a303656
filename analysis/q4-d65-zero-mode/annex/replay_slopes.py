#!/usr/bin/env python3
"""Exact replay for the variable-slope annex. Standard library only."""
from fractions import Fraction as F
from itertools import count
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).resolve().parents[1] / "replay.py"))
G, L, root, gate = (base[k] for k in ("G", "L", "root", "gate"))


def dual7(a, b, c):
    keep = a*L//7

    def lift(old, new):
        return (old + keep*((new-old)*pow(keep,-1,7) % 7)) % (a*L)

    B = lift(b,5*pow(b,-1,7))
    return B,lift(c,-4*pow(B,-1,7))


def replay(n, m, U, N, p, P, J, phase, rv, g):
    from functools import lru_cache
    Hmod = 49*G
    res49 = (7-m)*pow(U[1],-1,49) % 49
    residue = rv+G*((res49-rv)*pow(G,-1,49)%49)
    first = -(n*U[0]+m*U[1])*pow(N,-1,P)%P
    lo = J**20//(10**8*p*U[0])
    lam = lo+(first+P*((residue-first)%Hmod)-lo)%(P*Hmod)

    def rows(j):
        z = lam+j*P*Hmod
        x,y = n+z*U[0],m+z*U[1]
        q = P*(x*x+y*y)
        out = []
        for s in (1,-1):
            a,b = p*x-s*y,p*y+s*x
            u,v = U[0]-s*p*N*x,U[1]-s*p*N*y
            assert (p*u-s*v)%P == (p*v+s*u)%P == 0
            c,e = 4*(p*u-s*v)//P,4*(p*v+s*u)//P
            z0 = 9*q+(c*c+e*e)//4-12
            assert a*e-b*c==4 and gate(a,b,c,phase) and gcd(a,L)==g
            assert a%49==(-s*7)%49 and b%7==s%7
            assert (3*a-e//2)**2+(3*b+c//2)**2==z0
            assert (3*a+e//2)**2+(3*b-c//2)**2==z0+24
            out.append((a,b,c,e,z0))
        return q,out

    data = {j:rows(j) for j in (-10**31,0,10**31)}
    q0,center = data[0]
    m0,m1 = center[0][-1],center[1][-1]
    x = root(24*q0,3)
    X,H = x**3,x*x
    assert 0<m1-m0<H and 13**2000 <= X < 17**2000
    X19 = X**19
    T = root(X19,20)
    guard = L*root(X,6)
    scale = 1 << (4*X.bit_length())

    @lru_cache(None)
    def depth(q,Y):
        dep = Y-9*q+12-F(4,q)
        assert dep>0 and 2**20*X19<(100*dep)**20<6**20*X19
        rad = 4*dep/q
        s = isqrt(rad.numerator*scale*scale//rad.denominator)
        return dep,F(s,scale),F(s+1,scale)

    @lru_cache(None)
    def slopes(a,b,Y):
        q = a*a+b*b
        dep,lo,hi = depth(q,Y)
        numerator = 4*a*b*((9-F(4,q*q))/q+dep/(q*q))
        return numerator/hi,numerator/lo,abs(F(4,q)-F(8*b*b,q*q))

    a = center[0][0]
    mid = q0-2*T//10**5
    d0 = slopes(a,isqrt(mid-a*a),F(m0))[0].__floor__()
    D = d0+(5-d0)%70
    Dplus,Dminus = (D,D+70),(D-10,D+60)
    choices = Dplus+Dminus+(D+10,D)
    assert (D%70,(D-10)%70)==(5,65)

    def pick(mod,res,want7):
        K0 = root(X,5)
        for k in count(3*L*K0//(4*mod)):
            h = mod*k+res
            if (h%7==0)==want7 and all(
                    (max(choices)*gcd(a,h))**20<X
                    for _,rows_j in data.values() for a,*_ in rows_j):
                assert L**5*X<(2*h)**5<(2*L)**5*X and h%32==0
                return h

    M = g*L
    hs = (pick(L,0,False),pick(M,M//5,False),pick(M,M//5,True))
    assert hs[1]%L and hs[2]%L
    delta = F(8*p*N,P)
    qL,qR = q0-3*T//10**5,q0-T//10**5

    for j,(q,rows_j) in data.items():
        assert X<32*q<=2*X and qR<q
        dots = [a*c+b*e for a,b,c,e,_ in rows_j]
        assert F(dots[1]-dots[0],q)==delta
        histograms = []
        for i,(a,b,c,e,z) in enumerate(rows_j):
            B,C = dual7(a,b,c)
            E = (4+B*C)//a
            assert (B-b)%a and gate(a,B,C,phase) and (E-e)%L==0
            assert dual7(a,B,C)==(b%(a*L),c%(a*L))
            directions = tuple(-s for s in Dplus) if i==0 else Dminus
            for A in directions:
                assert (C+A*B-c-A*b)%(a*L)==0
                assert all(gate(a,b+a*t*L//32,c+a*t*L//8,phase)
                           for t in range(32))
            wrong = directions[0]+(-10 if i==0 else 10)
            mismatch = C+wrong*B-c-wrong*b
            assert hs[1]*mismatch%(a*L)!=0 and hs[2]*mismatch%(a*L)==0

            # Exact residue histogram of the lower lift, at the character of
            # the non-L test h=M/5 (mod M). No large numbers are needed here.
            aL,bL0,cL,eL = (v%L for v in (a,b,c,e))
            hist = [0]*5
            for t in range(G):
                C0,E0 = cL+4*t*aL,eL+4*t*bL0
                z0 = 9*(q%G)+(C0*C0+E0*E0)//4-12
                if z0%216==phase and z0*(z0+24)%65==0:
                    hist[t%5] += 1
            assert sum(hist)>0 and len(set(hist))>1
            histograms.append(hist)

            left,right = isqrt(qL-a*a),isqrt(qR-a*a)
            assert X<32*(a*a+left*left)<32*(a*a+right*right)<32*q
            ends = ((m0-H,(1,0)),(m1-H,(0,1)),(m0,(-1,0)),(m1,(0,-1)),
                    (F(m0)-F(1,3),(0,0)))
            for Z,atoms in ends:
                assert X<=3*Z and Z+H<=X
                assert tuple(int(z0==Z+H)-int(z0==Z) for *_,z0 in rows_j)==(
                    atoms if j==0 else (0,0))
                _,lo0,hi0 = depth(q,F(Z))
                _,lo1,hi1 = depth(q,F(Z+H))
                assert lo1>hi0
                err = max(abs(lo0+lo1-delta),abs(hi0+hi1-delta))
                assert 100*max(hs)*(hi1-lo0)/L<1 and 100*max(hs)*err/L<1
                for Y in (F(Z),F(Z+H)):
                    _,high,gl = slopes(a,left,Y)
                    low,_,gr = slopes(a,right,Y)
                    assert min(hs)*(min(choices)-high-gl)>guard
                    assert min(hs)*(low-max(choices)-gr)>guard
        assert histograms[0]==histograms[1]
    print(f"phase {phase}: variable slopes, mod-7 mismatch, coherent packet, hard q and literal ends passed")


if __name__ == "__main__":
    n,m = 1,0
    for _ in range(107):
        n,m = 2*n+3*m,n+2*m
    U = 3*n+3*m,n+3*m
    N = sum(v*v for v in U)
    modulus = 49*G
    J = modulus*((10**60+modulus-1)//modulus)
    p = J*N
    P = p*p+1
    assert U[1]%7==1 and gcd(G,49)==1
    for phase,rv,g in ((73,57,2),(181,3,4)):
        replay(n,m,U,N,p,P,J,phase,rv,g)

