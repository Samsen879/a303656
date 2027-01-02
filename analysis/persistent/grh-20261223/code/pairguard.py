"""Here: python3 -I -B -S code/pairguard.py 6 24 4 2"""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from math import prod,ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lineguard import Q,small,root,data,sqrt_hi
from linegrid import pw
@lru_cache(1)
def constants():
    lines=(root/'lineguard.txt').read_text().splitlines()
    assert lines[0].split()==['level','17','28','32',str(Q),'12244']
    delta=int(lines[1].split()[4])
    mean={};sieve=[]
    for l in lines[2:]:
        r=l.split()
        if r[0]=='mean':
            m,i=map(int,r[1:3])
            for j,v in enumerate(r[3:],4):
                mean[m,j,i]=F(int(v),Q)
        else:
            assert r[0]=='sieve' and int(r[1])==5+len(sieve)
            sieve.append(tuple(F(int(x),Q) for x in r[2:]))
    assert len(sieve)==24 and len(mean)==7*(64*3+1)
    return F(delta,Q),mean,sieve
def slope(m):
    C=F(1)
    for i,p in enumerate(small):
        if m>>i&1:continue
        if p<=5:
            C*=p-1
            continue
        n=p-1
        C*=min(n,max(1,4*F(n-1,n),(F(7,3)-F(4,n))**2*F(n,n-2)))
    return sqrt_hi(C)
def average(a,l,b,delta,x,y,p,q):
    # Weighted summation of the pair main term. q>=p are lower bounds for G_2,G_1.
    assert q>=p>0
    cap=F(1,2**(y-1))
    return ((b+(2*a*x+l*delta)/3)/q+cap*(l*(1/p-1/q)+x/(3*p)))
def row(m,j,y,bits,bank):
    a,l,b,rho=bank[m,y,j]
    delta,mean,table=constants()
    x=mean[m,y,j]
    H=slope(m)
    assert H<=sqrt_hi(rho)+F(1,10**8)
    upper=H*sqrt_hi(b)
    steps=[(a*a,F(0)),(b,upper)]
    for g1,g2,P,R in table[:bits-4]:
        A=average(a,l,b,delta,x,y,g1,g2)
        C=average(F(1),F(1),F(1),delta,mean[64,y,0],y,g1,g2)
        E=min(P**2*upper,P*R*H*sqrt_hi(A*C))
        steps.append((A,E))
    return steps
def counted(m,y,bits,r,unit,T,bank):
    # Round both components up to a shared grid before taking a minimum.
    use=range(3) if r==4 else (r,)
    scale=10**25
    t=[ceil(pw(-k,unit)*scale) for k in range(T+1)]
    out=[]
    for j in use:
        s=[(ceil(a*scale**2),ceil(b*scale)) for a,b in row(m,j,y,bits,bank)]
        out.append([min(a+b*w for a,b in s) for w in t])
    u=[F(max(x),scale**2) for x in zip(*out)]
    assert all(a>=b>0 for a,b in zip(u,u[1:]))
    return u
def guarded(y,bits,r=4,unit=2,match=False):
    assert 4<=y<=10 and 10<=bits<=28 and r in (0,1,2,4) and unit in (1,2)
    T=(2*bits+10)*unit
    bank=data(True,match)
    return T,[(1,counted(m,y,bits,r,unit,T,bank)) for m in range(64)]
if __name__=='__main__':
    T,A=guarded(*map(int,sys.argv[1:]))
    for m in (0,1,3,7,15,31,63):
        v=A[m][1]
        print('mask',m,'slope x1e8',ceil(slope(m)*10**8),'values',*(ceil(v[i]*10**9) for i in range(0,T+1,10)))
