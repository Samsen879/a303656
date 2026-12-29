"""Here: python3 -I -B -S code/rankmix.py 128 | cmp - code/receipts/rankmix_128.txt"""
from pathlib import Path
import sys
from math import ceil
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cofrank import R,D,S,T,A,ranks,grids,up
# Triples (log_2 minimal D, number of distinct units, multiplicity).
plans={
'wide':((18,1,1),(24,2,1),(32,8,1),(36,32,1),(40,128,1),(40,1,3),(40,6,2)),
'light':((18,1,1),(24,2,1),(32,4,1),(36,12,1),(40,48,1),(40,1,2),(40,4,2)),
'big':((32,16,1),(36,64,1),(38,128,1),(40,256,1),(40,12,2),(40,1,5)),
'big2':((32,8,1),(36,24,1),(38,48,1),(40,128,1),(40,6,2),(40,1,4)),
'tiny':((18,1,1),(24,2,1),(32,4,1),(36,8,1),(40,16,1),(40,1,2)),
'triple':((18,3,1),),
'peak':((40,512,1),),
'eight':((40,1,8),),
}
norm=[18286578,16982865,16087524,16482694]
def costs(b,plans,es=19):
    a=grids(b)
    size=len(a)-1
    N=sorted({1}|{n for P in plans.values() for L,n,m in P})
    table={n:[] for n in N}
    for k,row in ranks(b,es,N):
        for n,u in zip(N,row):table[n].append(u)
    for v in table.values():v.reverse()
    def price(P):
        ys=[0]*(size+1)
        for L,n,m in P:
            t=table[n]
            for i in range(size+1):
                ys[i]=max(ys[i],m*t[max(0,L*b-i)])
        return F(sum(x*y*y for x,y in zip(a,ys)),S*D*D)
    return {name:price(P) for name,P in plans.items()}
def main(b):
    v=costs(b,plans)
    vals=(R/f'cofrank_{b}.txt').read_text().splitlines()[2:]
    refs={int(t.split()[0]):list(map(int,t.split()[1:])) for t in vals}
    old=2600236670232768
    both=3376**2*10**6
    for name,P in plans.items():
        k=ceil(v[name]*T)
        if len(P)==1:
            L,n,m=P[0]
            u=m*m*refs[n][[18,24,32,36,38,40].index(L)]
            assert k<=u<k+m*m
        flags=[0,1] if name not in ('peak','triple') else [0]
        for tau in flags:
            pay=k+tau*old+both
            res=[(s*s*100-pay-1)//10**9 for s in norm]
            print(name,'tau',tau,k,pay,*res)
            for z,x in zip(norm,res):
                assert x*10**9+pay<z*z*100<=(x+1)*10**9+pay
if __name__=='__main__':main(int(sys.argv[1]))
