"""Here after bash code/topcrt.sh 15 test: python3 -I -B -S code/topverify.py"""
from fractions import Fraction as F
from itertools import groupby
from pathlib import Path
from math import ceil,isqrt,gcd
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from topprice import radii
from risecheck import fk
R,u=15,16
N=68*u
Q=1<<44
G=1<<32
K=1<<60
S=1<<150
def up(n,d):return (n+d-1)//d
def space():return [[0]*R for i in range(N+1)]
def step(p):return (p**u).bit_length()
def init():
    W=space();T=space()
    W[0][1]=Q
    T[0]=[int(gcd(2*j+1,R)==1)*Q for j in range(R)]
    for p in (3,5,7):
        b=step(p)
        v=[p*i%R for i in range(R)]
        k=isqrt(G*G//p)+1
        x=up(k*max(T[0]),G*p-k)
        H=space()
        H[0]=[x]*R
        for i in [0]*52+list(range(1,N+1)):
            j=max(0,i-b)
            H[i]=[up(k*(T[j][a]+H[j][a]),G*p) for a in v]
        T=[[z+(x if p!=7 and i%p==0 else up(4*x,3))
            for i,(z,x) in enumerate(zip(t,h))] for t,h in zip(T,H)]
        A=space()
        for i in range(N):
            A[i]=[up(x,p) for x in A[i]]
            for a,t in enumerate(v):A[min(i+b,N)][t]+=A[i][a]+W[i][a]
        w=[up(sum(map(sum,W)),p-1)]*R
        for j in range(52):
            y=A[N].copy()
            for a,t in enumerate(v):y[t]+=w[a]+W[N][a]
            w=[up(x,p) for x in y]
        A[N]=w
        h=F(4,3*p)
        coeff=ceil(F(4*G,3)*(1-h*F(k-1,G))**2/(1-h))
        prev=[a[:] for a in W]
        for i in range(N+1):
            for a,t in enumerate(v):
                W[min(i+b,N)][t]+=up(coeff*(prev[i][a]+A[i][a]),G*p)
    return W,T
def paint(W,T,ps,b,save_only=False):
    w,t,v=([0]*R for i in range(3))
    for p in ps:
        w[p%R]+=up(2*K,p-2)
        t[p%R]+=up(2*K*2**16,p*isqrt(p*G))
        v[p%R]+=up(K,p*p)
    assert max(map(sum,[w,t,v]))<K//16
    def mul(x,y,direction,shift=60):
        z=[0]*R
        for a,h in enumerate(x):
            for l,k in enumerate(y):
                if h*k==0:continue
                if direction==1:z[(a*l)%R]+=h*k
                else:z[(a*pow(l,-1,R))%R]+=h*k
        return [up(e,1<<shift) for e in z]
    def add(x,y):return [a+b for a,b in zip(x,y)]
    def last(x,y,d):
        z=[up(max(x)*K,K-sum(y))]*R
        for i in range(16):z=add(x,mul(z,y,d))
        return z
    for i in range(N):
        k=min(i+b,N)
        W[k]=add(W[k],mul(W[i],w,1))
    W[N]=last(W[N],w,1)
    T[0]=last(T[0],t,-1)
    for i in range(1,N+1):
        T[i]=add(T[i],mul(T[max(0,i-b)],t,-1))
    if save_only:return v
    Y=[mul([up(x*x,Q) for x in z],v,-1,44) for z in T]
    points=[]
    for r in radii:
        m=b+((2*r*r*10**12)**16//84**32).bit_length()-1
        cost=0
        for i,x in enumerate(W):
            cost+=sum(a*z for a,z in zip(x,Y[max(0,m-i)]))
        points.append(up(S*cost,K*Q))
    return points
def check():
    reader=iter(csv.reader(open('.work/topcrt_15_test.csv')))
    W,T=init()
    for idx,(b,ps) in enumerate(groupby([p for p in fk.primes_upto(521) if p>251],step)):
        if idx>=2:break
        row=next(reader)
        assert row[0]=='band' and list(map(int,row[1:]))==[4,b,*paint(W,T,list(ps),b)]
    ct=0
    for i in range(N+1):
        for a in range(R):
            row=next(reader)
            assert row[0]=='check' and list(map(int,row[1:]))==[i,a,W[i][a],T[i][a]]
            ct+=2
    assert next(reader,None) is None
    print('total prices, exact integer cells',2*len(radii),ct,'PASS')
if __name__=='__main__':check()
