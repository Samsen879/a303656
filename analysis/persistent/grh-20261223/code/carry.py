"""Here: python3 -I -B -S code/carry.py 2 46 combined_46_12_50
Use J=38 on high q and no parity restriction starting with group d.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rotprice import root,make,norms,val
from closecheck import exact,sq
from three import up
from pairedsift import direct
if __name__=='__main__' and sys.argv[1]=='test':
    for r,u in [(15,2),(105,1)]:direct('.work/close_15015_251_16_4',r,u,4)
    from siftcheck import check
    check('.work/close_15_61_4_4')
elif __name__=='__main__' and sys.argv[1]=='00':
    from intersections import common,price,a
    U,sm,span,x=common()
    U[30]=F(0)
    x[0][38]=exact(4)[38]
    tot,R=price((U,sm,span,x),38,0,F(0),lambda _:F(1),lambda _:F(0))
    used=a+sq(tot-F(2,5)*a)
    room=F(1,5)-used
    print('a+norm x1e15, room x1e4',up(used),int(10000*room))
    assert room>0 and 10000*room!=int(10000*room)
elif __name__=='__main__':
    c,J=map(int,sys.argv[1:3])
    ctx=make()
    u=exact(4)[38]
    assert all(x>=y for c0 in [1,2,3] for x,y in zip(u,ctx[2][c0][38]))
    W=norms(ctx,c,J,False)
    print('ungated 6..11, prices x1e15 up',*(up(t) for t in u[6:]))
    print('c tag d, W*, high norm, admissible R x1e4, 3 ratios, 3 totals, slack floor (all others x1e15)')
    for tag in sys.argv[3:]:
        r=(root/('price'+tag+'.txt')).read_text().splitlines()
        row,=[y for y in r if y.startswith('pay ') and int(y.split()[3])==c]
        j,k,cc,*v=map(int,row.split()[1:])
        assert cc==c and k<=j<=J and j>=38
        assert (c==2)==tag.startswith(('combined','clone','rect'))
        a=F(v[0],10**15)
        last=None
        for d in (0,11,10,9,8,7,6):
            x=ctx[2][c][38][:d]+u[d:] if d else ctx[2][c][j]
            z,h,y=val(ctx,tag,c,j,a,[k]+v[:5],report=False,override=W,lift=d)
            assert min(h)>=F(3,4)
            if last is not None and d!=6:assert z<=last
            last=z
            print(c,tag,d,v[0],up(sq(sum(x[6:]))),z,*(up(t) for t in h),*(up(t) for t in y),
                  (F(1,25)-max(y))*10**15//1)
