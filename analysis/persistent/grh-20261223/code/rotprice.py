"""Here: python3 -I -B -S code/rotprice.py 2 46 combined_46_12_50
From the integer receipts, replace only the mean bound at 97<q<2^24.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nonzeroparts import A,S,rows,up,sq,root,cuts
from switch3 import make,val

def norms(ctx,c,J,show=True):
    U=ctx[1][0]
    top=1<<24
    R=255255
    H=(69*J+3)//4
    rec=list(rows(root/f'rotmean_{c}_{J}.csv'))
    old=list(rows(root/'nonzeroparts_mean.csv'))[10:]
    v=list(rows(root/'nonzeroparts_var.csv'))[1][1:-1]
    assert rec[0]==['setup',c,J,R,17,top,16,H,H-38*17,A]
    assert rec[1][0:2]==['fixed',4879] and 0<rec[1][2]<2**61 and rec[1][3]<=H
    assert rec[-1][:3]==['end',1077862+8,3] and 0<rec[-1][3]<2**61
    now=rec[2:-1]
    assert len(old)==len(now)==len(v)==len(U)==31
    W=U.copy();a=b=0
    if show:print('s, q0, old and used M, new norm x1e18 up')
    for i,(x,y) in enumerate(zip(old,now)):
        assert x[:3]==y[:3]==['slice',i,cuts[i]]
        if i not in range(3,30):
            assert y[3]==0
            continue
        p,t=x[3],min(y[3],x[3])
        assert t>0
        a+=p;b+=t
        assert sq(F(p,A*A)+F(v[i],S))==U[i]
        W[i]=sq(F(t,A*A)+F(v[i],S))
        if show:print(i,x[2],up(F(p,A*A)),up(F(t,A*A)),up(W[i]))
    print('sums slices 3..29, c,J, M old,new x1e18 up',c,J,up(F(a,A*A)),up(F(b,A*A)))
    return W

def price(ctx,c,J,tags,new):
    print('baseline and changed x1e15: Of Or | prices R=0 | R x1e4 | h | prices at R (or zero)')
    for tag in tags:
        t=(root/('price'+tag+'.txt')).read_text().splitlines()
        row,=[y for y in t if y.startswith('pay ') and int(y.split()[3])==c]
        j,k,cc,*v=map(int,row.split()[1:])
        assert cc==c and k<=j<=J and j>=38
        assert (c==2)==tag.startswith(('combined','clone','rect','bonus','tangent'))
        W=F(v[0],10**15)
        for N in (None,new):
            z,H,Y=val(ctx,tag,c,j,W,[k]+v[:5],override=N)
            assert min(H)>=F(3,4)
        if z>=0:
            print('slack x1e15 floor',int((F(1,25)-max(Y))*10**15))
if __name__=='__main__':
    c,J=map(int,sys.argv[1:3]);tags=sys.argv[3:]
    ctx=make()
    new=norms(ctx,c,J)
    if tags:price(ctx,c,J,tags,new)
