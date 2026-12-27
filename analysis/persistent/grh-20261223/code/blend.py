"""Here: python3 -I -B -S code/blend.py 10"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,isqrt
from collections import Counter
import sys,csv,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gram import charges,items,root
from orient import data,cuts
import selector
a=F('.001276043')
b=F('.0002931')
groupfee=[F(x,10**9) for x in (38860,1585083,1019090,722950,439286,5290136)]
def up(x,n=18):return ceil(10**n*x)
def sq(x):
    m=10**24
    y=isqrt(int(x*m*m))
    return F(y+(y*y<x*m*m),m)

def payload(stop):
    assert 3<=stop<=35
    selector.sizes=Counter(int(r[1]) for r in csv.reader(open(root/'sel.csv')))
    with contextlib.redirect_stdout(io.StringIO()):
        small=selector.price([root/'sel_3_13.csv',root/'sel_17_31.csv'])
    raw=items(256,35)
    assert sum(selector.sizes.values())==sum(raw[i]['new']+raw[i]['old'] for i in (0,1))==46030
    assert sum(t['new']+t['old'] for t in raw.values())==10575634156
    spans=data(256,stop)
    G=charges(raw);v={s:sum(r[k] for k in ('G0','Gi','Gc')) for s,r in G.items()}
    for i,r in spans.items():assert F(r['G'],1<<148)==v[i]
    print('stop',stop,'upper exclusive',cuts[stop])
    print('rows old + new, agree',sum(selector.sizes.values()),sum(r['labels'] for r in spans.values()),
          sum(raw[i]['old']+raw[i]['new'] for i in range(stop,35)))
    def layer(c,i):
        if i>=stop:return v[i]
        return min(v[i],F(spans[i]['P'+format(c,'02b') if c else 'R'],1<<148))
    def out(low,high):
        return [sum(layer(c,i) for i in range(low,high)) for c in range(4)]
    A=out(2,stop)
    B=out(stop,35)
    print('x1e-18: selector, orient, remaining G, total, norm')
    fee=[]
    for m,t,h in zip(small,A,B):
        z=m+t+h;fee.append(z)
        print(*map(up,(m,t,h,z,sq(z))))
    upper=max(fee)
    # Price with overlapping upper bounds on p_G, retaining the sharper union price.
    p=[sq(upper)]
    for idx,threshold in zip((22,26,30,31,32),(18,21,24,28,32)):
        assert cuts[idx]<=2**threshold
        p.append(sq(max(out(idx,35))))
    print('upper p_G x1e12',*(up(n,12) for n in p))
    w=sum((x+y)**2 for x,y in zip(p[2:],groupfee[2:]))
    z=upper+sum(x*x+2*x*y for x,y in zip(groupfee,p))+2*b*sq(w)+b*b
    base=a+sq(z)
    print('prefix price x1e18, norm x1e15, base x1e15',up(upper),up(sq(upper),15),up(base,15))
    t=F(int((F(1,5)-base-F(1,10**15))*10**4),10**4)
    assert base+t<F(1,5)
    print('safe tail x1e4, total up x1e15',int(t*10**4),up(base+t,15))
    print('per parity max tail x1e4 and total up x1e15')
    for c,h in enumerate(fee):
        u=[sq(h)]+p[1:]
        r=a+sq(h+sum(x*x+2*x*y for x,y in zip(groupfee,u))+2*b*sq(w)+b*b)
        assert r<=base
        cut=F(int((F(1,5)-r-F(1,10**15))*10**4),10**4)
        assert t<=cut and cut+r<F(1,5)
        print(format(c,'02b'),up(r,15),int(cut*10**4),up(cut+r,15))
    return base
if __name__=='__main__':payload(int(sys.argv[1]))
