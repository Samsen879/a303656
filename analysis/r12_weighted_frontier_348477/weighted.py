"""Increment after R12 replay using anchor.py, base.tsv and catalogue.tsv."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import os
import subprocess
import tempfile

from anchor import A, Q, HARD, T, up, read_base, ledger, domains, union_beta, exact, check_domains

OLD = {5,7,11,13,17,23,29,43,67,73,79,97,131}
SIX = {9091,8731,7879,6791,6263,6163}
P = 14313820977786159949514260155877218653109836317364232438000000
N = P//9
SELECTED = {
    53,89,101,659,743,827,947,971,1163,1223,1259,1423,1559,1607,1787,
    1847,2243,2371,2687,2699,3083,3187,3299,3359,3539,3739,3943,4243,
    4423,4451,4463,4483,4583,5051,5147,5479,5519,5531,6143,6163,6263,
    6791,7879,8731,9091,
}

def unit(a):
    return up(a.numerator*T, a.denominator)

def odd(a):
    return a//(a&-a)

def columns():
    content = Path("catalogue.tsv").read_bytes()
    assert sha256(content).hexdigest() == "f63298bf4d170fb0d831f52ef9643eef1bed5635aaa2566f810fd2067d46b6fc"
    G = {}
    for x in content.splitlines():
        p,m,a,b,q,e = map(int,x.split())
        if q<=101 and p<q*q and p not in OLD:
            G[p] = m,a,b
    assert len(G)==80 and {p for p in G if G[p][0]!=p}=={37,41,53,61,89,101}
    assert all(P%a==N%b==0 for m,a,b in G.values())
    return G

def base():
    assert sha256(Path("base.tsv").read_bytes()).hexdigest() == (
        "76513661c9dcd24a2665b0aa2130ed9597fd7d8cb2e44e04656d3c84ab6fd668")
    R={p:(a,b) for p,(a,b) in read_base().items()
       if not any(a%q==0 or b%q==0 for q in (103,107,109,113))}
    assert len(R)==7989 and check_domains()==1064
    assert all(4 not in E for d in (0,9) for E,_ in domains(1,d))
    X,Y=(lcm(*(r[i] for r in R.values())) for i in (0,1))
    assert X==odd(P) and Y==odd(N)
    assert X%1015==Y%203==0
    return R,X,Y

def sign_counts():
    X=[pow(81,i,841) for i in range(203)]
    Y=[pow(5,18*i,841) for i in range(203)]
    assert len(set(X))==len(set(Y))==203 and set(X)==set(Y)
    H={pow(81,i,25) for i in range(5)}
    assert len(H)==5 and not H&{(-x)%25 for x in H}
    assert pow(9,203,841)==840 and pow(9,5,25)==24
    S={}
    for c,d in product(range(2),range(18)):
        v=[pow(5,d,841)*y%841 for y in Y]
        S[c,d]=max(max(Counter((eps*pow(3,c,841)*x+y)%841
                               for x in X for y in v).values()) for eps in (-1,1))
    assert set(S[1,d] for d in range(18))=={87}
    assert max(S[0,d] for d in range(18))==203
    return S

def histograms(G):
    source=Path(__file__).with_name("split.cpp").resolve()
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/"split"
        subprocess.run([os.getenv("CXX","c++"),"-O3","-std=c++17",str(source),"-o",str(exe)],check=True)
        inp=''.join(f"{p} {a} {b}\n" for p,(m,a,b) in G.items() if m!=p)
        rows=subprocess.run([str(exe)],input=inp,text=True,check=True,capture_output=True).stdout
    V={}
    for line in rows.splitlines():
        p,c,d,g,*s=map(int,line.split())
        m,a,b=G[p]
        assert g==gcd(odd(a),9) and len(s)==g*m
        V[p,c,d]=tuple(tuple(s[i*m:(i+1)*m]) for i in range(g))
    assert len(V)==6*36
    # Independent literal parity-pair check at the real split gap 53.
    p=53;m,a,b=G[p];A0,B0=odd(a),odd(b)
    U=[tuple(pow(9,2*x+A0*j,m) for j in range(2)) for x in range(A0)]
    Z=[tuple(pow(5,18*(2*y+B0*j),m) for j in range(2)) for y in range(B0)]
    C=Counter()
    for u,v in product(U,Z):
        C.update({(x+y)%m for x,y in product(u,v)})
    assert tuple(C[r] for r in range(m))==V[53,0,0][0]
    return V

def make_states():
    R,X,Y=base()
    G=columns()
    assert all(X%odd(a)==Y%odd(b)==0 for m,a,b in G.values())
    signs=sign_counts()
    spl=histograms(G)
    out=[]
    for c,d in product(range(2),range(18)):
        fixed=c==1 and d in HARD
        Ecut=[(E,12000) for E,cut in domains(c,d)] if fixed else [(None,12000)]
        B=ledger(R,c,d,Ecut)
        alphas={}
        for p,(m,a,b) in G.items():
            A0,B0=odd(a),odd(b)
            g=gcd(A0,9)
            if m==p:
                if not fixed:g=1
                Ws=[[sum(x%g==r for x in E) for r in range(g)] if E else [1]
                    for E,cut in Ecut]
                K=exact(p,a,b,c,d,g,Ws)
            else:
                V=spl[p,c,d]
                Ws=[[sum(x%g==r for x in E) for r in range(g)] if E else [1]*g
                    for E,cut in Ecut]
                K=[max(sum(w*h for w,h in zip(W,v)) for v in zip(*V)) for W in Ws]
            alphas[p]=[F(k, sum(W)*(A0//g)*B0) for k,W in zip(K,Ws)]
        for i,(E,cut,loss,_,_) in enumerate(B):
            groups=A if E is None else ((163,),)+A[1:]
            beta=[union_beta(R,g,c,d,E) for g in groups]
            sign=F(signs[c,d],5*203**2)*prod(beta[j] for j in (0,2,3))
            weights={}
            for p,(m,a,b) in G.items():
                weights[p]=unit(alphas[p][i]*prod(v for q,v in zip(Q,beta) if lcm(odd(a),odd(b))%q))
            out.append((c,d,E,T-loss-unit(sign),weights))
    assert len(out)==180
    return out

def controls():
    def bags(p,c,d,q):
        X=[pow(3,c+2*x,p) for x in range(q)]
        Y=[pow(5,d+18*y,p) for y in range(q)]
        D=defaultdict(int)
        for i,x in enumerate(X):
            for j,y in enumerate(Y):D[(x+y)%p]|=1<<(i*q+j)
        return D
    for c,d,a,b,w in ((0,0,42,21,63),(1,3,83,83,165)):
        A,B=(bags(p,c,d,83) for p in (167,499))
        assert max(x.bit_count() for x in A.values())==a
        assert max(x.bit_count() for x in B.values())==b
        assert max((x|y).bit_count() for x in A.values() for y in B.values())==w
        if c==0:assert (A[166]&B[498]).bit_count()==0
        else:assert (A[0]&B[0]).bit_count()==1
    m=61**2
    X=[pow(9,x,m) for x in range(305)]
    Y=[pow(5,18*y,m) for y in range(305)]
    E=[(i,j) for i,x in enumerate(X) for j,y in enumerate(Y) if (x+y)%m==2]
    assert len(E)==61 and all(i%5==0 for i,j in E)
    a=F(1,1525); b=F(1,1015); joint=a/F(203)
    assert joint==5*a*b==F(1,309575)

def main():
    D=make_states()
    M=lambda row,S: row[3]-sum(row[4][p] for p in S)
    S=SELECTED
    assert SIX<=S and len(S)==45
    worst=min((M(row,S),*row[:3]) for row in D)
    assert worst==(1018408580,1,6,(1,2,7,8))
    assert min(F(M(row,S),T)*F(len(row[2]),9) if row[2] else F(M(row,S),T)
               for row in D)==F(50920429,112500000000)
    tail=columns().keys()-S
    assert len(tail)==35 and max(tail)==3319
    A=next(x for x in D if x[:3]==(1,6,(1,2,7,8)))
    B=next(x for x in D if x[:3]==(1,6,(0,1,4,6)))
    U=sorted((v,p) for p,v in A[4].items() if p not in SIX)
    forced=SIX|{p for v,p in U[:40]}
    assert M(A,forced)-1==50360804 and U[40][0]-U[39][0]==141473200
    assert M(B,forced)==-125683339
    controls()
    print("PASS: 45 added, 35 remain; minimum branch margin",worst)
    print("46 impossible for this fixed additive ledger, keeping six")
if __name__=="__main__":main()
