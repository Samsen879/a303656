"""Here: python3 -I -B -S code/cashsample.py | cmp - code/receipts/cashsample.txt"""
from pathlib import Path
from math import lcm,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from holdcheck import samples,scalar,R
def sample(i):
    j=i.bit_length()+30
    X=1<<j
    a=b=c=m=u=v=t=r=s=0
    def row(p,h,g):
        nonlocal a,b,c,m,u,v,t,r,s
        M=p//2
        D=lcm(h,g)
        C=M//D
        high=(h*g)**2<10000*M**3
        common=X*D**6<M**6
        assert high==(10000*(M*M//(h*g))**2>M)
        if common:
            a+=1
            m=max(m,C)
            v+=C
            r+=(1<<62)//D
        if high:
            P=M*M//(h*g)
            b+=1
            c+=common
            u=max(u,P)
            t+=isqrt(P<<40)
            s+=isqrt((1<<124)//(h*g))
    N,ref=scalar(i,cashrow=row)
    e=[j,a,b,c,m,u,v,t,r,s]
    assert e==list(map(int,(R/f'rowsrun_{i}_{i+1}_sample.fees.cash').read_text().split()))
    print('cash',i,*e)
    return N,ref,a,b,c
if __name__=='__main__':
    print('total',*map(sum,zip(*[sample(i) for i in samples])),'PASS')
