"""Here: bash code/paired_grid.sh"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil,factorial
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import fk,ehi
from dyadic_check import div

def read(name):
    f=open(name)
    head=list(map(int,next(f).split()[1:]));Q,u,L,ct,S,A0=head
    assert next(f).strip()=='left,right,bound'
    n=L+1
    def get(offset):
        r=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1):
                a,b,v=map(int,next(f).split(','))
                assert a==i+offset and b==j
                r[i][j]=r[j][i]=v
        for row in r:assert all(x>=y for x,y in zip(row,row[1:]))
        return r
    a=get(0);b=get(n);assert b[0][0]==A0 and not f.read()
    f.close()
    return head,a,b

def verify():
    h,tot,low=read(".work/paired_toy.csv")
    Q,u,L,ct,S,A0=h
    assert h[:5]==[1024,3,11,171,1<<40]
    n=L*u+1
    def zeros(n):return [[0]*n for _ in range(n)]
    r=zeros(n);r[0][0]=S;t=zeros(L+1)
    for p in fk.primes_upto(Q)[1:]:
        b=(p**u).bit_length()
        def geom(a,m,l):
            h=zeros(n)
            for i in range(n):
                for j in range(n):
                    x=max(0,i-b*m);y=max(0,j-b*l)
                    h[i][j]=div(a[x][y],p-1) if (x==i and y==j) else div(a[x][y]+h[x][y],p)
            return h
        l=geom(r,1,0);w=geom(r,0,1);h=geom(w,1,0)
        for i in range(L+1):
            for j in range(i+1):
                t[i][j]+=(4 if p<=31 else 3)*h[i*u][j*u]
        m=geom([[r[i][j]+l[i][j]+w[i][j] for j in range(n)] for i in range(n)],1,1)
        for i in range(n):
            for j in range(n):
                x=m[i][j]+l[i][j]+w[i][j]
                r[i][j]+=div(4*x,3) if p<=31 else 2*x
    for i in range(L+1):
        for j in range(i+1):
            assert t[i][j]==tot[i][j] and r[i*u][j*u]==low[i][j]
    print("small paired DP",ct,"primes checked")

def bounds(steps=None):
    h,tot,m=read("code/receipts/paired_grid.csv")
    Q,u,L,ct,S0,_=h
    assert h[:5]==[262144,16,52,22999,1<<40]
    S=2**96;n=L+1
    tot=[[div(x*S,3*S0) for x in row] for row in tot]
    m=[[x*(S//S0) for x in row] for row in m]
    amax=F(1,8)
    assert 2*(1+F('1.62')/16)/18<amax
    assert 5*F(Q,Q-1)+2*F(Q,(Q-1)**2)<6
    assert ehi(amax*(3+F(6,Q)))*6<16
    assert 3*ehi(3*amax)<5
    for k in range(18,L):
        b=k+1;R=1<<k
        hi=(1000,841,708,595)[k%4]
        assert hi**4*2**(k%4)>=1000**4
        frac=F(hi,1000*2**(k//4))
        a=(1+F('1.62')*frac)*2/k
        assert a<amax
        f=[ceil(S*a**i/factorial(i)) for i in range(9)]
        rem=ceil(m[0][0]*(16*a/R+5*a**9/factorial(9)))
        # Three positive exponential operators.
        for dx,dy in ((1,0),(0,1),(1,1)):
            m=[[div(sum(f[l]*m[max(0,i-b*dx*l)][max(0,j-b*dy*l)] for l in range(9)),S)
                 for j in range(n)] for i in range(n)]
        m=[[x+rem for x in row] for row in m]
        y=ceil(m[0][0]*(F(R,R-1)**2-1))
        t=ceil(S*(F('.722')+F('1.53')*frac)/(k*R))
        if steps is not None:
            steps[k]=F(div(t*(m[max(0,37-b)][max(0,37-b)]+y),S),S)
        for i in range(n):
            for j in range(n):
                tot[i][j]+=div(t*(m[max(0,i-b)][max(0,j-b)]+y),S)
    # As in DYADIC, after k=L-1.
    assert F(L,L-1)**7/(1-F(1,2)*F(L+1,L)**7)<4
    assert (F('.722')+F('1.53')/16)*F(2**16,2**16-1)**2<1
    tail=div(4*m[0][0],L*2**L)
    if steps is not None:steps[L]=F(tail,S)
    assert all(row[j]==tot[j][i] for i,row in enumerate(tot) for j in range(n))
    assert all(all(x>=y for x,y in zip(row,row[1:])) for row in tot)
    return [[F(x+tail,S) for x in row] for row in tot]

if __name__=='__main__':
    verify()
    b=bounds()
    for i,j,t in ((30,30,975917),(31,31,923837),(34,34,781729),(37,37,659338),
                  (40,40,554647),(48,48,346670),(52,52,273301),(37,52,377223)):
        assert b[i][j]<F(t,10**6)
    assert b[37][37]/256<F('0.00257554')
    for j in (0,18,23,26,30,31,32,34,36,37,38,40,42,44,46,48,50,52):
        print(j,float(b[j][j]),'x37',float(b[j][37]))
