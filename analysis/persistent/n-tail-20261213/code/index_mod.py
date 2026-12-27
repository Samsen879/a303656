#!/usr/bin/env python3
"""Here: python3 -I -B -S code/index_mod.py"""
from fractions import Fraction as F
from itertools import combinations
from math import comb,prod
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from syzygy import power,multiply,cleared
from energy import fk

def CRT(P,a):
    M=prod(P)
    v=sum(x*(M//p)*pow(M//p,-1,p) for x,p in zip(a,P))%M
    assert all((v-x)%p==0 for x,p in zip(a,P))
    return v if v<=M//2 else v-M

def run(P,m,Y,J,st):
    S=[Y**j for j in J];D=max((p-1)//m for p in P)
    assert len(S)==3 and all((p-1)%m==0 for p in P)
    G=[]
    for p in P:
        H=(p-1)//m
        G.append([[comb(H,i)*(-s)**i%p for i in range(D+1)] for s in S])
    C=[[CRT(P,[g[j][i]-g[2][i] for g in G]) for i in range(D+1)] for j in (1,0)]
    C[1]=[-v for v in C[1]]
    C.append([-x-y for x,y in zip(*C)])
    assert any(any(row) for row in C)
    assert all(sum(col)==0 for col in zip(*C))
    def Q(t):
        a=[sum(x*t**i for i,x in enumerate(c)) for c in C]
        return m*sum(x*s*prod(1-v*t for v in S if v!=s) for x,s in zip(a,S))
    assert any(Q(t) for t in range(2,D+6))
    for p,Gp in zip(P,G):
        assert all(sum(col)%p==0 for col in zip(*(multiply(c,g,2*D) for c,g in zip(C,Gp))))
        st['identities']+=1
        for t in range(1,p):
            V={pow(1-s*t,(p-1)//m,p) for s in S}
            if len(V)==1 and 0 not in V:
                assert Q(t)%p==0
                st['roots']+=1
                if any(Q(x)%p for x in range(2,D+6)):st['nonzero']+=1

def constants():
    assert F('.000002')/F('.003')<F('.00069')
    assert F('.075')*(F('.68')+F('.0007'))<F('.0511')
    assert F('.075')*F('.0007')<F('.0001')
    for u in (F('.98'),F('1.00001')):
        N=(1+F('.0008')+u)/3
        B=N+F('.0002')
        assert N<F('.68')
        assert F(".225")*F(".6807")<F(".1532")
        assert 2*N+F(".0004") < u+F(".499999")-F(".1533")-F(".005")
        assert N+F(".0003")+F(".5000021") < u+F(".499999")-F(".1533")-F(".005")
        assert F('.5000021')+B+F('.0512')<u+F('.499999')
        assert 2*B+2*F('.0513')+F('.0512')<u+F('.499999')-F('.004')
    assert F('.070')+F(1,400)+F('.0001')-F('.075')<F('-.001')
    assert F(".225")*F(".0007")<F(".0002")
    assert F(".220")+F(1,400)+F(".0001")-F(".225")<F("-.001")
    assert F('.98')+F('.0007')+F('.00000003')<F('.981')
if __name__=='__main__':
    assert __debug__
    constants()
    s=Counter()
    for m in (2,3,5,6):
        P=[p for p in fk.inert_primes(17,107) if (p-1)%m==0]
        for Y in (9,25):
            for J in combinations(range(6),3):run(P,m,Y,J,s)
    print(s)
