"""Here: python3 -I -B -S code/residual.py .work/residual.csv"""
from pathlib import Path
from math import isfinite,fsum,sqrt
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from variance import sizes,stat,fmt
def load(path,scale,N,K):
    data={}
    with open(path) as f:
        for row in csv.reader(f):
            k,o,b,n,m,t,h=map(int,row[:7])
            u,v,a=map(float,row[7:])
            key=b,k,o,m,t
            assert key not in data and 0<=b<N and 0<=k<K and o in (0,1)
            assert (-1<=m<=3 and (0<=t<=2 or (m>=0 and t in (-1,-2))))
            assert n==scale*sizes[o][k] and 0<=h<=(5 if t==-2 else 1)*n
            assert o or t==-1 or h==0
            assert 0<=a<=u*1.00001 and u*u<=v*h*1.00001 and a*a<=v*1.00001 and isfinite(u+v+a)
            assert (h>0)==(u>0)
            data[key]=u,v,a
    assert len(data)==N*K*2*23
    for b in range(N):
        for k in range(K):
            for o in (0,1):
                # The main terms are increasing in t. The actual C<=7
                # alternatives are increasing in the high-C frequency.
                for m in range(-1,4):
                    u,v,w=[data[b,k,o,m,t][0] for t in range(3)]
                    assert u<=v*1.00001 and v<=w*1.00001
                for t in range(-2,3):
                    u,v,w=[data[b,k,o,m,t][0] for m in (2,0,3)]
                    assert u<=v*1.00001 and v<=w*1.00001
                    if t>=0 or (t==-1 and o==0):
                        assert abs(u+w-2*v)<1e-9*v+1e-16
                assert data[b,k,o,2,-2]==(0,0,0)
    print('batches',N,'draws',N*scale*sum(sum(z[:K]) for z in sizes),'rows',len(data))
    return data
def main(path,scale=80000,N=16,K=9):
    data=load(path,scale,N,K)
    bands=range(K)
    def component(m,t,ks=bands,os=(0,1)):
        return [fsum(data[b,k,o,m,t][0] for k in ks for o in os) for b in range(N)]
    def var(m,t,rho,ks=bands):
        y=component(-1,t,ks)
        z=component(m,t,ks)
        a=component(m,-1,ks)
        return [v-2*rho*w+rho*rho*u for u,v,w in zip(y,a,z)]
    def report(*xs):return fmt([v for x in xs for v in stat(x)]) if N>1 else fmt([x[0] for x in xs])
    print('B^2 mean SE and norm')
    for t in range(3):
        y=component(-1,t)
        print(t,report(y),fmt([sqrt(fsum(y)/N)]))
    print('A^2, diag, CD collision with different D, <A,B(t)> t=0,1,2, mean SE')
    for m in range(4):
        print(m,report(component(m,-1),component(m,-1,os=(0,)),component(m,-2),
              *(component(m,t) for t in range(3))))
    print('A^2-2rho<A,B>+rho^2 B^2 mean SE, norm, largest raw summand and raw RMS/N for each part')
    for m in range(4):
        for t,rho in ((0,1),(1,1),(1,.996),(2,1),(2,.996)):
            z=var(m,t,rho)
            d=[]
            for a,c in ((m,-1),(m,t),(-1,t)):
                vals=[data[b,k,o,a,c] for b in range(N) for k in bands for o in range(2)]
                d.extend([max(f for _,_,f in vals)/N,sqrt(fsum(v for _,v,_ in vals))/N])
            print(m,t,rho,report(z),fmt([sqrt(max(0,fsum(z)/N)),*d]))
    print('m=0 t=2 rho=.996 by band, A^2 B^2 <A,B> residual^2 mean SE')
    for k in bands:
        print(k,report(component(0,-1,[k]),component(-1,2,[k]),
                   component(0,2,[k]),var(0,2,.996,[k])))
if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
