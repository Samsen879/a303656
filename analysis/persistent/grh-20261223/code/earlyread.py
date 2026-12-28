"""Here: python3 -I -B -S code/earlyread.py | cmp - code/receipts/earlyread.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import R,root,fk
from logread import data,log2
Q=(1<<156)*59049**2
Z=1<<62
def tables(a,b,group):
    tab=defaultdict(dict)
    head={}
    path=R/('early%s_%d_%d_0.txt'%('group' if group else 'square',a,b))
    for line in path.read_text().splitlines():
        terms=line.split()
        if terms[0]=='window':
            j,n,r,v,c,u=map(int,terms[1:])
            assert j not in head and n>r>c>0 and v>u>0
            head[j]=n,r,v,c,u;continue
        t,e,*X=map(int,terms)
        assert t==j and e not in tab[j] and len(X)==8
        if group:
            assert (2*e*e)<1<<(j+1) and e%2 and fk.is_prime(e)
        else:
            assert 1<=e<5*j/6
        for k in (0,4):
            v,h,l,u=X[k:k+4]
            assert (v>=h>0 and 0<l<u) or max(v,h,l,u)==min(v,h,l,u)==0
        assert X[0]>0 and all(X[k]>=X[k+4] for k in range(4))
        tab[j][e]=X
    return head,tab
def measure(j,h,C):
    n,r,v,c,u=h
    lohi=log2()
    A=[]
    for side in (0,1):
        def cost(k):
            P=0;I=0
            for t,row in C.items():
                E=F(row[4*k+2+side],Q)
                if not E:continue
                I+=E
                z=F(8,9) if t<=31 else F(1)
                P+=root((z*z*E)**4,5)[side]
            return I,root((F('1.071')*P)**5,8)[side]
        FA,ZA=cost(0)
        FC,ZC=cost(1)
        T=F(v+side*r,Z)
        TC=F(u+side*c,Z)
        assert 0<FC<=FA and 0<ZC<=ZA and TC<=T
        U=(208*T+250*ZC)/645
        UA=(208*T+250*ZA)/645
        assert 0<U<=UA
        w=(lohi[side]*j)**2
        A.append((T,TC,FA,FC,ZA,ZC,U,UA,50*w*U,50*w*UA,50*w*T))
    assert all(0<x<y for x,y in zip(*A,strict=True))
    return A
def allwindows(part):
    covered=0;subtotal=[0]*7;measures=[]
    ref={int(t[0]):int(t[6]) for t in map(str.split,(R/'firsttest0_1.txt').read_text().splitlines()[2:18])}
    print('j n rare C6 early-primes items keys C6-items C6-keys then (L Lc FA FC ZA ZC U UA score scoreA Lscore) lo/hi x1e12')
    for a,b in [(0,32)]+([] if part else [(32,256)]):
        H,T=tables(a,b,True)
        J,D=tables(a,b,False)
        K,_=data(a,b)
        assert H==J and list(J)==list(K)==list(T)==list(D)
        for j,h in H.items():
            assert h[:3]==K[j] and h[3]==ref.pop(j)
            C=T[j]
            A=[sum(x) for x in zip(*C.values())]
            assert A==[sum(x) for x in zip(*D[j].values())]
            u=[h[0],h[1],h[3],A[0],A[1],A[4],A[5]]
            subtotal=[x+y for x,y in zip(subtotal,u,strict=True)]
            lo,hi=measure(j,h,C)
            measures.append((j,lo,hi))
            print(j,*u[:3],len(C),*u[3:],*(v for x,y in zip(lo,hi) for v in (int(x*10**12),ceil(y*10**12))))
            covered+=1
    print('totals',*subtotal)
    for k in (6,8,9,10):
        upper,j=max((v[k],j) for j,u,v in measures)
        print('max',k,j,ceil(upper*10**12))
    if not part:assert not ref and subtotal[:2]==[10575634156,10319240]
    print('PASS',covered)
if __name__=='__main__':allwindows('part' in sys.argv)
