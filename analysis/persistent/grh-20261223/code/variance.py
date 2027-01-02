"""Here: python3 -I -B -S code/variance.py .work/variance.csv"""
import sys,csv
from collections import defaultdict
from statistics import mean,stdev
from math import isfinite,fsum,sqrt
N=16
sizes=[[1,4,5,7,3,1,1,1,1],[1,4,7,25,33,20,9,4,2]]
def load(path):
    data={}
    with open(path) as f:
        for row in csv.reader(f):
            b,k,o,n,t,j,h=map(int,row[:7])
            u,v,a=map(float,row[7:])
            key=b,t,k,o,j
            assert key not in data and 0<=b<N and 0<=t<5 and 0<=k<9 and 0<=o<2 and 0<=j<3
            assert n==50000*sizes[o][k] and 0<=h<=n
            assert (o or j==2 or h==0)
            assert 0<=a<=u*1.00001 and u*u<=v*h*1.00001 and a*a<=v*1.00001 and isfinite(u+v+a)
            data[key]=u,v,a
    assert len(data)==N*5*9*2*3
    for b in range(N):
        for k in range(9):
            for o in (0,1):
                assert len({data[b,t,k,o,0] for t in range(5)})==1
                for j in (1,2):
                    cost=[data[b,t,k,o,j][0] for t in range(5)]
                    assert max(cost[0],cost[3])<=cost[2]*1.00001 and cost[2]<=cost[4]*1.00001
    print("batches",N,"draws",N*50000*sum(map(sum,sizes)))
    return data
def stat(x):return (mean(x),stdev(x)/sqrt(len(x)))
def fmt(x):return ' '.join('%.11f'%a for a in x)
def main(path):
    data=load(path)
    def component(t,j,ks=range(9),os=(0,1)):
        return [fsum(data[b,t,k,o,j][0] for k in ks for o in os) for b in range(N)]
    def var(t,rho,ks=range(9)):
        r,l,g=[component(t,j,ks) for j in range(3)]
        return [c-2*rho*b+rho*rho*a for a,b,c in zip(r,l,g)]
    print("R, L, G, Gdiag and G-2L/16+R/256: mean SE")
    for t in range(5):
        a,b,c=[component(t,j) for j in range(3)]
        print(t,fmt([v for x in (a,b,c,component(t,2,os=(0,)),var(t,1/16)) for v in stat(x)]))
    print("G-2L/r+R/r^2: mean SE by model")
    for denom in (10,12,14,16,18,20,24,32):
        print(denom,fmt([v for t in range(5) for v in stat(var(t,1/denom))]))
    print("C<=7 plus extrapolation: mean SE by band")
    for k in range(9):
        a,b,c=[component(2,j,[k]) for j in range(3)]
        print(k,fmt([v for x in (a,b,c,component(2,2,[k],(0,)),var(2,1/16,[k])) for v in stat(x)]))
    print("raw RMS/sqrtN largest for R,L,G")
    for t in range(5):
        d=[]
        for j in range(3):
            vals=[data[b,t,k,o,j] for b in range(N) for k in range(9) for o in range(2)]
            d.extend([sqrt(fsum(v for _,v,_ in vals))/N,max(a for _,_,a in vals)/N])
        print(t,fmt(d))
if __name__=='__main__':main(sys.argv[1])
