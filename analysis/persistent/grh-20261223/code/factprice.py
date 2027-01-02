"""Here: python3 -I -B -S code/factprice.py 10 3 16 105 3 38 146 249 348"""
import sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from topgprice import rows,root,basis,S,output,setup,total
def read(mod,k):
    a=list(rows(root/f'topfactor_{mod}_{k}.csv'))
    assert a[0]==['factor',k,mod,251,16,S,1] and len(a)==621
    b=list(rows(root/f'topcrt_{mod}.csv'))
    v=[]
    for x,y,z,(key,_,_) in zip(a[1::2],a[2::2],b[1:],basis(0,52)[:310],strict=True):
        n=len(key)
        assert x[:-1]==z[:n]==key and (x[-1]>=z[n] if k>1 else x[-1]==z[n])
        assert y[0]=='hist' and len(y)==107
        assert min(y[1:])>=0 and 0<=sum(y[1:])-x[-1]<=68*16+1
        v.append([F(t,S) for t in y[1:]])
    return v
def main(stop,B,m,mod,k,*pairs):
    print('top factor through',k)
    cost=total(B,mod,extras=read(mod,k))
    if not pairs:return
    print('stop split',stop,m)
    ctx,front,_,high=setup(stop,10**6)
    for j in pairs:output((ctx,front,cost,high),B,m,*divmod(j,100))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
